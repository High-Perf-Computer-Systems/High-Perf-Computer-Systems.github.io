#!/usr/bin/env python3
"""Render the section reading lists (N-*.md) and the README table from data/ and config.yaml.

Offline: reads only files in the repository (data/mirror/anns.md for section 5).
Usage: python3 scripts/build.py
"""
import collections
import math
import re
import urllib.parse

import yaml

from common import DATA, ROOT, load_config, load_papers, load_yaml, norm_title, today

cfg = load_config()
SECTIONS = cfg["sections"]
VORDER = cfg["venue_order"]
RANK = cfg["ranking"]
RATIO = cfg["s2_to_scholar_ratio"]
MIRROR = cfg["mirror"]
META = load_yaml("meta.yaml", {}) or {}
DATE = str(META.get("last_checked") or today().isoformat())
START = cfg["start_year"]
VENUES = cfg.get("venues_text") or (", ".join(VORDER[:-1]) + " and " + VORDER[-1])


def scholar(t):
    return "https://scholar.google.com/scholar?q=" + urllib.parse.quote('"' + t + '"')


def short(d):
    if d.get("short"):
        return d["short"]
    t = d["title"]
    m = re.search(r"\(([^)]+)\)$", t)
    if m:
        return m.group(1)
    if ":" in t and len(t.split(":")[0]) <= 28:
        return t.split(":")[0]
    return t


def strip_paren(t):
    return re.sub(r"\s*\([^)]*\)$", "", t)


def anchor(s):
    return re.sub(r"[^\w\- ]", "", s.lower().strip()).replace(" ", "-")


# ---------- load data ----------

papers = load_papers()
top10 = load_yaml("top10.yaml")
classics_cfg = load_yaml("classics.yaml")
influential = top10["influential"]
top = {int(s): v for s, v in top10["sections"].items()}
awards = collections.defaultdict(list)
for a in load_yaml("awards.yaml", []):
    lab = a["award"] + (" (unconfirmed)" if a.get("unconfirmed") else "")
    if lab not in awards[norm_title(a["title"])]:
        awards[norm_title(a["title"])].append(lab)
for s, ds in list(top.items()) + [(0, influential)]:
    for d in ds:
        if d.get("award") and d["award"] not in awards[norm_title(strip_paren(d["title"]))]:
            awards[norm_title(strip_paren(d["title"]))].append(d["award"])
topkeys = {norm_title(strip_paren(d["title"])) for ds in top.values() for d in ds} | \
          {norm_title(d["title"]) for ds in top.values() for d in ds}


def award_bonus(labels):
    if not labels:
        return 0
    win = any(not re.search(r"nominee|candidate|honorable|finalist|runner", l, re.I) for l in labels)
    return RANK["award_win"] if win else RANK["award_other"]


def cites_for_rank(p):
    if p.get("gs") is not None:
        return p["gs"]
    if p.get("s2") is not None:
        return round(p["s2"] * RATIO)
    return 0


def cites_label(p):
    if p.get("gs") is not None:
        return f"{p['gs']} citations"
    if p.get("s2") is not None:
        return f"{p['s2']} citations (Semantic Scholar)"
    return "– citations"


def score(p, sec):
    k = norm_title(p["title"])
    bonus = RANK["top10_bonus"] if k in {norm_title(strip_paren(d["title"])) for d in top[sec]} else 0
    return math.log2(1 + cites_for_rank(p)) + award_bonus(awards.get(k)) + RANK["recency"].get(p["year"], 0) + bonus


# displayed members of each section (ranked sections are capped)
members, trimmed = {}, set()
for s, sec in SECTIONS.items():
    ps = [p for p in papers if s in p.get("sections", {})]
    if sec.get("ranked"):
        ps.sort(key=lambda p: -score(p, s))
        if sec.get("cap") and len(ps) > sec["cap"]:
            ps, _ = ps[:sec["cap"]], trimmed.add(s)
    members[s] = ps
cross = collections.defaultdict(set)
for s, ps in members.items():
    for p in ps:
        cross[norm_title(p["title"])].add(s)


# ---------- section pages ----------

