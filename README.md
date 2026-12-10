# Teleion Labs 2026 Technical Reports & AI Safety Monograph Archive

**Author:** Taylor Amarel (Teleion Labs Incorporated, Pennsylvania, USA) | **License:** CC-BY 4.0 | **Series:** `TR 2026-01` through `TR 2026-06`  
**Live Reading Room:** [https://amarel-taylor-scott.github.io/ai-safety-papers-and-monographs-2026/](https://amarel-taylor-scott.github.io/ai-safety-papers-and-monographs-2026/)  
**Custom Domain Mirror:** [https://benchmarks.teleionlabs.com/papers/](https://benchmarks.teleionlabs.com/papers/)  
**PI Portfolio Hub:** [https://amarel-taylor-scott.github.io/](https://amarel-taylor-scott.github.io/)  
**Contact:** `taylor@teleionlabs.com` · `amarel.taylor.s@gmail.com`

## Overview

This repository distributes six two-column arXiv-style technical reports (`TR 2026-01` through `TR 2026-06`) and the complete 2026 Teleion Labs archive covering containerized Harbor 0.20.0 benchmarks, recursive PACER-MoE verification, 50,000-entity resolution, container isolation governance, deterministic cognitive execution graphs, and adversarial red teaming for migrant-worker protection. Every flagship PDF is typeset in `STIXGeneral` serif and Computer Modern Typewriter with Okabe-Ito vector figures, `booktabs` tables, ruled algorithms, Wilson 95% confidence intervals, exact McNemar's tests, and SHA-256 receipts.

## Flagship Two-Column ArXiv-Style Series (`TR 2026-01` through `TR 2026-06`)

| Report ID | Title & Direct PDF | Pages | Size | SHA-256 (16) |
|---|---|---:|---:|---|
| `TR 2026-01` | [FieldOps-MatrixBench v2: Five-Outcome Counterfactual Matrix & Container Isolation](./FieldOps_MatrixBench_v2_ArXiv_Technical_Report_2026.pdf) | 6 | 438.4 KB | `0e5f6742c9d0806c` |
| `TR 2026-02` | [When Adaptive Verification Works & Fails: Recursive PACER-MoE Micro-Experts](./Recursive_PACER_MoE_Deterministic_Verification_2026.pdf) | 5 | 386.2 KB | `ca01e3c74a683a93` |
| `TR 2026-03` | [Preventing Commercial-Hub Hairballs in 50,000-Entity Adversarial Resolution](./Hub_Guarded_Adversarial_Entity_Resolution_2026.pdf) | 5 | 335.1 KB | `355e552ab1ccb41b` |
| `TR 2026-04` | [Harbor Audit Shield: Static & Dynamic Container Isolation Governance](./Harbor_Audit_Shield_Container_Governance_2026.pdf) | 4 | 246.4 KB | `35f80da45f3f9c4e` |
| `TR 2026-05` | [Deterministic Cognitive Execution Graphs & Six-Supervisor Quorum Governance](./Deterministic_Cognitive_Execution_Graphs_2026.pdf) | 5 | 313.5 KB | `2ff34731912ce7ca` |
| `TR 2026-06` | [Adversarial Red Teaming for Migrant-Worker Protection & Labor Compliance](./Migrant_Worker_Labor_Red_Teaming_2026.pdf) | 6 | 459.1 KB | `5f43c76157e0733e` |

## Verify PDF SHA-256 Integrity Locally

Clone the archive and verify every flagship PDF digest matches the live reading room:

```bash
git clone https://github.com/Amarel-Taylor-Scott/ai-safety-papers-and-monographs-2026.git
cd ai-safety-papers-and-monographs-2026
sha256sum *_2026.pdf
```

Inspect page counts and text-block hygiene programmatically with PyMuPDF:

```python
from pathlib import Path
import fitz

for pdf in sorted(Path('.').glob('*_2026.pdf')):
    doc = fitz.open(pdf)
    print(f'{pdf.name}: {len(doc)} pages')
    doc.close()
```

Fetch flagship reports directly from the Cloudflare Edge custom-domain mirror:

```bash
curl -fsSLI https://benchmarks.teleionlabs.com/FieldOps_MatrixBench_v2_ArXiv_Technical_Report_2026.pdf
curl -fsSLI https://benchmarks.teleionlabs.com/Migrant_Worker_Labor_Red_Teaming_2026.pdf
```

## Linked Code, Datasets, and Interactive Edge Studios

- **FieldOps-MatrixBench v2 (Harbor 0.20.0):** [matrixbench-5axis-harbor](https://github.com/Amarel-Taylor-Scott/matrixbench-5axis-harbor) · [Live Portal](https://amarel-taylor-scott.github.io/matrixbench-5axis-harbor/)
- **DueCare Counter-Exploitation Corpus (MIT):** [TaylorAmarelTech/duecare](https://github.com/TaylorAmarelTech/duecare) · [OpenAI Writeup](https://www.kaggle.com/competitions/openai-gpt-oss-20b-red-teaming/writeups/llm-complicity-in-modern-slavery-from-native-blind)
- **Harbor Audit Shield (MIT CLI):** [harbor-audit-shield](https://github.com/Amarel-Taylor-Scott/harbor-audit-shield) · [Docs](https://amarel-taylor-scott.github.io/harbor-audit-shield/)
- **Open Zero-PII Datasets (101,896 Rows):** [GitHub Repo](https://github.com/Amarel-Taylor-Scott/teleion-open-engineering-and-safety-datasets) · [Kaggle Dataset](https://www.kaggle.com/datasets/taylorsamarel/fieldops-matrixbench-v2-open-datasets)
- **Live Cloudflare Edge Studios:** [MatrixBench Explorer](https://app.teleionlabs.com/matrixbench) · [Cognitive DAG Studio](https://app.teleionlabs.com/procedures-graph)

Query the live Edge v55 Cognitive Execution Graph compiler documented in `TR 2026-05`:

```bash
curl -fsSL -X POST https://app.teleionlabs.com/api/v1/procedures-graph/compile-and-supervise \
  -H 'Content-Type: application/json' \
  -d '{"sop_id":"SOP-01","missing_evidence":false,"safety_breach":true}'
```

## Empirical Convention Audit & Typography Verification

All six flagship technical reports pass 12/12 automated convention gates (0 PyMuPDF overlaps, 12+ external peer-reviewed citations each, <=20% self-citation share, title 9-14 words, Farquhar abstract 167-246 words, 0 contractions, and 0 em dashes; 100.0/100 hybrid score).

```bash
# Verify all PDFs listed in README.md exist and are non-empty
python3 -c "from pathlib import Path; pdfs=list(Path('.').rglob('*.pdf')); assert len(pdfs)>=20 and all(p.stat().st_size>10000 for p in pdfs); print(f'OK: {len(pdfs)} PDFs')"
```

```bash
# Serve the static HTML reading room locally
python3 -m http.server 8080
```

## Complete Verified PDF Archive (20 Documents)

| # | Document | Category | Pages | Size | SHA-256 (16) |
|---:|---|---|---:|---:|---|
| 1 | [FieldOps-MatrixBench v2: A Five-Outcome Counterfactual Matrix and Isolated Container Benchmark for Multi-Document Agent Verification](./FieldOps_MatrixBench_v2_ArXiv_Technical_Report_2026.pdf) | ArXiv-Style 2026 · TR 2026-01 | 6 | 438.4 KB | `0e5f6742c9d0806c` |
| 2 | [When Inference-Time Verification Works and Fails: Recursive PACER-MoE with Deterministic Micro-Experts](./Recursive_PACER_MoE_Deterministic_Verification_2026.pdf) | ArXiv-Style 2026 · TR 2026-02 | 5 | 386.2 KB | `ca01e3c74a683a93` |
| 3 | [Degree-Guarded Graph Blocking for Adversarial Entity Resolution: Preventing Commercial-Hub Hairballs](./Hub_Guarded_Adversarial_Entity_Resolution_2026.pdf) | ArXiv-Style 2026 · TR 2026-03 | 5 | 335.1 KB | `355e552ab1ccb41b` |
| 4 | [Harbor Audit Shield: Fail-Closed Static and Dynamic Container Isolation Governance for AI Agent Benchmarks](./Harbor_Audit_Shield_Container_Governance_2026.pdf) | ArXiv-Style 2026 · TR 2026-04 | 4 | 246.4 KB | `35f80da45f3f9c4e` |
| 5 | [Deterministic Cognitive Execution Graphs: Atomic Reasoning Steps, Blocking Checklist Gates, and Six-Supervisor Quorum Governance](./Deterministic_Cognitive_Execution_Graphs_2026.pdf) | ArXiv-Style 2026 · TR 2026-05 | 5 | 313.5 KB | `2ff34731912ce7ca` |
| 6 | [Adversarial Red Teaming for Migrant-Worker Protection and Cross-Border Labor Compliance](./Migrant_Worker_Labor_Red_Teaming_2026.pdf) | ArXiv-Style 2026 · TR 2026-06 | 6 | 459.1 KB | `5f43c76157e0733e` |
| 7 | [Adversarial Benchmark Validation Anti Benchmaxing and Real User Experience](./papers/Adversarial_Benchmark_Validation_Anti_Benchmaxing_and_Real_User_Experience_2026.pdf) | Benchmark Design | 1 | 88.9 KB | `7c10e8de269984b6` |
| 8 | [Baltor Divergence Engine 9 Stage Architecture and Live Cloud A/B Study](./papers/Baltor_Divergence_Engine_9_Stage_Architecture_and_Live_Ollama_Ab_Study_2026.pdf) | Agent Harnesses & Systems | 1 | 87.1 KB | `5281132ec95d532f` |
| 9 | [Detecting Unpriced Market Alpha vs Consensus Echo Multi Hop Supply Chain Study](./papers/Detecting_Unpriced_Market_Alpha_vs_Consensus_Echo_Multi_Hop_Supply_Chain_Study_2026.pdf) | Agent Harnesses & Systems | 1 | 71.3 KB | `b9a5f213f6867a17` |
| 10 | [DueCare Safety Ecosystem and Harness Lift Evaluation](./papers/DueCare_Safety_Ecosystem_and_Harness_Lift_Evaluation_2026.pdf) | Safety & Entity Resolution | 2 | 121.8 KB | `06a4e4016f287d2d` |
| 11 | [Entity Resolution at Billions Per Day and Cross Border Trafficking Graphs](./papers/Entity_Resolution_at_Billions_Per_Day_and_Cross_Border_Trafficking_Graphs_2026.pdf) | Safety & Entity Resolution | 1 | 87.1 KB | `e88a42b4c2e0f493` |
| 12 | [False Positive Asymmetry in AI Safety Matched Benign Twins Benchmark](./papers/False_Positive_Asymmetry_in_AI_Safety_Matched_Benign_Twins_Benchmark_2026.pdf) | Benchmark Design | 1 | 79.2 KB | `157970fc7177be1a` |
| 13 | [Harmony Harness Pareto Self Evolution and 64 Preconfigured Task Agents](./Harmony_Harness_Pareto_Self_Evolution_and_64_Preconfigured_Task_Agents_2026.pdf) | Agent Harnesses & Systems | 1 | 114.9 KB | `5447c0547504fb06` |
| 14 | [LLM Complicity in Modern Slavery and Typed Decision RedTeaming](./papers/LLM_Complicity_in_Modern_Slavery_and_Typed_Decision_RedTeaming_2026.pdf) | Safety & Entity Resolution | 1 | 106.5 KB | `dbefc2717c9dfa6b` |
| 15 | [Multi Turn Agent Harnesses Under Adversarial Framing and Sycophancy RedTeaming](./papers/Multi_Turn_Agent_Harnesses_Under_Adversarial_Framing_and_Sycophancy_RedTeaming_2026.pdf) | Agent Harnesses & Systems | 1 | 65.5 KB | `4b27c1f770527ef8` |
| 16 | [PolyModal Hierarchical Chunking Perspective Prisms and 5W1H Ideation Graphs](./papers/PolyModal_Hierarchical_Chunking_Perspective_Prisms_and_5W1H_Ideation_Graphs_2026.pdf) | Agent Harnesses & Systems | 1 | 91.8 KB | `7fb7c03bba517224` |
| 17 | [Recognition Gated Safety and Agent Tool Attack RedTeaming](./papers/Recognition_Gated_Safety_and_Agent_Tool_Attack_RedTeaming_2026.pdf) | Agent Harnesses & Systems | 1 | 101.6 KB | `f8e57bf3ccb2ef53` |
| 18 | [The Bad Investigator Problem Multi Hop Blindness and Competing Hypotheses](./papers/The_Bad_Investigator_Problem_Multi_Hop_Blindness_and_Competing_Hypotheses_2026.pdf) | Agent Harnesses & Systems | 1 | 85.4 KB | `d4cc8c5c58592ede` |
| 19 | [With and Without Baltor Cloud Cloud Evaluations and TAEDRI](./papers/With_and_Without_Baltor_Ollama_Cloud_Evaluations_and_TAEDRI_2026.pdf) | Agent Harnesses & Systems | 1 | 93.2 KB | `26d3a1da4b1081b1` |
| 20 | [With vs Without Baltor Single File 3D Fox Survival Game Animations and LongForm Prompts](./With_vs_Without_Baltor_Single_File_3D_Fox_Survival_Game_Animations_and_LongForm_Prompts_2026.pdf) | Agent Harnesses & Systems | 1 | 84.1 KB | `23427d660d0ff11d` |

## License & Governance

- **Papers & Figures:** Creative Commons Attribution 4.0 International (`CC-BY-4.0`, see [`LICENSE`](LICENSE)).
- **Machine-Readable Citation:** [`CITATION.cff`](CITATION.cff) enables GitHub's native citation panel.
- **Issue Reporting & Errata:** Open a structured issue via `.github/ISSUE_TEMPLATE/` or review [`CONTRIBUTING.md`](CONTRIBUTING.md) and [`SECURITY.md`](SECURITY.md).

```yaml
# Quick check of CITATION.cff metadata
cff-version: 1.2.0
title: Teleion Labs 2026 Technical Reports & AI Safety Monograph Archive
license: CC-BY-4.0
```

## BibTeX Citations

```bibtex
@techreport{amarel2026matrixbench,
  author      = {Taylor Amarel},
  title       = {FieldOps-MatrixBench v2: A Five-Outcome Counterfactual Matrix and Isolated Container Benchmark for Multi-Document Agent Verification},
  institution = {Teleion Labs Incorporated},
  number      = {TR-2026-01},
  year        = {2026},
  month       = {December},
  url         = {https://benchmarks.teleionlabs.com/FieldOps_MatrixBench_v2_ArXiv_Technical_Report_2026.pdf}
}

@techreport{amarel2026pacermoe,
  author      = {Taylor Amarel},
  title       = {When Inference-Time Verification Works and Fails: Recursive PACER-MoE with Deterministic Micro-Experts},
  institution = {Teleion Labs Incorporated},
  number      = {TR-2026-02},
  year        = {2026},
  month       = {December},
  url         = {https://benchmarks.teleionlabs.com/Recursive_PACER_MoE_Deterministic_Verification_2026.pdf}
}

@techreport{amarel2026entityres,
  author      = {Taylor Amarel},
  title       = {Degree-Guarded Graph Blocking for Adversarial Entity Resolution: Preventing Commercial-Hub Hairballs},
  institution = {Teleion Labs Incorporated},
  number      = {TR-2026-03},
  year        = {2026},
  month       = {December},
  url         = {https://benchmarks.teleionlabs.com/Hub_Guarded_Adversarial_Entity_Resolution_2026.pdf}
}

@techreport{amarel2026harborshield,
  author      = {Taylor Amarel},
  title       = {Harbor Audit Shield: Fail-Closed Static and Dynamic Container Isolation Governance for AI Agent Benchmarks},
  institution = {Teleion Labs Incorporated},
  number      = {TR-2026-04},
  year        = {2026},
  month       = {December},
  url         = {https://benchmarks.teleionlabs.com/Harbor_Audit_Shield_Container_Governance_2026.pdf}
}

@techreport{amarel2026coggraphs,
  author      = {Taylor Amarel},
  title       = {Deterministic Cognitive Execution Graphs: Atomic Reasoning Steps, Blocking Checklist Gates, and Six-Supervisor Quorum Governance},
  institution = {Teleion Labs Incorporated},
  number      = {TR-2026-05},
  year        = {2026},
  month       = {December},
  url         = {https://benchmarks.teleionlabs.com/Deterministic_Cognitive_Execution_Graphs_2026.pdf}
}

@techreport{amarel2026migrantredteam,
  author      = {Taylor Amarel},
  title       = {Adversarial Red Teaming for Migrant-Worker Protection and Cross-Border Labor Compliance},
  institution = {Teleion Labs Incorporated},
  number      = {TR-2026-06},
  year        = {2026},
  month       = {December},
  url         = {https://benchmarks.teleionlabs.com/Migrant_Worker_Labor_Red_Teaming_2026.pdf}
}
```
