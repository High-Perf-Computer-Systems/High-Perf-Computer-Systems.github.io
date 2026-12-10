#!/usr/bin/env python3
"""Find new papers, refresh citation counts and the section 5 mirror. Runs monthly from
.github/workflows/update.yml (adapted from bass-research-group/ANNS-ReadingList).

Sources for new papers (years start_year .. next year):
  1. csconf-papers (DBLP-derived JSON lists) for SOSP, OSDI, NSDI, ASPLOS, SIGMOD, VLDB, MLSys.
  2. The DBLP SPARQL endpoint for the other venues (and as a fallback).
  3. Official accepted-paper / program pages for editions DBLP has not indexed yet.

What it changes, all additive:
  - known papers: fills in missing links, and promotes `status: accepted` papers once DBLP has them;
  - new titles (not in the lists and not in data/reviewed.txt) are classified into sections:
      * with ANTHROPIC_API_KEY set, Claude decides the section(s) and sub-topic(s) from the scopes in
        config.yaml (the same judgment used to build the lists by hand);
      * otherwise the title keywords in config.yaml decide: `strong` matches are added and marked
        `auto: true`, `weak` matches go to data/candidates.md for a human;
    every new title is then recorded in data/reviewed.txt so it is judged only once;
  - Semantic Scholar citation counts (`s2`) are refreshed for every listed paper;
  - the section 5 source (ANNS-ReadingList's README) is downloaded to data/mirror/anns.md.
Papers are never removed.

Usage: python3 scripts/update.py [--dry-run] [--skip csconf,dblp,official,classify,cites,mirror] [--limit N]
"""
import argparse
import difflib
import html as htmllib
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

from common import (DATA, classify, current_year, excluded_titles, load_config, load_papers, norm_title,
                    relevance, save_papers, today)

CSCONF = "https://raw.githubusercontent.com/RealZST/csconf-papers/main/data"
SPARQL = "https://sparql.dblp.org/sparql"
S2_BATCH = "https://api.semanticscholar.org/graph/v1/paper/batch?fields=citationCount"
S2_MATCH = "https://api.semanticscholar.org/graph/v1/paper/search/match?fields=citationCount,title&query="
USER_AGENT = "CSE920-ReadingList-updater (+https://github.com/High-Perf-Computer-Systems/High-Perf-Computer-Systems.github.io)"
REVIEWED = DATA / "reviewed.txt"

TOC_QUERY = """\
PREFIX dblp: <https://dblp.org/rdf/schema#>
PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
SELECT ?paper ?title ?primary ?issue WHERE {{
  ?paper dblp:listedOnTocPage <https://dblp.org/db/{key}> .
  ?paper rdf:type ?type . VALUES ?type {{ dblp:Inproceedings dblp:Article }}
  ?paper dblp:title ?title .
  OPTIONAL {{ ?paper dblp:primaryDocumentPage ?primary }}
  OPTIONAL {{ ?paper dblp:publishedInJournalVolumeIssue ?issue }}
}}"""
AUTHOR_LINE = re.compile(r";|\([^()]*\b(?:Univ|University|Inst|Institute|Labs?|Inc|Corp|College|Research|Tech)\b[^()]*\)|\b(?:Univ\.|et al)")
NON_PAPER = re.compile(r"^(front matter|corrigend|errat|reproducibility report|(demo|poster|abstract)\s*:)"
                       r"|PACMMOD,?\s*V\d+,\s*N\d+", re.I)


class Fetcher:
    def __init__(self, throttle=3.0, retries=4):
        self.throttle, self.retries, self.last = throttle, retries, 0.0

    def get(self, url, missing_ok=False, data=None, headers=None):
        for attempt in range(self.retries):
            time.sleep(max(0.0, self.last + self.throttle - time.time()))
            self.last = time.time()
            try:
                h = {"User-Agent": USER_AGENT, **(headers or {})}
                req = urllib.request.Request(url, data=data, headers=h)
                with urllib.request.urlopen(req, timeout=60) as r:
                    return r.read().decode("utf-8")
            except urllib.error.HTTPError as e:
                if e.code == 404 and missing_ok:
                    return None
                if e.code not in (429, 500, 502, 503, 504):
                    raise
            except (urllib.error.URLError, TimeoutError):
                pass
            time.sleep(5 * 2 ** attempt)
        raise RuntimeError(f"giving up on {url}")