def top_block(sec):
    out = ["## ⭐ Suggested papers (top 10)", "",
           "The ten papers selected for student presentations in this section. "
           "Citation counts are from Google Scholar (December 2026).", "",
           "| # | Paper | Venue | Citations | Award |", "|---:|---|---|---:|---|"]
    for i, d in enumerate(top[sec], 1):
        aw = d.get("award") or "; ".join(awards.get(norm_title(strip_paren(d["title"])), []))
        out.append(f"| {i} | [{d['title']}]({d.get('link') or scholar(d['title'])}) | {d['venue']} | {'–' if d.get('gs') is None else d['gs']} | {aw} |")
    by_title = {d["title"]: d for d in influential}
    cl = [by_title[t] for t in (classics_cfg["from_influential"].get(sec) or [])]
    ex = (classics_cfg.get("extra") or {}).get(sec) or []
    name = short

    def cites(d):
        if d.get("gs") is not None:
            return f" · {d['gs']:,} citations"
        return f" · {d['s2']:,} citations (Semantic Scholar)" if d.get("s2") is not None else ""
    if not ex:
        out += ["", "**Classic background** (also listed as influential papers in the [course README](README.md); citation counts from Google Scholar unless marked): " +
                "; ".join(f"[{name(d)}]({d['link']}) [{d['venue']}]{cites(d)}" for d in cl) + ".", ""]
    else:
        out += ["", "**Classic background.** Foundational papers to know before reading this section, oldest first. Citation counts are from Google Scholar unless marked." +
                (" Papers marked § are also listed as influential papers in the [course README](README.md)." if cl else ""), ""]
        allc = sorted([dict(d, s0=True) for d in cl] + ex, key=lambda d: int(re.search(r"(\d{4})", d["venue"]).group(1)))
        out += [f"- [{name(d)}]({d['link']}) [{d['venue']}]{cites(d)}{' §' if d.get('s0') else ''}" for d in allc] + [""]
    return out


def coverage(rows):
    have = collections.defaultdict(set)
    for p in papers:
        if p["year"] >= START:
            have[p["venue"]].add(p["year"])
    eds = ", ".join(f"{v} {'–'.join(str(y) for y in sorted({min(have[v]), max(have[v])}))}" for v in VORDER if have[v])
    accepted = sorted({f"{p['venue']} {p['year']}" for p in papers if p.get("status") == "accepted"})
    lines = [f"- **Editions covered:** {eds}. Sources: DBLP (via [csconf-papers](https://github.com/RealZST/csconf-papers) "
             "and the DBLP SPARQL endpoint) and the venues' official program pages for editions DBLP has not indexed yet."]
    if accepted:
        lines.append(f"- **From program pages, not yet in DBLP:** {', '.join(accepted)}.")
    early = sorted({p["year"] for p in rows if p["year"] < START})
    if early:
        lines.append(f"- **Earlier award winners:** best-paper (or equivalent top-award) winners from {early[0]}–{START - 1} at these venues "
                     "are also included when they fit this section.")
    lines += ["- **Monthly updates:** a GitHub Actions job checks these sources every month and adds new papers. "
              "Papers marked *auto-added* were placed automatically and have not been reviewed yet.",
              "- NeurIPS, ICML and ICLR are not scanned; papers from them appear only when hand-picked into the top 10.",
              "- Papers were assigned to sub-topics from their titles, so a few may be misplaced. Corrections are welcome."]
    return lines


