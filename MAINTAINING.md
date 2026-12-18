# Maintaining the reading lists

The section pages (`1-…md` to `10-…md`) and the table in `README.md` are generated. Edit the data, not the pages.

## Monthly updates

`.github/workflows/update.yml` runs on the 2nd of every month (and on demand from the Actions tab). It:

1. finds accepted papers at the course venues for 2025 onward, from [csconf-papers](https://github.com/RealZST/csconf-papers), the DBLP SPARQL endpoint and the venues' program pages (`scripts/update.py`);
2. classifies every title it has not seen before into sections and sub-topics:
   - **with the `ANTHROPIC_API_KEY` repository secret**, Claude decides, following the section scopes and the `instructor_rules` in `config.yaml`;
   - **without it**, the title keywords in `config.yaml` decide: `strong` matches are added, `weak` matches are listed in `data/candidates.md` for you;
3. refreshes Semantic Scholar citation counts (an optional `S2_API_KEY` secret raises the rate limit) and copies the latest [ANNS-ReadingList](https://github.com/bass-research-group/ANNS-ReadingList) for section 5;
4. re-renders the pages (`scripts/build.py`) and commits the changes to `main`.

If a run fails, it opens an issue. Pushing a change to `data/`, `config.yaml` or `scripts/` also re-renders the pages.

## Reviewing what was added

New papers are marked `auto: true` in `data/papers/<year>.yaml` and *(auto-added)* on the pages. For each one, either:

- keep it: fix `sections` if needed (section number → sub-topic name from `config.yaml`) and delete the `auto: true` line;
- drop it: delete the entry. It stays in `data/reviewed.txt`, so it will not be added again.

Check `data/candidates.md` for weak matches worth adding by hand.

## Files

| File | What it holds | Changed by the workflow? |
|---|---|---|
| `config.yaml` | venues, sections, sub-topics, keywords, instructor rules, ranking | no |
| `data/papers/<year>.yaml` | every listed paper: venue, link, sections, citation counts | yes (adds papers, refreshes `s2`) |
| `data/top10.yaml` | the influential papers (shown per section via `data/classics.yaml`) and each section's ten suggested papers | no |
| `data/classics.yaml` | each section's Classic background | no |
| `data/awards.yaml` | best-paper and similar awards | no |
| `data/reviewed.txt` | titles already judged, so they are not judged again | yes |
| `data/excluded.txt` | titles to ignore for good | no |
| `data/candidates.md` | weak matches from the last run | yes |
| `data/mirror/anns.md` | the ANNS-ReadingList README used for section 5 | yes |

Award winners and the top-10 lists are curated by hand: add awards to `data/awards.yaml` when conferences announce them. Best-paper winners from 2023–2024 (before the monthly job's start year) were added by hand in `data/papers/2023.yaml` and `2024.yaml`; the monthly job only refreshes their citation counts.

## Running locally

```bash
pip install -r requirements.txt
python -m pytest -q               # offline checks
python scripts/update.py --dry-run  # see what a monthly run would add, without writing
python scripts/build.py           # re-render the pages
```
