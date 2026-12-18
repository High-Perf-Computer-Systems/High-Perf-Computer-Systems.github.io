"""Offline checks run before every update (no network)."""
import pathlib
import shutil
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from common import classify, load_config, load_papers, load_yaml, norm_title, relevance  # noqa: E402
import update  # noqa: E402

cfg = load_config()


def test_papers_use_known_subtopics():
    valid = {s: {t["name"] for t in sec["subtopics"]} for s, sec in cfg["sections"].items()}
    for p in load_papers():
        assert p["sections"], p["title"]
        for s, sub in p["sections"].items():
            assert sub in valid[s], (p["title"], s, sub)
        assert p["venue"] in cfg["venue_order"], p["title"]


def test_no_duplicate_papers():
    keys = [(norm_title(p["title"]), p["venue"], p["year"]) for p in load_papers()]
    assert len(keys) == len(set(keys))


def test_top10_and_classics():
    top = load_yaml("top10.yaml")
    assert all(len(v) == 10 for v in top["sections"].values())
    titles = {d["title"] for d in top["influential"]}
    classics = load_yaml("classics.yaml")
    for s, picks in classics["from_influential"].items():
        assert set(picks or []) <= titles, s
        extra = {d["title"] for d in (classics.get("extra") or {}).get(s) or []}
        assert not extra & set(picks or []), s  # an influential pick must not repeat as an extra


def test_classifier_rules():
    assert relevance("Lock-Free Concurrent Hash Tables", cfg).get(1) == "strong"
    assert relevance("Reproducibility Report for SC25 Paper Foo", cfg) == {}
    assert 4 not in relevance("Graph-Based ANNS on SSDs", cfg)  # vector search is section 5
    assert 6 not in relevance("Han Huang, Lanshu Huang, Yutong Lu", cfg)  # surname, not LU factorization
    assert classify("Speculative Decoding with Mixture-of-Experts", 7, cfg).startswith("MoE")
    assert relevance("Exo 2: Growing a Scheduling Language", cfg).get(10) == "strong"
    assert 10 not in relevance("A Compiler for Neutral Atom Quantum Computers", cfg)  # quantum compilers are section 6
    assert classify("Slotted E-Graphs: First-Class Support for (Bound) Variables in E-Graphs", 10, cfg).startswith("Compiler Infrastructure")


def test_official_page_parser_skips_author_lines():
    html = ("<div>Fast Sparse Matrix Multiplication on GPUs</div>"
            "<div>Han Huang, Yutong Lu (Sun Yat-sen Univ.)</div>"
            "<div>Liang Wang (Huazhong University of Science and Technology)*; Kai Lu</div>")
    titles = [r["title"] for r in update.parse_official_page(html, "SC", 2026, cfg)]
    assert titles == ["Fast Sparse Matrix Multiplication on GPUs"]


def test_build_runs_offline(tmp_path):
    for name in ("config.yaml", "README.md", "data", "scripts"):
        src = ROOT / name
        (shutil.copytree if src.is_dir() else shutil.copy)(src, tmp_path / name)
    subprocess.run([sys.executable, str(tmp_path / "scripts" / "build.py")], check=True, cwd=tmp_path)
    for s, sec in cfg["sections"].items():
        assert (tmp_path / sec["file"]).stat().st_size > 1000
    assert "<!-- BEGIN SECTIONS -->\n\n| # | Section |" in (tmp_path / "README.md").read_text()
