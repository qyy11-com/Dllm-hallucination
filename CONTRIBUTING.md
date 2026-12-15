# Contributing

A useful suggestion includes a paper link, the diffusion language model involved and the specific hallucination experiment. A section number, table or short description of the evaluation is usually enough to submit an [issue](https://github.com/qyy11-com/Dllm-hullucination/issues/new?template=paper.yml).

## Scope and classification

Include research that directly analyzes, detects or reduces fabricated facts, unsupported statements or visually ungrounded content using diffusion language or vision-language models. For mixed architectures, classify the diffusion experiment. When the diffusion model scores supplied text, use the verifier category.

Exclude general benchmarks, purely autoregressive models, image-only diffusion, incidental citations of diffusion research and work that measures only generic uncertainty or task accuracy. A source-grounded study should explicitly assess invented content or repair unsupported claims.

Give each paper one primary group and use task tags for additional contributions.

| Group | Main question |
| --- | --- |
| `text-detection` | Can the model’s generation trace reveal that its own answer is false? |
| `text-verification` | Can a diffusion model find unsupported content in text supplied to it? |
| `text-mitigation` | Can the method prevent or correct a false answer? |
| `text-analysis` | Which errors occur and when do detectors miss them? |
| `text-grounding` | Does a summary or description invent claims relative to a document, graph or table? |
| `visual-detection` | Can the study identify visual errors or measure how they emerge? |
| `multimodal` | Does choosing or ordering tokens differently improve image grounding? |
| `visual-states` | Does changing attention or hidden representations reduce visual hallucination? |
| `visual-repair` | Can the model verify or revise a specific visual claim? |

The text detection section automatically links mitigation and analysis papers tagged `detection`. Use this tag for an actual detection experiment.

## Evidence and version history

Prefer the paper, official proceedings or an author-hosted manuscript. Match conference versions and arXiv revisions to the same stable ID. Keep author order and title consistent with the linked version. Preserve anonymous authorship for anonymous submissions.

If an archived author abstract identifies the model class, hallucination task and method, the catalog can list it as `submission` with both its OpenReview forum and a direct link to the record. Explicitly describe the limits of abstract evidence. Titles, reviews or dataset cards alone belong in the [pending list](docs/SEARCH_LOG.md#pending-verification). Check for withdrawals and named public versions before adding an entry.

## Updating the files

1. Search [data/papers.json](data/papers.json) by title, arXiv ID and authors. Copy a similar record or update the existing one.
2. Check the experiment, write brief original annotations and record the URLs used. Update `checked` for that paper and `last_reviewed` for a new review. Record new search coverage in [the search log](docs/SEARCH_LOG.md).
3. Run the commands below from the repository root with Python 3.10 or newer. They use only the standard library.

```bash
python scripts/catalog.py
python scripts/catalog.py --check
```

Commit the JSON and the four generated files together. Change the English introduction in [templates/README.md](templates/README.md). CI checks record structure, duplicates and generated files. Scientific relevance and source availability need human review.

## Record fields

| Fields | Meaning |
| --- | --- |
| `id`, `short_name` | Stable lowercase ID with hyphens and a readable label. |
| `title`, `authors` | Exact title and ordered names in `Family, Given` form where applicable. |
| `date`, `date_type` | Use `arxiv_submitted` for the first submission, `proceedings_published` for proceedings or `openreview_created` for a submission record in UTC. Preserve partial dates. Use `null` with `unknown` for unsupported dates. |
| `group`, `tasks` | One primary group above and one or more tags from `TASKS` in [scripts/catalog.py](scripts/catalog.py). |
| `summary_en`, `evidence_en` | Main finding or method, followed by the model, task, metric or paper location that establishes relevance. |
| `summary_zh`, `method_zh`, `caveat_zh` | Contribution, mechanism and limitations for the Chinese reading notes. |
| `arxiv_id`, `paper_url` | Versionless ID and corresponding abstract URL, or `null` with a publisher or OpenReview link. |
| `publication_status` | `published`, `accepted`, `preprint`, `submission` or `unverified`. |
| `venue`, `venue_url` | Confirmed venue and supporting source for accepted or published work. Label author reports and workshops. Otherwise use `null`. |
| `archive_url` | Individual archived submission record for abstract-only entries. Otherwise use `null`. |
| `code_url`, `project_url`, `code_status` | Author links or `null`. Use `author_link` when code is linked and `not_verified` otherwise. |
| `sources`, `checked` | Unique supporting URLs including all paper, venue, archive, project and code links, and the verification date in `YYYY-MM-DD`. |

The BibTeX export cites the linked manuscript and records venue status in a note. Use publisher metadata for final proceedings citations.