def expand(key, year, vol=None):
    """Fill "{year}", "{yy}", "{vol}" and offsets such as "{year-2007}" into a key or URL."""
    key = key.replace("{yy}", str(year)[2:])

    def sub(m):
        name, off = re.match(r"(year|vol)([+-]\d+)?$", m.group(1).replace(" ", "")).groups()
        return str((year if name == "year" else vol) + int(off or 0))
    return re.sub(r"\{([^}]+)\}", sub, key)


def clean_title(t):
    return re.sub(r"\s+", " ", htmllib.unescape(t)).strip().rstrip(".").strip()


# ---------- sources ----------

def parse_csconf(text, venue, year):
    out = []
    for p in json.loads(text)["papers"]:
        if NON_PAPER.search(p["title"]):
            continue
        out.append({"title": clean_title(p["title"]), "venue": venue, "year": year, "source": "dblp",
                    "url": p.get("url") or (f"https://arxiv.org/abs/{p['arxiv_id']}" if p.get("arxiv_id") else None)})
    return out


def parse_sparql_toc(text, venue, year, issues=None):
    out, seen = [], set()
    for row in json.loads(text)["results"]["bindings"]:
        val = {k: v["value"] for k, v in row.items()}
        if issues and val.get("issue") not in issues:
            continue
        if val["paper"] in seen or NON_PAPER.search(val["title"]):
            continue
        seen.add(val["paper"])
        out.append({"title": clean_title(val["title"]), "venue": venue, "year": year, "source": "dblp",
                    "url": val.get("primary")})
    return out


def sparql(fetcher, key, venue, year, issues=None):
    q = urllib.parse.urlencode({"query": TOC_QUERY.format(key=key), "format": "json"})
    return parse_sparql_toc(fetcher.get(f"{SPARQL}?{q}"), venue, year, issues)


def parse_official_page(html, venue, year, cfg):
    """Titles from a conference's accepted-paper / program page (visible text lines that match a
    section keyword). DBLP replaces these records once it indexes the edition."""
    html = re.sub(r"(?is)<(script|style).*?</\1>", " ", html)
    html = re.sub(r"\s+", " ", html)
    html = re.sub(r"(?i)<br\s*/?>|</?(p|li|ul|ol|div|tr|td|h\d|strong|b|a)\b[^>]*>", "\n", html)
    text = htmllib.unescape(re.sub(r"<[^>]+>", " ", html)).replace(" ", " ")
    out, seen = [], set()
    for line in (re.sub(r"\s+", " ", l).strip() for l in text.splitlines()):
        if not (15 <= len(line) <= 300) or line.endswith(".") or NON_PAPER.search(line):
            continue
        if re.match(r"(Description|Abstract|Session|Chair|Authors?)\b", line):
            continue
        if AUTHOR_LINE.search(line):  # author / affiliation lines, not titles
            continue
        if re.search(r"(?:[&:\[(–—-]|\b(?:of|for|and|the|with|via|in|on|to|a|an))$", line, re.I):
            continue  # cut off mid-title
        if "strong" not in relevance(line, cfg).values() or norm_title(line) in seen:
            continue
        seen.add(norm_title(line))
        out.append({"title": clean_title(line), "venue": venue, "year": year, "status": "accepted",
                    "source": "program", "note": f"Listed on the official {venue} {year} program."})
    return out


