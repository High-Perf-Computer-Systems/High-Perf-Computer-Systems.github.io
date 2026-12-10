"""Shared helpers: configuration, data files, title matching and auto-classification."""
import datetime
import pathlib
import re

import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
PAPERS = DATA / "papers"
FIELDS = ["title", "venue", "year", "sections", "url", "gs", "s2", "status", "auto", "added", "note"]


def load_config():
    return yaml.safe_load((ROOT / "config.yaml").read_text())


def load_yaml(name, default=None):
    path = DATA / name
    return yaml.safe_load(path.read_text()) if path.exists() else default


def today():
    return datetime.datetime.now(datetime.timezone.utc).date()


def current_year():
    return today().year


def norm_title(title):
    """Normalize a title for matching: drop E&A suffixes, punctuation and case."""
    title = re.sub(r"[:\s]*\[?Experiments? (&|and) Analysis\]?\.?$", "", title, flags=re.I)
    return re.sub(r"[^a-z0-9]", "", title.lower())


def load_papers():
    papers = []
    for f in sorted(PAPERS.glob("*.yaml")):
        papers += yaml.safe_load(f.read_text()) or []
    return papers


class _Dumper(yaml.SafeDumper):
    pass


_Dumper.add_representer(list, lambda d, x: d.represent_sequence(
    "tag:yaml.org,2002:seq", x, flow_style=all(isinstance(i, (str, int)) for i in x)))

PAPERS_HEADER = (
    "# Papers for this year. `sections` maps section number -> sub-topic (a paper can be in several).\n"
    "# gs = Google Scholar citations (snapshot, Dec 2026); s2 = Semantic Scholar citations (refreshed monthly).\n"
    "# `auto: true` marks papers added by scripts/update.py whose section/sub-topic still needs a human check.\n\n")


def save_papers(papers, cfg):
    """Write one file per year, sorted by venue then title."""
    order = cfg["venue_order"]
    by_year = {}
    for p in papers:
        by_year.setdefault(p["year"], []).append({k: p[k] for k in FIELDS if p.get(k) not in (None, [], {}, "")})
    PAPERS.mkdir(parents=True, exist_ok=True)
    for year, ps in by_year.items():
        ps.sort(key=lambda p: (order.index(p["venue"]) if p["venue"] in order else 99, p["title"].lower()))
        text = yaml.dump(ps, Dumper=_Dumper, sort_keys=False, allow_unicode=True, width=1000)
        (PAPERS / f"{year}.yaml").write_text(PAPERS_HEADER + text.replace("\n- title:", "\n\n- title:"))


def _any(patterns, text):
    return any(re.search(p, text, re.I) for p in patterns)


def relevance(title, cfg):
    """{section: 'strong' | 'weak'} from each section's title keywords."""
    out = {}
    if _any(cfg.get("skip_titles", []), title):
        return out
    for s, sec in cfg["sections"].items():
        if _any(sec["keywords"].get("exclude", []), title):
            continue
        if _any(sec["keywords"]["strong"], title):
            out[s] = "strong"
        elif _any(sec["keywords"]["weak"], title):
            out[s] = "weak"
    return out


def classify(title, section, cfg):
    """Best-guess sub-topic of `section` from title rules; a human should confirm it."""
    for rule in cfg["sections"][section]["classify"]:
        if _any(rule["rules"], title):
            return rule["subtopic"]
    return cfg["sections"][section]["classify"][-1]["subtopic"]


def excluded_titles():
    path = DATA / "excluded.txt"
    if not path.exists():
        return set()
    return {norm_title(line) for line in path.read_text().splitlines() if line.strip() and not line.startswith("#")}