def render(sec):
    s = SECTIONS[sec]
    name, fname, scope = s["name"], s["file"], s["scope"]
    ranked = bool(s.get("ranked"))
    cap = s.get("cap") if sec in trimmed else None  # mention the cap only when it drops papers
    subs = [(t["group"], t["name"], t["description"]) for t in s["subtopics"]]
    rows = members[sec]
    order = {norm_title(p["title"]): i for i, p in enumerate(rows)}
    years = sorted({str(p["year"]) for p in rows})
    groups = list(dict.fromkeys(g for g, _, _ in subs))
    bysub = collections.defaultdict(list)
    for p in rows:
        bysub[p["sections"][sec]].append(p)
    L = [f"# {sec}. {name} — Reading List", "",
         f"A reading list for **{name}**, section {sec} of [CSE 920: Selected Topics in High-Performance Computer Systems](README.md) "
         "at Michigan State University. It follows the layout of [ANNS-ReadingList](https://github.com/bass-research-group/ANNS-ReadingList) "
         "and is updated monthly.", ""]
    L += top_block(sec)
    L += ['<a name="readme-index"></a>', "", "## Quick Index", "",
          "- [Suggested papers (top 10)](#-suggested-papers-top-10)",
          "- [How this list is organized](#how-this-list-is-organized)",
          f"- [Coverage notes (last checked {DATE})](#coverage-notes-last-checked-{DATE})",
          "- [Paper list](#paper-list)"]
    for g in groups:
        L.append(f"  - [{g}](#{anchor(g)}) ({sum(len(bysub[n]) for gg, n, _ in subs if gg == g)})")
        L += [f"    - [{n}](#{anchor(n)}) ({len(bysub[n])})" for gg, n, _ in subs if gg == g]
    scope_line = f"**Scope.** {scope} Papers from **{START} on** at {VENUES}" + (
        f", plus best-paper winners from {START - 2}–{START - 1}" if any(p["year"] < START for p in rows) else "")
    if ranked and cap:
        scope_line += f", capped at the **{cap} highest-ranked** papers. Foundational papers are listed under Classic background above."
    elif ranked:
        scope_line += ". Foundational papers are listed under Classic background above."
    else:
        scope_line += ". Older influential papers appear only in the top-10 table above."
    L += ["", "## How this list is organized", "", scope_line, "",
          "**Sub-topics.** Every paper has exactly one:", "", "| Group | Sub-topic | What goes there |", "|---|---|---|"]
    prev = None
    for g, n, d in subs:
        L.append(f"| {g if g != prev else ''} | {n} | {d} |")
        prev = g
    if ranked:
        rec = RANK["recency"]
        rank_txt = ("**Ranking.** Within a sub-topic, papers are ordered by a score that weighs citations, awards and recency: "
                    f"`score = log2(1 + citations) + award + recency`, where award is +{RANK['award_win']} for a best/distinguished/outstanding paper "
                    f"(+{RANK['award_other']} for a nominee, honorable mention or finalist) and recency is "
                    + ", ".join(f"+{v} for {y}" for y, v in sorted(rec.items(), reverse=True)) + " and 0 before. "
                    "So a recent award-winning paper ranks above a moderately cited older paper even with fewer citations. "
                    "Citation counts are from Google Scholar (December 2026). Where Google Scholar had no confident match, the Semantic Scholar count "
                    "(refreshed monthly) is shown and labeled, and for ranking it is scaled by the median Google/Semantic Scholar ratio. "
                    "'–' means neither index has the paper yet.")
        if cap:
            rank_txt += f" The same score chose the {cap} papers kept in this list."
    else:
        rank_txt = "**Within a sub-topic**, papers are grouped by venue and year, newest first."
    L += ["", rank_txt, "",
          "**Links and markers.** `[paper]` is the official publication or DOI. `[search]` is a Google Scholar search, used when the paper is known only from "
          "the conference program and has no official link yet. ⭐ marks a top-10 paper; 🏆 marks a best paper, distinguished/outstanding paper, "
          "nominee or Gordon Bell award (from the venues' award pages).", "",
          f"## Coverage notes (last checked {DATE})", "", *coverage(rows), "", "## Paper list", ""]
    vc = collections.Counter((p["venue"], str(p["year"])) for p in rows)
    k_early = sum(1 for p in rows if p["year"] < START)
    total = (f"**{len(rows)}** papers: {len(rows) - k_early} from {START} on, plus {k_early} award winner{'s' if k_early != 1 else ''} from {START - 2}–{START - 1}."
             if k_early else f"**{len(rows)}** papers from {years[0]} on.")
    L += [total, "", "| Venue | " + " | ".join(years) + " | Total |", "|---" * (len(years) + 2) + "|"]
    for ven in VORDER:
        cs = [vc.get((ven, y), 0) for y in years]
        if sum(cs):
            L.append(f"| {ven} | " + " | ".join(str(c) if c else "—" for c in cs) + f" | {sum(cs)} |")
    L += ["", "| Sub-topic | " + " | ".join(years) + " | Total |", "|---" * (len(years) + 2) + "|"]
    for g, n, _ in subs:
        cs = [sum(1 for p in bysub[n] if str(p["year"]) == y) for y in years]
        L.append(f"| [{g}: {n}](#{anchor(n)}) | " + " | ".join(map(str, cs)) + f" | {sum(cs)} |")
    L.append("")
    for g in groups:
        L += [f"### {g}", ""]
        for gg, n, d in subs:
            if gg != g:
                continue
            L += [f"#### {n}", "", f"_{d}_", ""]
            if ranked:
                items = sorted(bysub[n], key=lambda p: order[norm_title(p["title"])])
            else:
                items = sorted(bysub[n], key=lambda p: (-p["year"], VORDER.index(p["venue"]) if p["venue"] in VORDER else 99, p["title"].lower()))
            cur = None
            for p in items:
                v, t = f"{p['venue']} {p['year']}", p["title"]
                if not ranked and v != cur:
                    L += ["", f"**{v}**", ""]
                    cur = v
                lk = f"[[paper]]({p['url']})" if p.get("url") else f"[[search]]({scholar(t)})"
                star = "⭐ " if norm_title(t) in topkeys else ""
                aw = awards.get(norm_title(t))
                aw = (" 🏆 *" + "; ".join(aw) + "*") if aw else ""
                auto = " *(auto-added)*" if p.get("auto") else ""
                other = sorted(cross[norm_title(t)] - {sec})
                also = (" <sub>Also in: " + ", ".join(f"[{o}. {SECTIONS[o]['name']}]({SECTIONS[o]['file']})" for o in other) + "</sub>") if other else ""
                if ranked:
                    L.append(f"1. {star}**{t}** [{v}] {lk} · {cites_label(p)}{aw}{auto}{also}")
                else:
                    L.append(f"- {star}**{t}** {lk}{aw}{auto}{also}")
            L.append("")
        L += ['<div align="right"><a href="#readme-index">↑ Back to index</a></div>', ""]
    (ROOT / fname).write_text("\n".join(L).rstrip() + "\n")
    return len(rows)