def collect(cfg, years, fetcher, skip, log):
    records, indexed = [], set()
    for venue, src in cfg["venues"].items():
        for year in years:
            got = []
            if src.get("csconf") and "csconf" not in skip:
                try:
                    text = fetcher.get(f"{CSCONF}/{year}/{src['csconf']}.json", missing_ok=True)
                    got = parse_csconf(text, venue, year) if text else []
                except Exception as e:  # one bad venue must not stop the run
                    log(f"csconf {venue} {year}: {e}")
            if not got and "dblp" not in skip:
                for key in src.get("dblp", []):
                    for vol in (range(1, 5) if "{vol}" in key else [None]):
                        try:
                            got += sparql(fetcher, expand(key, year, vol), venue, year)
                        except Exception as e:
                            log(f"dblp {expand(key, year, vol)}: {e}")
                if src.get("dblp_issue"):
                    d = src["dblp_issue"]
                    try:
                        got += sparql(fetcher, expand(d["key"], year), venue, year, {d["issue"]})
                    except Exception as e:
                        log(f"dblp {expand(d['key'], year)}: {e}")
            if "dblp" not in skip:
                for extra in src.get("dblp_extra", []):  # e.g. PVLDB's rollover issue of the previous volume
                    try:
                        got += sparql(fetcher, expand(extra["key"], year), venue, year,
                                      {str(i) for i in extra.get("issues", [])} or None)
                    except Exception as e:
                        log(f"dblp {expand(extra['key'], year)}: {e}")
            log(f"{venue} {year}: {len(got)} papers indexed")
            if got and not src.get("rolling"):
                indexed.add((venue, year))
            records += got
    if "official" not in skip:
        for venue, src in cfg["venues"].items():
            for url_t in src.get("official", []):
                for year in years:
                    if year < current_year() or (venue, year) in indexed:
                        continue  # DBLP already has this edition, with clean metadata
                    url = expand(url_t, year)
                    try:
                        html = fetcher.get(url, missing_ok=True)
                        got = parse_official_page(html, venue, year, cfg) if html else []
                        log(f"official {venue} {year}: {len(got)} matching titles")
                        records += got
                    except Exception as e:
                        log(f"official {url}: {e}")
    return records


# ---------- classification ----------

def classify_with_claude(items, cfg, log):
    """Ask Claude which section(s)/sub-topic(s) each new title belongs to. Returns {index: {section: sub}}
    for the titles it accepts; titles it rejects map to {}. Raises if the API is unavailable."""
    import anthropic  # only needed when ANTHROPIC_API_KEY is set

    lines = ["You maintain the paper reading lists of CSE 920, a graduate seminar on high-performance computer systems.",
             "Each list covers 2025-2027 papers from top systems venues. Decide, from the title (and venue), which section(s)",
             "a paper belongs to and its sub-topic in each. Most papers belong to no section and must be rejected; accept a",
             "paper only when it is clearly about the section's scope. Use two sections only if the paper is central to both.",
             "", "Rules from the instructor:", *[f"- {r}" for r in cfg.get("instructor_rules", [])], "", "Sections:"]
    for s, sec in cfg["sections"].items():
        lines.append(f"\n## Section {s}: {sec['name']}\nScope: {sec['scope']}\nSub-topics:")
        lines += [f"- {t['name']}: {t['description']}" for t in sec["subtopics"]]
    system = "\n".join(lines)
    schema = {"type": "object", "additionalProperties": False, "required": ["papers"], "properties": {"papers": {
        "type": "array", "items": {"type": "object", "additionalProperties": False, "required": ["index", "placements"],
                                   "properties": {"index": {"type": "integer"}, "placements": {
                                       "type": "array", "items": {"type": "object", "additionalProperties": False,
                                                                  "required": ["section", "subtopic"],
                                                                  "properties": {"section": {"type": "integer"},
                                                                                 "subtopic": {"type": "string"}}}}}}}}}
    client = anthropic.Anthropic()
    valid = {s: {t["name"] for t in sec["subtopics"]} for s, sec in cfg["sections"].items()}
    out = {}
    for start in range(0, len(items), 60):
        batch = items[start:start + 60]
        user = "Classify these papers. Return every index; use an empty placements list to reject a paper.\n\n" + \
            "\n".join(f"{start + i}. [{r['venue']} {r['year']}] {r['title']}" for i, r in enumerate(batch))
        resp = client.beta.messages.create(
            model="claude-opus-5-5", max_tokens=16000,
            betas=["server-side-fallback-2026-07-01"], fallbacks="default",
            system=system, messages=[{"role": "user", "content": user}],
            output_config={"effort": "medium", "format": {"type": "json_schema", "schema": schema}})
        if resp.stop_reason == "refusal":
            log(f"claude refused a batch ({getattr(resp.stop_details, 'category', None)}); using keywords for it")
            continue
        data = json.loads(next(b.text for b in resp.content if b.type == "text"))
        for p in data["papers"]:
            placed = {pl["section"]: pl["subtopic"] for pl in p["placements"]
                      if pl["section"] in valid and pl["subtopic"] in valid[pl["section"]]}
            out[p["index"]] = placed
    return out


