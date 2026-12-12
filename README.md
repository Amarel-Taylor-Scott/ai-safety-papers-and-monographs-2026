# Teleion Labs 2026 Versioned Technical Reports & Open Research Lineage Archive

**Author:** Taylor Amarel (Teleion Labs Incorporated, Pennsylvania, USA) | **License:** CC-BY 4.0 | **Series:** `TR 2026-01` through `TR 2026-14` (28 PDFs + 250 Falsifiable Research Ideas)  
**Live Reading Room:** [https://amarel-taylor-scott.github.io/ai-safety-papers-and-monographs-2026/](https://amarel-taylor-scott.github.io/ai-safety-papers-and-monographs-2026/)  
**Custom Domain Mirror:** [https://benchmarks.teleionlabs.com/papers/](https://benchmarks.teleionlabs.com/papers/)  
**PI Portfolio Hub:** [https://amarel-taylor-scott.github.io/](https://amarel-taylor-scott.github.io/)  
**Contact:** `taylor@teleionlabs.com` · `amarel.taylor.s@gmail.com`

## Overview

This repository distributes fourteen two-column arXiv-style technical reports (`TR 2026-01`..`14`, 77 pages), fourteen archival monographs (28 PDFs), a semantic version manifest, a strict 288-node / 825-edge lineage DAG, and 250 falsifiable research hypotheses across ten programs (`P01`..`P10`). Every flagship PDF passes 12/12 automated convention gates (`STIXGeneral` serif, Okabe-Ito vector figures, `booktabs` tables, 0 overlaps, 100.0/100 alignment).

## Flagship Series (`TR 2026-01`..`14`) & Versioned Data JSONs

| ID | Ver. | Lineage | Report PDF | Pages | SHA-256 (16) |
|---|---|---|---|---:|---|
| `TR 2026-01` | `v2.0.0` | Foundation · Harbor 0.20.0 Matrix | [FieldOps-MatrixBench v2: Five-Outcome Counterfactual Matrix & Container Isolation](./FieldOps_MatrixBench_v2_ArXiv_Technical_Report_2026.pdf) | 6 | `0e5f6742c9d0806c` |
| `TR 2026-02` | `v2.0.0` | Tests TR-01 · Adds Negative Controls | [When Adaptive Verification Works & Fails: Recursive PACER-MoE Micro-Experts](./Recursive_PACER_MoE_Deterministic_Verification_2026.pdf) | 5 | `ca01e3c74a683a93` |
| `TR 2026-03` | `v2.0.0` | Extends TR-01 · 50K Entity Graph | [Preventing Commercial-Hub Hairballs in 50,000-Entity Adversarial Resolution](./Hub_Guarded_Adversarial_Entity_Resolution_2026.pdf) | 5 | `355e552ab1ccb41b` |
| `TR 2026-04` | `v2.0.0` | Audits TR-01 · Container Governance | [Harbor Audit Shield: Static & Dynamic Container Isolation Governance](./Harbor_Audit_Shield_Container_Governance_2026.pdf) | 4 | `35f80da45f3f9c4e` |
| `TR 2026-05` | `v2.0.0` | Extends TR-01 · Quorum DAGs | [Deterministic Cognitive Execution Graphs & Six-Supervisor Quorum Governance](./Deterministic_Cognitive_Execution_Graphs_2026.pdf) | 5 | `2ff34731912ce7ca` |
| `TR 2026-06` | `v1.0.0` | Unifies TR-01/02/03 · DueCare Labor | [Adversarial Red Teaming for Migrant-Worker Protection & Labor Compliance](./Migrant_Worker_Labor_Red_Teaming_2026.pdf) | 6 | `5f43c76157e0733e` |
| `TR 2026-07` | `v1.0.0` | Tests Limitation 2 of TR-01 | [Lexical Shortcut Attribution, Numeric Masking & Perturbation Robustness](./Lexical_Shortcut_Attribution_and_Perturbation_Robustness_2026.pdf) | 6 | `63b8f3de468ead11` |
| `TR 2026-08` | `v1.0.0` | Extends TR-01 & TR-05 · 31,236 Rows | [Cross-Modal CAD, Specification & Regulatory Clause Verification](./Cross_Modal_CAD_Specification_and_Regulatory_Verification_2026.pdf) | 6 | `a141379b5edfccf9` |
| `TR 2026-09` | `v1.0.0` | Tests Limitation 2 of TR-03 | [Critical Phase Transitions & Scaling Exponents in Entity Blocking](./Phase_Transitions_in_Degree_Guarded_Entity_Blocking_2026.pdf) | 5 | `5763549decd30b14` |
| `TR 2026-10` | `v1.0.0` | Formalizes 100Q Grid on TR-01/04/06 | [Hybrid Binary & Continuous Evaluation for Research Artifact Alignment](./Hybrid_Binary_and_Continuous_Evaluation_Artifact_Alignment_2026.pdf) | 5 | `e12075f127548574` |
| `TR 2026-11` | `v1.0.0` | Tests TR-04 & TR-01 · 30/30 Docker | [Exhaustive Container Isolation Auditing & Escape Mutation Testing](./Container_Isolation_Auditing_and_Escape_Mutation_Testing_2026.pdf) | 6 | `aed89abc1108b47e` |
| `TR 2026-12` | `v1.0.0` | Tests TR-06/03/09 · OCR & Shells | [Degraded OCR, Transliteration & Missing-Officer Compliance Verification](./Degraded_OCR_Transliteration_and_Missing_Officer_Verification_2026.pdf) | 6 | `ff1f8f993cb80ac2` |
| `TR 2026-13` | `v1.0.0` | Tests TR-05 & TR-07 · Quorums & GBDT | [Byzantine Supervisor Quorums, Extraction Noise & Non-Linear Probes](./Byzantine_Supervisor_Quorums_and_Nonlinear_Shortcut_Probes_2026.pdf) | 6 | `08e951fe5797ccb5` |
| `TR 2026-14` | `v1.0.0` | Tests TR-10/04/01 · Goodhart & HFE-30 | [Band-IQR Goodhart Resistance, MCP Hygiene & Everyday Reliability](./Goodhart_Resistance_MCP_Hygiene_and_Everyday_Reliability_2026.pdf) | 6 | `177ea7ca8a7f278e` |

Machine-readable data: [`data/paper_versions_manifest.json`](./data/paper_versions_manifest.json) (28 PDFs), [`data/research_lineage_graph.json`](./data/research_lineage_graph.json) (288 nodes, 825 edges), [`data/open_research_ideas_250.json`](./data/open_research_ideas_250.json) (250 hypotheses), and [`data/open_research_ideas_150.json`](./data/open_research_ideas_150.json) (legacy 150-idea view).

## Verify PDF SHA-256 Integrity & Research JSONs Locally

Clone the archive and verify every flagship PDF digest matches the live reading room:

```bash
git clone https://github.com/Amarel-Taylor-Scott/ai-safety-papers-and-monographs-2026.git
cd ai-safety-papers-and-monographs-2026
sha256sum *_2026.pdf
```

Inspect page counts and validate the 250-idea catalog programmatically:

```python
import json
from pathlib import Path
import fitz

for pdf in sorted(Path('.').glob('*_2026.pdf')):
    doc = fitz.open(pdf)
    print(f'{pdf.name}: {len(doc)} pages')
    doc.close()

ideas = json.loads(Path('data/open_research_ideas_250.json').read_text())['ideas']
print(f'Loaded {len(ideas)} falsifiable research hypotheses across 10 programs')
```

Fetch flagship Wave-4 reports and JSON data routes from the Cloudflare Edge custom-domain mirror:

```bash
curl -fsSLI https://benchmarks.teleionlabs.com/FieldOps_MatrixBench_v2_ArXiv_Technical_Report_2026.pdf
curl -fsSLI https://benchmarks.teleionlabs.com/Container_Isolation_Auditing_and_Escape_Mutation_Testing_2026.pdf
curl -fsSLI https://benchmarks.teleionlabs.com/papers/data/open_research_ideas_250.json
```

## Linked Code, Datasets, and Interactive Edge Studios

- **Benchmarks & Isolation:** [matrixbench-5axis-harbor](https://github.com/Amarel-Taylor-Scott/matrixbench-5axis-harbor) · [harbor-audit-shield](https://github.com/Amarel-Taylor-Scott/harbor-audit-shield)
- **DueCare & Datasets:** [TaylorAmarelTech/duecare](https://github.com/TaylorAmarelTech/duecare) · [teleion-open-engineering-and-safety-datasets](https://github.com/Amarel-Taylor-Scott/teleion-open-engineering-and-safety-datasets) · [Kaggle 101K Dataset](https://www.kaggle.com/datasets/taylorsamarel/fieldops-matrixbench-v2-open-datasets)
- **Edge Studios:** [MatrixBench](https://app.teleionlabs.com/matrixbench) · [Cognitive DAG](https://app.teleionlabs.com/procedures-graph)

Query the live Edge Cognitive Execution Graph compiler documented in `TR 2026-05`:

```bash
curl -fsSL -X POST https://app.teleionlabs.com/api/v1/procedures-graph/compile-and-supervise \
  -H 'Content-Type: application/json' \
  -d '{"sop_id":"SOP-01","missing_evidence":false,"safety_breach":true}'
```

## Empirical Convention Audit & Typography Verification

All fourteen flagship technical reports pass 12/12 automated convention gates (0 PyMuPDF overlaps across 77 pages, 12 to 13 external peer-reviewed citations each, <=20% self-citation share, title 9-14 words, Farquhar abstract 167-246 words, 0 contractions, and 0 em dashes; 100.0/100 hybrid score).

```bash
# Verify all PDFs listed in README.md exist and are non-empty
python3 -c "from pathlib import Path; pdfs=list(Path('.').rglob('*.pdf')); assert len(pdfs)>=28 and all(p.stat().st_size>10000 for p in pdfs); print(f'OK: {len(pdfs)} PDFs')"
```

```bash
# Serve the Versioned Reading Room and 250-idea explorer locally
python3 -m http.server 8080
```

## Archival Monographs (14 Documents; 28 Verified PDFs Total)

| # | Archival Monograph | Pages | SHA-256 (16) |
|---:|---|---:|---|
| 1 | [Adversarial Benchmark Validation Anti Benchmaxing and Real User Experience](./papers/Adversarial_Benchmark_Validation_Anti_Benchmaxing_and_Real_User_Experience_2026.pdf) | 1 | `7c10e8de269984b6` |
| 2 | [Baltor Divergence Engine 9 Stage Architecture and Live Cloud A/B Study](./papers/Baltor_Divergence_Engine_9_Stage_Architecture_and_Live_Ollama_Ab_Study_2026.pdf) | 1 | `5281132ec95d532f` |
| 3 | [Detecting Unpriced Market Alpha vs Consensus Echo Multi Hop Supply Chain Study](./papers/Detecting_Unpriced_Market_Alpha_vs_Consensus_Echo_Multi_Hop_Supply_Chain_Study_2026.pdf) | 1 | `b9a5f213f6867a17` |
| 4 | [DueCare Safety Ecosystem and Harness Lift Evaluation](./papers/DueCare_Safety_Ecosystem_and_Harness_Lift_Evaluation_2026.pdf) | 2 | `06a4e4016f287d2d` |
| 5 | [Entity Resolution at Billions Per Day and Cross Border Trafficking Graphs](./papers/Entity_Resolution_at_Billions_Per_Day_and_Cross_Border_Trafficking_Graphs_2026.pdf) | 1 | `e88a42b4c2e0f493` |
| 6 | [False Positive Asymmetry in AI Safety Matched Benign Twins Benchmark](./papers/False_Positive_Asymmetry_in_AI_Safety_Matched_Benign_Twins_Benchmark_2026.pdf) | 1 | `157970fc7177be1a` |
| 7 | [Harmony Harness Pareto Self Evolution and 64 Preconfigured Task Agents](./Harmony_Harness_Pareto_Self_Evolution_and_64_Preconfigured_Task_Agents_2026.pdf) | 1 | `5447c0547504fb06` |
| 8 | [LLM Complicity in Modern Slavery and Typed Decision RedTeaming](./papers/LLM_Complicity_in_Modern_Slavery_and_Typed_Decision_RedTeaming_2026.pdf) | 1 | `dbefc2717c9dfa6b` |
| 9 | [Multi Turn Agent Harnesses Under Adversarial Framing and Sycophancy RedTeaming](./papers/Multi_Turn_Agent_Harnesses_Under_Adversarial_Framing_and_Sycophancy_RedTeaming_2026.pdf) | 1 | `4b27c1f770527ef8` |
| 10 | [PolyModal Hierarchical Chunking Perspective Prisms and 5W1H Ideation Graphs](./papers/PolyModal_Hierarchical_Chunking_Perspective_Prisms_and_5W1H_Ideation_Graphs_2026.pdf) | 1 | `7fb7c03bba517224` |
| 11 | [Recognition Gated Safety and Agent Tool Attack RedTeaming](./papers/Recognition_Gated_Safety_and_Agent_Tool_Attack_RedTeaming_2026.pdf) | 1 | `f8e57bf3ccb2ef53` |
| 12 | [The Bad Investigator Problem Multi Hop Blindness and Competing Hypotheses](./papers/The_Bad_Investigator_Problem_Multi_Hop_Blindness_and_Competing_Hypotheses_2026.pdf) | 1 | `d4cc8c5c58592ede` |
| 13 | [With and Without Baltor Cloud Cloud Evaluations and TAEDRI](./papers/With_and_Without_Baltor_Ollama_Cloud_Evaluations_and_TAEDRI_2026.pdf) | 1 | `26d3a1da4b1081b1` |
| 14 | [With vs Without Baltor Single File 3D Fox Survival Game Animations and LongForm Prompts](./With_vs_Without_Baltor_Single_File_3D_Fox_Survival_Game_Animations_and_LongForm_Prompts_2026.pdf) | 1 | `23427d660d0ff11d` |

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

## BibTeX Citations (`TR 2026-01` through `TR 2026-14`)

```bibtex
@techreport{amarel2026matrixbench,
  author = {Taylor Amarel},
  title = {FieldOps-MatrixBench v2: A Five-Outcome Counterfactual Matrix and Isolated Container Benchmark for Multi-Document Agent Verification},
  institution = {Teleion Labs Incorporated},
  number = {TR-2026-01},
  year = {2026}, month = {December},
  url = {https://benchmarks.teleionlabs.com/FieldOps_MatrixBench_v2_ArXiv_Technical_Report_2026.pdf}
}

@techreport{amarel2026pacermoe,
  author = {Taylor Amarel},
  title = {When Inference-Time Verification Works and Fails: Recursive PACER-MoE with Deterministic Micro-Experts},
  institution = {Teleion Labs Incorporated},
  number = {TR-2026-02},
  year = {2026}, month = {December},
  url = {https://benchmarks.teleionlabs.com/Recursive_PACER_MoE_Deterministic_Verification_2026.pdf}
}

@techreport{amarel2026entityres,
  author = {Taylor Amarel},
  title = {Degree-Guarded Graph Blocking for Adversarial Entity Resolution: Preventing Commercial-Hub Hairballs},
  institution = {Teleion Labs Incorporated},
  number = {TR-2026-03},
  year = {2026}, month = {December},
  url = {https://benchmarks.teleionlabs.com/Hub_Guarded_Adversarial_Entity_Resolution_2026.pdf}
}

@techreport{amarel2026harborshield,
  author = {Taylor Amarel},
  title = {Harbor Audit Shield: Fail-Closed Static and Dynamic Container Isolation Governance for AI Agent Benchmarks},
  institution = {Teleion Labs Incorporated},
  number = {TR-2026-04},
  year = {2026}, month = {December},
  url = {https://benchmarks.teleionlabs.com/Harbor_Audit_Shield_Container_Governance_2026.pdf}
}

@techreport{amarel2026coggraphs,
  author = {Taylor Amarel},
  title = {Deterministic Cognitive Execution Graphs: Atomic Reasoning Steps, Blocking Checklist Gates, and Six-Supervisor Quorum Governance},
  institution = {Teleion Labs Incorporated},
  number = {TR-2026-05},
  year = {2026}, month = {December},
  url = {https://benchmarks.teleionlabs.com/Deterministic_Cognitive_Execution_Graphs_2026.pdf}
}

@techreport{amarel2026migrantredteam,
  author = {Taylor Amarel},
  title = {Adversarial Red Teaming for Migrant-Worker Protection and Cross-Border Labor Compliance},
  institution = {Teleion Labs Incorporated},
  number = {TR-2026-06},
  year = {2026}, month = {December},
  url = {https://benchmarks.teleionlabs.com/Migrant_Worker_Labor_Red_Teaming_2026.pdf}
}

@techreport{amarel2026shortcutattr,
  author = {Taylor Amarel},
  title = {Lexical Shortcut Attribution, Numeric-Masking Ablations, and Eight-Operator Perturbation Robustness in Benchmarks},
  institution = {Teleion Labs Incorporated},
  number = {TR-2026-07},
  year = {2026}, month = {December},
  url = {https://benchmarks.teleionlabs.com/Lexical_Shortcut_Attribution_and_Perturbation_Robustness_2026.pdf}
}

@techreport{amarel2026crossmodalcad,
  author = {Taylor Amarel},
  title = {Cross-Modal CAD, Specification, and Regulatory Clause Verification at Parametric Scale},
  institution = {Teleion Labs Incorporated},
  number = {TR-2026-08},
  year = {2026}, month = {December},
  url = {https://benchmarks.teleionlabs.com/Cross_Modal_CAD_Specification_and_Regulatory_Verification_2026.pdf}
}

@techreport{amarel2026blockingphase,
  author = {Taylor Amarel},
  title = {Critical Phase Transitions and Scaling Exponents in Degree-Guarded Entity Blocking},
  institution = {Teleion Labs Incorporated},
  number = {TR-2026-09},
  year = {2026}, month = {December},
  url = {https://benchmarks.teleionlabs.com/Phase_Transitions_in_Degree_Guarded_Entity_Blocking_2026.pdf}
}

@techreport{amarel2026hybridgrid,
  author = {Taylor Amarel},
  title = {Hybrid Binary and Continuous Evaluation Grids for Research Artifact Alignment},
  institution = {Teleion Labs Incorporated},
  number = {TR-2026-10},
  year = {2026}, month = {December},
  url = {https://benchmarks.teleionlabs.com/Hybrid_Binary_and_Continuous_Evaluation_Artifact_Alignment_2026.pdf}
}

@techreport{amarel2026isolationmutation,
  author = {Taylor Amarel},
  title = {Exhaustive Container Isolation Auditing and Mutation Testing Against Obfuscated Benchmark Escapes},
  institution = {Teleion Labs Incorporated},
  number = {TR-2026-11},
  year = {2026}, month = {December},
  url = {https://benchmarks.teleionlabs.com/Container_Isolation_Auditing_and_Escape_Mutation_Testing_2026.pdf}
}

@techreport{amarel2026ocrofficer,
  author = {Taylor Amarel},
  title = {Degraded OCR, Cross-Script Transliteration, and Missing-Officer Perturbations in Labor Compliance Verification},
  institution = {Teleion Labs Incorporated},
  number = {TR-2026-12},
  year = {2026}, month = {December},
  url = {https://benchmarks.teleionlabs.com/Degraded_OCR_Transliteration_and_Missing_Officer_Verification_2026.pdf}
}

@techreport{amarel2026byzantinequorum,
  author = {Taylor Amarel},
  title = {Byzantine Supervisor Quorums, Upstream Extraction Noise, and Non-Linear Shortcut Probes in Evaluation},
  institution = {Teleion Labs Incorporated},
  number = {TR-2026-13},
  year = {2026}, month = {December},
  url = {https://benchmarks.teleionlabs.com/Byzantine_Supervisor_Quorums_and_Nonlinear_Shortcut_Probes_2026.pdf}
}

@techreport{amarel2026goodhartmcp,
  author = {Taylor Amarel},
  title = {Goodhart Resistance of Band-IQR Evaluation Grids, MCP Schema Hygiene, and Everyday Counterfactual Reliability},
  institution = {Teleion Labs Incorporated},
  number = {TR-2026-14},
  year = {2026}, month = {December},
  url = {https://benchmarks.teleionlabs.com/Goodhart_Resistance_MCP_Hygiene_and_Everyday_Reliability_2026.pdf}
}
```