def render_mirror():
    """Section 5: the ANNS-ReadingList README (data/mirror/anns.md) under our own header and top 10."""
    sec, repo = MIRROR["section"], MIRROR["repo"]
    name, fname = MIRROR["name"], MIRROR["file"]
    src = (DATA / "mirror" / "anns.md").read_text()
    i = src.index("<!-- BEGIN INDEX -->")
    desc = [l for l in src[:i].split("\n") if l.startswith("We read papers") or l.startswith("A paper reading list")]
    body = src[i:]
    body = re.sub(r"## Automatic updates.*?(?=## Paper list)", "", body, flags=re.S)
    body = re.sub(r"\n- \[Automatic updates\]\(#automatic-updates\)", "", body)
    body = re.sub(r"\n- \[Editing the list\]\(#editing-the-list\)", "", body)
    body = body.replace("- [News](#news)", "- [Suggested papers (top 10)](#-suggested-papers-top-10)\n- [News](#news)")

    def fix(m):
        p = m.group(1)
        if p.startswith(("http", "#", "mailto:")):
            return m.group(0)
        return f"]({repo}/{'tree' if p.endswith('/') else 'blob'}/main/{p})"
    body = re.sub(r"\]\(([^)\s]+)\)", fix, body)
    L = [f"# {sec}. {name} — Reading List", "",
         f"A reading list for **{name}**, section {sec} of [CSE 920: Selected Topics in High-Performance Computer Systems](README.md) at Michigan State University. "
         f"This section focuses on vector search and approximate nearest neighbor search (ANNS). The paper list below is copied from "
         f"[ANNS-ReadingList]({repo}), which is updated monthly; check there for the latest version.", ""] + desc + [""]
    L += top_block(sec)
    out = "\n".join(L) + body.rstrip() + "\n"
    # kramdown (GitHub Pages) swallows markdown that directly follows/precedes a standalone HTML comment line
    out = re.sub(r"^(<!--[^\n]*-->)\n(?!\n)", r"\1\n\n", out, flags=re.M)
    out = re.sub(r"([^\n])\n(<!--[^\n]*-->)$", r"\1\n\n\2", out, flags=re.M)
    (ROOT / fname).write_text(out)
    m = re.search(r"\*\*(\d+)\*\* papers from", out)
    return int(m.group(1)) if m else 0


def early_note(sec):
    k = sum(1 for p in members.get(sec, []) if p["year"] < START)
    return f"<br>(incl. {k} award winner{'s' if k != 1 else ''} from {START - 2}–{START - 1})" if k else ""


def render_readme(counts):
    T = ["| # | Section | Suggested Paper Reading | Influential Papers and More Papers |", "|---:|---|---|---|"]
    by_title = {d["title"]: d for d in influential}
    for s in sorted(set(SECTIONS) | {MIRROR["section"]}):
        name, fname = (SECTIONS[s]["name"], SECTIONS[s]["file"]) if s in SECTIONS else (MIRROR["name"], MIRROR["file"])
        cell = "<br>".join(f"{i}. [{short(d)}]({d.get('link') or scholar(d['title'])}) ({d['venue']}{', ' + d['award'] if d.get('award') else ''})"
                           for i, d in enumerate(sorted(top[s], key=lambda d: int(re.search(r"(\d{4})", d["venue"]).group(1))), 1))
        infl = [by_title[t] for t in (classics_cfg["from_influential"].get(s) or [])]
        infl_cell = ("**Influential:**<br>" + "<br>".join(f"• [{short(d)}]({d['link']}) ({d['venue']})" for d in infl) + "<br><br>"
                     if infl else "")
        T.append(f"| {s} | **{name}** | {cell} | {infl_cell}**More papers:** [{fname}]({fname})<br>"
                 f"{counts.get(s)} papers, 2025–2027{early_note(s)} |")
    path = ROOT / "README.md"
    rd = path.read_text()
    rd = re.sub(r"<!-- BEGIN SECTIONS -->.*?<!-- END SECTIONS -->",
                lambda m: "<!-- BEGIN SECTIONS -->\n\n" + "\n".join(T) + "\n\n<!-- END SECTIONS -->", rd, flags=re.S)
    path.write_text(rd)


def main():
    counts = {s: render(s) for s in SECTIONS}
    counts[MIRROR["section"]] = render_mirror()
    render_readme(counts)
    print(dict(sorted(counts.items())))


if __name__ == "__main__":
    main()