# ---------- merging ----------

def title_keys(title):
    """Normalized title, plus the same without a leading system name ("GustANN: ...")."""
    keys = {norm_title(title)}
    m = re.match(r"\s*[^:\s][^:]{0,30}:\s*(.{20,})", title)
    if m:
        keys.add(norm_title(m.group(1)))
    return keys


def near_duplicate(key, known_keys):
    if len(key) < 25:
        return False
    for k in known_keys:
        if len(k) >= 25 and (k.startswith(key) or key.startswith(k)):
            return True
        if abs(len(k) - len(key)) <= 15 and difflib.SequenceMatcher(None, key, k).ratio() >= 0.92:
            return True
    return False


def merge(papers, records, cfg, log, use_claude):
    by_title = {k: p for p in papers for k in title_keys(p["title"])}
    reviewed = set(REVIEWED.read_text().split()) if REVIEWED.exists() else set()
    excluded = excluded_titles()
    new, seen, promoted = [], set(), []
    for r in records:
        key = norm_title(r["title"])
        if key in seen or key in excluded:
            continue
        seen.add(key)
        p = next((by_title[k] for k in title_keys(r["title"]) if k in by_title), None)
        if p:  # known paper: fill in what is missing
            if r.get("url") and not p.get("url"):
                p["url"] = r["url"]
            if r["source"] == "dblp" and p.get("status") == "accepted":
                p.pop("status"); p.pop("note", None)
                p["venue"], p["year"] = r["venue"], r["year"]
                promoted.append(p)
            continue
        if key in reviewed or near_duplicate(key, reviewed | set(by_title)):
            continue
        new.append(r)
    log(f"{len(new)} new titles to classify; {len(promoted)} accepted papers now published")
    placements = {}
    if new and use_claude:
        try:
            placements = classify_with_claude(new, cfg, log)
            log(f"claude classified {len(placements)} of {len(new)} titles")
        except Exception as e:
            log(f"claude classification failed ({e}); falling back to keywords")
    added, candidates = [], []
    for i, r in enumerate(new):
        rel = relevance(r["title"], cfg)
        if i in placements:
            secs = placements[i]
        else:
            secs = {s: classify(r["title"], s, cfg) for s, lv in rel.items() if lv == "strong"}
        if secs:
            rec = {k: v for k, v in r.items() if k in ("title", "venue", "year", "url", "status", "note") and v}
            rec.update(sections=secs, auto=True, added=today().strftime("%Y-%m"))
            papers.append(rec)
            by_title.update({k: rec for k in title_keys(rec["title"])})
            added.append(rec)
            log(f"added {r['venue']} {r['year']} -> {secs}: {r['title']}")
        elif i not in placements and "weak" in rel.values():
            candidates.append((r, sorted(s for s, lv in rel.items() if lv == "weak")))
    return new, added, candidates


def write_candidates(candidates):
    lines = ["# Candidates for review", "",
             "New titles that matched only the weak keywords in `config.yaml`, with the sections they might fit. "
             "Generated by `scripts/update.py` and overwritten on every run.", "",
             "To keep a paper, add it to `data/papers/<year>.yaml` with its `sections`. Titles listed here are already "
             "in `data/reviewed.txt`, so they will not come back.", ""]
    if not candidates:
        lines.append("_None._")
    for r, secs in sorted(candidates, key=lambda x: (-x[0]["year"], x[0]["venue"], x[0]["title"])):
        link = f" ({r['url']})" if r.get("url") else ""
        lines.append(f"- [{r['venue']} {r['year']}] {r['title']}{link} — sections {', '.join(map(str, secs))}")
    (DATA / "candidates.md").write_text("\n".join(lines) + "\n")


