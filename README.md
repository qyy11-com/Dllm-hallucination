# Hallucination in Diffusion Language Models

A curated reading list on **hallucination detection, mitigation, and evaluation in diffusion language models**, including multimodal diffusion vision-language models. Start with **[TraceDet](https://arxiv.org/abs/2510.01274)**, then follow the task-oriented sections below.

**Last literature review: 2026-12-10 · 24 directly relevant papers · 5 evaluation references**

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

<a id="text-detection"></a>

## Text-only hallucination detection (6)

| Source date | Paper | Publication | Contribution / resources |
| --- | --- | --- | --- |
| 2025-09-30 | [TraceDet: Hallucination Detection from the Decoding Trace of Diffusion Large Language Models](https://arxiv.org/abs/2510.01274) | [ICLR 2026](https://openreview.net/forum?id=4puxTouUSV) (published) | Learns informative sub-traces of token entropy across denoising steps to detect hallucinated responses.<br>[Code](https://github.com/chang-sx/TraceDet) · [Notes](docs/NOTES.zh-CN.md#tracedet) |
| 2026-02-08 | [TDGNet: Hallucination Detection in Diffusion Language Models via Temporal Dynamic Graphs](https://arxiv.org/abs/2602.08048) | [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.2479/) (published) | Models evolving token-attention graphs and temporal memories to aggregate hallucination evidence across denoising.<br>[Notes](docs/NOTES.zh-CN.md#tdgnet) |
| 2026-03-17 | [DynHD: Hallucination Detection for Diffusion Large Language Models via Denoising Dynamics Deviation Learning](https://arxiv.org/abs/2603.16459) | [Findings of EMNLP 2026](https://aclanthology.org/2026.findings-emnlp.368/) (published) | Builds semantic-aware uncertainty evidence and detects deviations from learned reference denoising dynamics.<br>[Code](https://github.com/qyy11-com/DynHD) · [Notes](docs/NOTES.zh-CN.md#dynhd) |
| 2026-04-28 | [HIVE: Hidden-Evidence Verification for Hallucination Detection in Diffusion Large Language Models](https://arxiv.org/abs/2604.26139) | Preprint | Selects step-layer hidden evidence and conditions a verifier through continuous prefixes to score and diagnose hallucinations.<br>[Notes](docs/NOTES.zh-CN.md#hive) |
| 2026-06-29 | [TRE: Training-Free Hallucination Detection for Diffusion Language Models](https://arxiv.org/abs/2607.22661) | [EACL 2027 (author-reported)](https://yixinliu233.github.io/publications/) (accepted) | A parameter-free, single-run detector that aggregates the entropy of newly revealed tokens with greater weight on later steps.<br>[Notes](docs/NOTES.zh-CN.md#tre) |
| 2026-07-24 | [DeMTS: Denoising Trajectories as Multivariate Time Series for Hallucination Detection in Diffusion Language Models](https://arxiv.org/abs/2608.14632) | [AAAI 2027 (author-reported)](https://yixinliu233.github.io/publications/) (accepted) | Preserves token-step uncertainty structure through latent-variable assignment and multivariate temporal modeling.<br>[Notes](docs/NOTES.zh-CN.md#demts) |

<a id="text-mitigation"></a>

## Text-only hallucination mitigation (3)

| Source date | Paper | Publication | Contribution / resources |
| --- | --- | --- | --- |
| 2026-04-02 | [OSCAR: Orchestrated Self-verification and Cross-path Refinement](https://arxiv.org/abs/2604.01624) | Preprint | Localizes uncertain commitments across multiple denoising chains, then uses retrieved evidence for targeted remasking.<br>[Code](https://github.com/coral-lab-asu/Oscar-DLLM-Hallucination-Reduction) · [Notes](docs/NOTES.zh-CN.md#oscar) |
| 2026-10-13 | [TRACESTEER: Trace Driven Activation Steering for Hallucination Mitigation in Diffusion Language Models](https://arxiv.org/abs/2610.18173) | Preprint | Learns adaptive activation steering directions and strengths from preceding denoising predictions to improve factual reliability.<br>[Notes](docs/NOTES.zh-CN.md#tracesteer) |
| 2026-12-08 | [Not All Errors Are Final: Hallucination Mitigation as Trajectory Search in Diffusion Language Models](https://arxiv.org/abs/2612.13589) | Preprint | Uses late evidence from previous trajectories to guide early repairs in subsequent runs, with risk-calibrated trajectory search.<br>[Notes](docs/NOTES.zh-CN.md#retrace) |

<a id="text-analysis"></a>

## Hallucination analysis and faithfulness evaluation (4)

| Source date | Paper | Publication | Contribution / resources |
| --- | --- | --- | --- |
| 2026-04-12 | [Lost in Diffusion: Uncovering Hallucination Patterns and Failure Modes in Diffusion Large Language Models](https://arxiv.org/abs/2604.10556) | [Findings of ACL 2026](https://aclanthology.org/2026.findings-acl.882/) (published) | Compares hallucination patterns under controlled model comparisons and diagnoses diffusion-specific failure modes.<br>[Code](https://github.com/ZeroLoss-Lab/Lost-in-Diffusion) · [Notes](docs/NOTES.zh-CN.md#lost-in-diffusion) |
| 2026-09-25 | [The Detectability Gap: Hidden Heterogeneity in Hallucination Detection Across Language Models](https://arxiv.org/abs/2609.35860) | [GlobalSouthAI @ NeurIPS 2026 (workshop)](https://arxiv.org/abs/2609.35860) (accepted) | Studies consistently wrong versus variable wrong answers, including diffusion trajectories, to expose gaps hidden by aggregate detection scores.<br>[Notes](docs/NOTES.zh-CN.md#detectability-gap) |
| 2026-10-21 | [A Diagnostic Study of Faithfulness in Diffusion Language Models for Table-to-Text Generation](https://arxiv.org/abs/2610.29602) | Preprint | Diagnoses unsupported entity substitutions and separates source-table faithfulness from reference similarity in diffusion table-to-text generation.<br>[Notes](docs/NOTES.zh-CN.md#table-faithfulness) |
| Not verified | [Reasoning or Rationalization? Probing the Logic of Diffusion Models](https://openreview.net/pdf?id=BciL4yYAQJ) | Anonymous manuscript; publication status unverified | Analyzes early verdict commitment, refinement drift, and fabricated justifications for incorrect verdicts in diffusion fact verification.<br>[Notes](docs/NOTES.zh-CN.md#reasoning-rationalization) |

<a id="multimodal"></a>

## Multimodal diffusion hallucinations (11)

| Source date | Paper | Publication | Contribution / resources |
| --- | --- | --- | --- |
| 2026-03-26 | [Seeing to Ground: Visual Attention for Hallucination-Resilient MDLLMs](https://arxiv.org/abs/2603.25711) | [ECCV 2026](https://animesh-007.github.io/VISAGE-ECCV26/) (published) | Uses spatial visual-attention entropy and head consensus to rerank token commitments toward visually grounded predictions.<br>[Project](https://animesh-007.github.io/VISAGE-ECCV26/) · [Notes](docs/NOTES.zh-CN.md#visage) |
| 2026-07 | [Fixing Semantic Blind Spots in Anchor Tokens of dMLLMs](https://aclanthology.org/2026.findings-acl.966/) | [Findings of ACL 2026](https://aclanthology.org/2026.findings-acl.966/) (published) | Mitigates visual hallucinations by addressing attention sinks and distance-related blind spots in semantic anchor tokens.<br>[Notes](docs/NOTES.zh-CN.md#edar) |
| 2026-07 | [When Diffusion Language Models Hesitate: Detecting and Correcting Visual Hallucinations via Confidence Fluctuation](https://proceedings.mlr.press/v306/song26d.html) | [ICML 2026](https://proceedings.mlr.press/v306/song26d.html) (published) | Detects uncertain spans through confidence fluctuations and corrects them by revisiting visual evidence and remasking in place.<br>[Code](https://github.com/SongWZ3214/VGR) · [Notes](docs/NOTES.zh-CN.md#vgr) |
| 2026-08-08 | [Wiener Representation Filtering for VLM Hallucination Suppression](https://arxiv.org/abs/2608.08167) | Preprint | Filters hallucination-associated representation components using offline covariance calibration; includes discrete-diffusion VLM evaluation.<br>[Notes](docs/NOTES.zh-CN.md#wiener-filtering) |
| 2026-09-01 | [Reliability Challenges in Diffusion Vision-Language Models](https://arxiv.org/abs/2609.01318) | [EMNLP 2026](https://aclanthology.org/2026.emnlp-main.2561/) (published) | Evaluates visual hallucination and reliability in diffusion VLMs, including answer biases and commit-step confidence signals.<br>[Notes](docs/NOTES.zh-CN.md#reliability-dvlm) |
| 2026-09-19 | [Unmasking-Time Visual Calibration for Hallucination Mitigation in Multimodal Discrete Diffusion Language Models](https://link.springer.com/chapter/10.1007/978-3-032-37422-6_19) | [ECCV 2026](https://link.springer.com/chapter/10.1007/978-3-032-37422-6_19) (published) | Injects offline visual calibration signals only at still-masked positions to reduce object hallucinations without extra inference passes.<br>[Code](https://github.com/THU-BPM/UVC) · [Notes](docs/NOTES.zh-CN.md#uvc) |
| 2026-09-28 | [Before the Token Commits: Trajectory-Level Benchmarking of Visual Hallucinations in Diffusion VLMs](https://arxiv.org/abs/2609.34772) | Preprint | Benchmarks visual hallucinations before and after token commitment; proposes PGS to intervene in still-masked answer states.<br>[Notes](docs/NOTES.zh-CN.md#dynahall) |
| 2026-10-14 | [Rethinking in Spikes: Mitigating Hallucinations in MDLMs with Step-Aware Decoding](https://arxiv.org/abs/2611.12901) | [NeurIPS 2026](https://neurips.cc/virtual/2026/poster/153158) (accepted) | Detects entropy spikes and switches temporarily to continuous latent refinement before committing discrete tokens.<br>[Notes](docs/NOTES.zh-CN.md#steprefine) |
| 2026-11-03 | [VIGOR: Visual Gain Ordering for Hallucination Mitigation in Multimodal Discrete Diffusion Language Models](https://arxiv.org/abs/2611.05066) | [NeurIPS 2026](https://arxiv.org/abs/2611.05066) (accepted) | Reorders unmasking using counterfactual visual evidence from image-conditioned and visual-ablation passes.<br>[Code](https://github.com/THU-BPM/Vigor) · [Notes](docs/NOTES.zh-CN.md#vigor) |
| 2026-11-23 | [Look Before You Commit: Visual-Evidence-Guided Decoding for Multimodal Diffusion Language Models](https://arxiv.org/abs/2611.31677) | Preprint | Uses evidence-adjusted candidate scores and dual commitment gates to address confident predictions unsupported by the image.<br>[Notes](docs/NOTES.zh-CN.md#cd-apc) |
| 2026-12-02 | [Additive write-time verification corrects early-committed visual errors](https://arxiv.org/abs/2612.04227) | Preprint | Combines external verification with commit-time predictions to correct visual claims before errors propagate; evaluates diffusion and AR models.<br>[Notes](docs/NOTES.zh-CN.md#write-time-verification) |

<a id="benchmark"></a>

## General hallucination and factuality evaluation references (5)

These references concern hallucination or factual reliability, but are **not diffusion-specific contributions**.

| Source date | Paper | Publication | Contribution / resources |
| --- | --- | --- | --- |
| 2018-09-06 | [Object Hallucination in Image Captioning](https://arxiv.org/abs/1809.02156) | [EMNLP 2018](https://aclanthology.org/D18-1437/) (published) | Caption-level and object-instance-level evaluation of hallucinated objects in image descriptions.<br>[Notes](docs/NOTES.zh-CN.md#chair) |
| 2021-09-08 | [TruthfulQA: Measuring How Models Mimic Human Falsehoods](https://arxiv.org/abs/2109.07958) | [ACL 2022](https://aclanthology.org/2022.acl-long.229/) (published) | Evaluates whether language models reproduce common false beliefs; used as a factual-reliability evaluation reference.<br>[Notes](docs/NOTES.zh-CN.md#truthfulqa) |
| 2023-05-17 | [Evaluating Object Hallucination in Large Vision-Language Models](https://arxiv.org/abs/2305.10355) | [EMNLP 2023](https://aclanthology.org/2023.emnlp-main.20/) (published) | Object-existence questions for evaluating visual object hallucinations under different negative-sampling settings.<br>[Notes](docs/NOTES.zh-CN.md#pope) |
| 2023-10-23 | [HallusionBench: An Advanced Diagnostic Suite for Entangled Language Hallucination and Visual Illusion in Large Vision-Language Models](https://arxiv.org/abs/2310.14566) | [CVPR 2024](https://openaccess.thecvf.com/content/CVPR2024/papers/Guan_HallusionBench_An_Advanced_Diagnostic_Suite_for_Entangled_Language_Hallucination_and_CVPR_2024_paper.pdf) (published) | A diagnostic benchmark for language hallucination and visual illusion in image-context reasoning.<br>[Notes](docs/NOTES.zh-CN.md#hallusionbench) |
| 2023-12-31 | [RAGTruth: A Hallucination Corpus for Developing Trustworthy Retrieval-Augmented Language Models](https://arxiv.org/abs/2401.00396) | [ACL 2024](https://aclanthology.org/2024.acl-long.585/) (published) | A corpus for analyzing hallucinations, including span-level annotations, in retrieval-augmented generation.<br>[Notes](docs/NOTES.zh-CN.md#ragtruth) |

## Maintaining the list

Edit [data/papers.json](data/papers.json), retain a primary-source link and verification date, and regenerate the bibliography:

```bash
python scripts/catalog.py
python scripts/catalog.py --check
```

The same records generate this README, [BibTeX](references.bib), [CSV](data/papers.csv), and [reading notes in Chinese](docs/NOTES.zh-CN.md). The [contribution guide](CONTRIBUTING.md) explains inclusion rules, duplicate handling, and publication-status updates. Suggestions and corrections are welcome through an issue or pull request.

Paper PDFs, datasets, and code remain with their original authors and publishers; this repository stores links and original short annotations.
