# Contributing

Contributions should help readers find **hallucination research on diffusion language models**. A short, verifiable entry is more useful than a broad list of loosely related papers.

## Inclusion criteria

A main-list paper must study a diffusion language model or a multimodal diffusion language model and directly investigate factual or grounding hallucinations. Detection, mitigation, unsupported claims, source faithfulness, and fabricated justifications qualify. For a cross-paradigm study, identify the diffusion-model experiment that establishes its relevance.

Generic model releases, acceleration, general uncertainty estimation without a substantive hallucination study, style/safety steering, and image-only diffusion are out of scope. A visual contrastive decoder for an autoregressive VLM does not become diffusion-language-model research merely because it uses image diffusion as a perturbation.

General hallucination benchmarks without a diffusion-model research contribution are excluded. A benchmark paper qualifies only when it directly studies hallucinations in diffusion language or vision-language models.

## Add or update a paper

1. Search `data/papers.json` by title, authors, and versionless arXiv ID. A preprint, its revisions, and its conference version normally share one record. Preserve its stable `id` when the title changes.
2. Read the abstract and relevant experiment/method sections in a primary source. Use arXiv, official proceedings, OpenReview, or an author-associated project/repository. Search snippets and aggregators can identify leads but cannot establish acceptance or a paper's claims.
3. Copy a nearby record in `data/papers.json` and update every field. Use concise original annotations. State any important scope limitation, supervision requirement, external evidence, or extra model calls in the notes. Avoid unsupported performance rankings.
4. Record a source for the paper and any venue claim, and set `checked` to the date of that verification. Update `last_reviewed` after the literature review; do not refresh every record's date if it was not rechecked.
5. Run the commands below and commit the data together with all regenerated files. Edit README prose in `templates/README.md`, not in the generated README.

```bash
python scripts/catalog.py
python scripts/catalog.py --check
```

Python 3.10 or newer is sufficient; no third-party package is required. CI runs the same consistency check. It checks structure and generated files, not scientific validity or remote link availability.

## Record format

| Fields | Convention |
| --- | --- |
| `id`, `short_name` | Stable lowercase hyphenated ID; readable method name or short title. |
| `title`, `authors` | Exact paper title and ordered authors; prefer `Family, Given` for BibTeX. Keep anonymous authors anonymous. |
| `date`, `date_type` | First arXiv submission date with `arxiv_submitted`; otherwise official publication date with `proceedings_published`. Preserve `YYYY-MM` when only a month is available. Use `null` and `unknown` if not verified. Do not infer a date from an arXiv identifier. |
| `group` | One of `text-detection`, `text-mitigation`, `text-analysis`, `multimodal`. |
| `tasks` | One or more task tags from `TASKS` in `scripts/catalog.py`; no duplicates. |
| `summary_en` | One or two sentences for the English README describing the specific hallucination contribution. |
| `summary_zh`, `method_zh`, `caveat_zh` | Brief Chinese contribution, mechanism, and reading caveat for the companion notes. |
| `arxiv_id`, `paper_url` | Versionless ID and matching `https://arxiv.org/abs/...`, or `null` plus an official paper URL. |
| `publication_status` | `preprint`, `accepted`, `published`, or `unverified`. A submission is not an acceptance. |
| `venue`, `venue_url` | Exact venue/track and supporting URL; `null` when unverified. Identify workshops explicitly. Label an author-reported acceptance when official proceedings are not yet available. |
| `code_url`, `project_url` | Verified author-associated links, or `null`. Do not guess repository names. |
| `code_status` | `author_link` when `code_url` is supplied; otherwise `not_verified`. This does not certify reproducibility. |
| `sources` | Unique primary-source URLs supporting the entry; must include `paper_url` and the source of any accepted/published venue claim. |
| `checked` | Date on which the entry was checked, in `YYYY-MM-DD`. |

`references.bib` intentionally cites the linked manuscript and records venue status in a note. It is not a substitute for a publisher's final citation export.

## Unresolved leads and corrections

If a candidate's actual paper cannot be inspected, add it to the pending section of [the search log](docs/SEARCH_LOG.md#pending-verification) with the source and unresolved question. Do not inflate the main count with inaccessible or merely rumored papers.

For corrections, supply the primary source and describe what changed. Recheck author order, titles, venue/track, and code links when replacing a preprint with a later version. Keep the README in English. Do not upload third-party PDFs, scraped abstracts, model weights, or datasets.
