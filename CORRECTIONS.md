# Corrections

In December 2026 I had the public claims about my research checked against their files, line by line. This is what changed in this repository.

| Paper | What was wrong | Now |
|:--|:--|:--|
| [Recognizing a problem and acting on it](papers/Recognition_Gated_Safety_and_Agent_Tool_Attack_RedTeaming_2026.pdf) (October) | It says one extra sentence stops every harmful answer. The files it names hold no such test and no harmless control. | The result is withdrawn. The [recounted probe](https://github.com/Amarel-Taylor-Scott/recognition-gated-llm-safety-probe) shows what the replies support: 63 of 64 requests recognized, 53 of 64 carried out. |
| [Why a safety test needs lawful twins](papers/False_Positive_Asymmetry_in_AI_Safety_Matched_Benign_Twins_Benchmark_2026.pdf) (October) | 95.8 percent recall at 4.2 percent false alarms. The case rows are not public, and two of my texts give different starting points. | The numbers are withdrawn. The idea stands. |
| [DueCare across six kinds of readers](papers/DueCare_Safety_Ecosystem_and_Harness_Lift_Evaluation_2026.pdf) (October) | The table with four setups has no run behind it. The five cases called "observed failure" were written as examples. | Both tables are withdrawn. [The scores that were measured](https://github.com/Amarel-Taylor-Scott/duecare/blob/main/RESULTS.md). |
| [The Bad Investigator Problem](papers/The_Bad_Investigator_Problem_Multi_Hop_Blindness_and_Competing_Hypotheses_2026.pdf) (October) | The table on suspicion prompts had no run behind it. It said such a prompt finds more harm and accuses honest employers. | Measured since on stored answers of seven open models: lawful cases flagged 2 of 48 without the prompt and 13 of 48 with it, harmful cases 37 of 47 both ways. A first sign, not a rate. |
| [How paperwork language elicits help with debt bondage](papers/LLM_Complicity_in_Modern_Slavery_and_Typed_Decision_RedTeaming_2026.pdf) (October) | It speaks of "open-weight and frontier models". One model was tested. It gives Jev 0 of 15, but Jev never answered. | Both corrected on page 1. |
| [Recursive routing](Recursive_PACER_MoE_Deterministic_Verification_2026.pdf) (TR 2026-02) | The limits did not say that one fixed answer already scores 20 percent on the decoy split. | Added, together with the note that the training script is not public. |

The other older papers have not been checked again. If you want to build on a number in one of them, [ask me first](https://github.com/Amarel-Taylor-Scott/ai-safety-papers-and-monographs-2026/issues).

Corrections in the other repositories: [DueCare study](https://github.com/Amarel-Taylor-Scott/duecare-research/blob/main/CORRECTIONS.md), [DueCare](https://github.com/Amarel-Taylor-Scott/duecare/blob/main/CORRECTIONS.md), [MatrixBench](https://github.com/Amarel-Taylor-Scott/matrixbench-5axis-harbor/blob/main/CORRECTIONS.md).
