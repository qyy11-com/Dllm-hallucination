# Hallucination in Diffusion Language Models

A curated reading list on **hallucination detection, mitigation, and evaluation in diffusion language models**, including multimodal diffusion vision-language models. Start with **[TraceDet](https://arxiv.org/abs/2510.01274)**, then follow the task-oriented sections below.

**Last literature review: {{DATE}} · {{CORE_COUNT}} directly relevant papers · {{BENCHMARK_COUNT}} evaluation references**

[Text detection](#text-detection) · [Text mitigation](#text-mitigation) · [Analysis & evaluation](#text-analysis) · [Multimodal](#multimodal) · [Evaluation references](#benchmark) · [Search record](docs/SEARCH_LOG.md) · [Contributing](CONTRIBUTING.md)

## Scope

The main list requires both **a diffusion language or vision-language model** and **substantive analysis, detection, or mitigation of factual/grounding hallucinations**. Studies of unsupported claims, source faithfulness, or fabricated justifications are included when this connection is explicit. Cross-paradigm papers qualify when they actually evaluate diffusion models.

Generic foundation-model releases, inference acceleration, style/safety steering, and image-only diffusion hallucinations are outside the main list. Using image diffusion to perturb an autoregressive VLM's input is not sufficient for inclusion. General hallucination benchmarks are listed separately and are not counted as diffusion-specific research.

This is a source-checked living bibliography, not a claim of exhaustive coverage. Unresolved leads are recorded in the [search log](docs/SEARCH_LOG.md#pending-verification) rather than treated as confirmed papers. Dates follow the source's submission/publication metadata; month-only dates are preserved. A missing code link means **not verified**, not necessarily unavailable. Code links identify author-associated resources; experiments have not been reproduced here.

## Start here

1. **TraceDet → DynHD / TDGNet / HIVE / DeMTS:** compare entropy traces, learned dynamics, attention graphs, hidden evidence, and multivariate trajectories.
2. **TRE:** examine the single-run, training-free detection setting.
3. **OSCAR → TRACESTEER → ReTrace:** compare retrieval-assisted correction, learned activation steering, and trajectory search.
4. **Reliability Challenges → DynaHall → VGR / VISAGE / UVC / VIGOR / StepRefine / CD-APC:** move from multimodal diagnosis to visual evidence and commitment-aware interventions.

These are suggested reading routes, not a citation graph or performance ranking. “Training-free” does not imply no calibration data, no extra model calls, or no external evidence.

{{TABLES}}

## Maintaining the list

Edit [data/papers.json](data/papers.json), retain a primary-source link and verification date, and regenerate the bibliography:

```bash
python scripts/catalog.py
python scripts/catalog.py --check
```

The same records generate this README, [BibTeX](references.bib), [CSV](data/papers.csv), and [reading notes in Chinese](docs/NOTES.zh-CN.md). The [contribution guide](CONTRIBUTING.md) explains inclusion rules, duplicate handling, and publication-status updates. Suggestions and corrections are welcome through an issue or pull request.

Paper PDFs, datasets, and code remain with their original authors and publishers; this repository stores links and original short annotations.
