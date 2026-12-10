# Literature search record

## Review: 2026-12-10

The initial review starts from [TraceDet](https://arxiv.org/abs/2510.01274) and follows diffusion-language-model hallucination detection, mitigation, faithfulness analysis, and multimodal grounding. The catalog contains 24 directly relevant papers. One included anonymous manuscript has readable primary-source content but incomplete bibliographic metadata, explicitly marked in the catalog.

Scope refinement on 2026-12-10: general hallucination evaluation references were removed from the catalog and all exports. Entries must directly contribute to hallucination research on diffusion language or vision-language models.

This is a manually screened bibliography, not an exhaustive database export or a guarantee that every existing paper has been found. Search coverage depends on indexing and access to primary sources. No experiments were reproduced.

### Search approach

- Search general scholarly/web indexes using exact paper titles and combinations of `diffusion language model`, `dLLM`, `masked diffusion`, `diffusion vision-language`, `multimodal diffusion`, `hallucination`, `factuality`, `faithfulness`, `detection`, `mitigation`, `visual grounding`, and `denoising trajectory`.
- Follow related-work references and author/project links from TraceDet and later papers, including DynHD, TRE, DeMTS, OSCAR, ReTrace, and the multimodal studies.
- Check paper metadata and methods against arXiv abstracts/HTML, OpenReview manuscripts, ACL Anthology, PMLR, Springer proceedings, official conference listings, and author-associated repositories or publication pages.
- Deduplicate arXiv revisions and conference versions. Keep paper-level evidence in each record's `sources`, with a separate `checked` date.

Representative query families used in the initial sweep:

```text
TraceDet diffusion hallucination
"diffusion language models" "hallucination"
"masked diffusion" "hallucination detection"
"diffusion" "hallucination mitigation" language
"diffusion vision-language" hallucination
"multimodal diffusion" hallucination
"diffusion language" factuality faithfulness
"denoising trajectories" hallucination
```

Subsequent exact-title searches checked venue claims, code links, and recently discovered candidates. Aggregators were used for discovery only; entries rely on primary evidence. Do not interpret an arXiv month prefix as the submission date: several source pages report an earlier first-submission date.

### Publication-status decisions

- Published venue records are linked where available, including ACL Anthology, PMLR, OpenReview, and Springer.
- TRE and DeMTS are listed under EACL 2027 and AAAI 2027, respectively, on the [corresponding author's publication page](https://yixinliu233.github.io/publications/). Their catalog labels explicitly say **author-reported**; official proceedings remain to be checked when available.
- The Detectability Gap paper is marked as a **GlobalSouthAI workshop** acceptance at NeurIPS 2026, not a NeurIPS main-track paper, following its [arXiv comments](https://arxiv.org/abs/2609.35860).
- ReTrace remains a preprint because a primary-source acceptance statement was not verified in this review. Secondary venue claims are insufficient.
- [Reasoning or Rationalization? Probing the Logic of Diffusion Models](https://openreview.net/pdf?id=BciL4yYAQJ) is an anonymous manuscript whose indexed primary PDF discusses fabricated justifications and refinement drift in LLaDA. Authors, publication date, and venue status were not verified. Direct OpenReview access intermittently returns a browser check. Do not infer conference acceptance from the manuscript template.

## Pending verification

These leads are excluded from the paper counts and exports until their paper content and identity can be checked.

| Candidate | Available evidence | Required next check |
| --- | --- | --- |
| Masked-State Evidence for Correcting Object Hallucinations in Diffusion Vision-Language Models (EGCC) | A discovery listing links to [OpenReview](https://openreview.net/forum?id=3BJ0rWJ59T); direct paper access was blocked by a browser check and API access was unavailable. | Inspect the primary manuscript, confirm title/authors/date, diffusion-model experiments, and the proposed hallucination intervention. Do not treat an ICLR submission as accepted. |
| Trajectory Unified Entropy (TUE): A Training-Free Hallucination Detector for Masked Diffusion Language Models | An [author-associated Hugging Face dataset card](https://huggingface.co/datasets/linweitao/dllm-hallucination) names this paper and claims NeurIPS 2026. A matching primary paper or official conference entry was not verified; the linked code repository was unavailable during the review. | Obtain the paper and official venue evidence. Resolve its identity independently of TRE; the similar method names are not grounds for merging them. |

## Scope exclusions

- LLaDA, Dream, LLaDA-V, LaViDa, MMaDA, and other foundation releases are useful model context but are not included merely for introducing a diffusion model.
- Generic diffusion inference, acceleration, style steering, and uncertainty estimation are excluded unless a substantive hallucination study is verified.
- [DiSE](https://arxiv.org/html/2603.02760v2) was checked as a boundary case: its uncertainty experiments distinguish answer correctness on mathematical reasoning tasks. A mention of hallucination detection as a possible application is insufficient for this repository's narrower scope.
- Image-generation hallucination studies and visual contrastive decoding for purely autoregressive VLMs are outside the main scope. Cross-paradigm papers such as Wiener Representation Filtering and additive write-time verification are included because they actually evaluate diffusion VLMs.

## Next review

Repeat the query families, inspect new citations/related-work sections, revisit the pending leads, and check accepted papers for official proceedings. Append a dated review entry describing additions, removals, and unresolved questions. Only advance an individual record's `checked` date after reviewing its evidence.
