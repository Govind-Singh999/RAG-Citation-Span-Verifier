# RAG Citation Span Verifier

**GOVIND AI LABS — Govind Singh Kushwah**

Verify quoted citations against exact Unicode character offsets in fictional source documents and report missing sources or mismatches.

## Quick Start

Python 3.10+; standard library only. No external APIs.

```sh
python main.py examples/input.json
python -m unittest discover -s tests -v
```

## Example and Verification

Input: `examples/input.json`. Expected output: `examples/output.json`. Invalid inputs exit 2. 9 local tests passed, including positive and malformed-input CLI checks. See `TEST_REPORT.txt`. GitHub Actions is configured but has not run remotely.

## Scope and Limitations

Offline educational utility for fictional data. Exact Python Unicode character offsets, not byte offsets. Does not establish semantic support, entailment or source authenticity.

## Research Context and Attribution

- [docling-project/docling](https://github.com/docling-project/docling) — previously reported root license metadata: MIT; research reference only.
- [sgsatpute/Resume-Screening-RAG-Pipeline](https://github.com/sgsatpute/Resume-Screening-RAG-Pipeline) — previously reported root license metadata: not reported; research reference only.
- [devarintakmashido/RAGbasedProfileMatching](https://github.com/devarintakmashido/RAGbasedProfileMatching) — previously reported root license metadata: not reported; research reference only.

Independently written with AI assistance; no upstream source code, data, models or assets copied or bundled. Upstream licenses remain with their respective owners. Original contribution: MIT, as authorized by the repository owner.

Original contribution: MIT (see LICENSE). Upstream licenses and attribution remain unchanged.