# ---------- citations and mirror ----------

def refresh_citations(papers, fetcher, log, limit):
    """Refresh Semantic Scholar counts: DOIs in batches, other titles by title match (rate-limited)."""
    headers = {"x-api-key": os.environ["S2_API_KEY"]} if os.environ.get("S2_API_KEY") else {}
    by_doi = {}
    for p in papers:
        m = re.search(r"doi\.org/(10\.\S+)", p.get("url") or "")
        if m:
            by_doi.setdefault("DOI:" + m.group(1), []).append(p)
    ids, updated = list(by_doi), 0
    for i in range(0, len(ids), 400):
        try:
            res = json.loads(fetcher.get(S2_BATCH, data=json.dumps({"ids": ids[i:i + 400]}).encode(),
                                         headers={"Content-Type": "application/json", **headers}))
        except Exception as e:
            log(f"s2 batch: {e}")
            continue
        for pid, r in zip(ids[i:i + 400], res):
            if r and r.get("citationCount") is not None:
                for p in by_doi[pid]:
                    p["s2"] = r["citationCount"]; updated += 1
    rest = [p for p in papers if not re.search(r"doi\.org/", p.get("url") or "")]
    rest.sort(key=lambda p: p.get("s2") is not None)  # papers without any count first
    for p in rest[:limit]:
        try:
            r = json.loads(fetcher.get(S2_MATCH + urllib.parse.quote(p["title"]), headers=headers, missing_ok=True) or "{}")
            d = (r.get("data") or [None])[0]
            if d and norm_title(d.get("title", "")) == norm_title(p["title"]) and d.get("citationCount") is not None:
                p["s2"] = d["citationCount"]; updated += 1
        except Exception as e:
            log(f"s2 match {p['title'][:40]}: {e}")
    log(f"semantic scholar: {updated} counts refreshed")


def refresh_mirror(cfg, fetcher, log):
    text = fetcher.get(cfg["mirror"]["readme"])
    (DATA / "mirror").mkdir(exist_ok=True)
    (DATA / "mirror" / "anns.md").write_text(text)
    log(f"mirror: {len(text)} bytes from {cfg['mirror']['readme']}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--skip", default="", help="comma-separated: csconf,dblp,official,classify,cites,mirror")
    ap.add_argument("--limit", type=int, default=150, help="max Semantic Scholar title lookups per run")
    args = ap.parse_args()
    skip = set(filter(None, args.skip.split(",")))
    cfg = load_config()
    years = list(range(cfg["start_year"], current_year() + 2))
    log_lines = []

    def log(msg):
        print(msg, flush=True)
        log_lines.append(msg)

    fetcher = Fetcher()
    papers = load_papers()
    before = len(papers)
    records = collect(cfg, years, fetcher, skip, log)
    use_claude = bool(os.environ.get("ANTHROPIC_API_KEY")) and "classify" not in skip
    log(f"classifier: {'Claude' if use_claude else 'title keywords'}")
    new, added, candidates = merge(papers, records, cfg, log, use_claude)
    if "cites" not in skip:
        refresh_citations(papers, Fetcher(throttle=1.1), log, args.limit)
    log(f"{before} -> {len(papers)} papers; {len(added)} added; {len(candidates)} weak candidates")
    if not args.dry_run:
        save_papers(papers, cfg)
        write_candidates(candidates)
        reviewed = set(REVIEWED.read_text().split()) if REVIEWED.exists() else set()
        REVIEWED.write_text("\n".join(sorted(reviewed | {norm_title(r["title"]) for r in new})) + "\n")
        if "mirror" not in skip:
            try:
                refresh_mirror(cfg, fetcher, log)
            except Exception as e:
                log(f"mirror: {e}")
        (DATA / "meta.yaml").write_text(f"last_checked: '{today().isoformat()}'\n")
    summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary:
        with open(summary, "a") as f:
            f.write("## Reading list update\n\n```\n" + "\n".join(log_lines) + "\n```\n")
    if not records and not ({"csconf", "dblp", "official"} <= skip):
        sys.exit("no records fetched from any source")


if __name__ == "__main__":
    main()
