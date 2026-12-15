# Hallucination in Diffusion Language Models

Research on detecting, explaining and reducing unsupported claims in diffusion language models and diffusion vision-language models.

**{{CORE_COUNT}} papers** · Reviewed {{DATE}} · [BibTeX](references.bib) · [CSV](data/papers.csv) · [Chinese reading notes](docs/NOTES.zh-CN.md) · [Search log](docs/SEARCH_LOG.md)

**Text** · {{TEXT_NAV}}

**Vision and language** · {{VISUAL_NAV}}

Each paper appears once under its primary task. The last column identifies the evidence for inclusion. For studies comparing architectures, the category follows the **diffusion** experiment. General hallucination benchmarks, image generators and purely autoregressive systems are outside the scope.

Dates refer to the first arXiv submission, the proceedings release or the creation of an OpenReview record. **{{ABSTRACT_COUNT}} anonymous submissions** are supported by archived author abstracts. Their rows link to the individual records and carry no acceptance claim. [Screening decisions and unresolved leads](docs/SEARCH_LOG.md#pending-verification) are documented separately.

{{TABLES}}

## Contributing

[Suggest a paper](https://github.com/qyy11-com/Dllm-hallucination/issues/new?template=paper.yml) or follow the [contribution guide](CONTRIBUTING.md). To update the list, edit [data/papers.json](data/papers.json) and run the following commands with Python 3.10 or later.

```bash
python scripts/catalog.py
python scripts/catalog.py --check
```

The catalog generates this page, the reading notes, BibTeX and CSV. Code links point to author resources. The listed experiments have not been independently reproduced here.
