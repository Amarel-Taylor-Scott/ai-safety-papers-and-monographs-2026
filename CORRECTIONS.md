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

On 24 December 2026 I had the nine October papers that were left checked against their files as well. Each has a notice on its first page.

| Paper | What was wrong | Now |
|:--|:--|:--|
| [64 task agents](Harmony_Harness_Pareto_Self_Evolution_and_64_Preconfigured_Task_Agents_2026.pdf) | The pass rates come from a rule in the code, no model was asked. The 64 checking programs accept any input. | Results withdrawn. The templates are still there. |
| [A 3D fox game, with and without Baltor](With_vs_Without_Baltor_Single_File_3D_Fox_Survival_Game_Animations_and_LongForm_Prompts_2026.pdf) | Typed numbers and numbers without a source. | Both tables withdrawn. |
| [Signal or echo in market text](papers/Detecting_Unpriced_Market_Alpha_vs_Consensus_Echo_Multi_Hop_Supply_Chain_Study_2026.pdf) | The cases, answers and scores cannot be found. | Table withdrawn. |
| [Pressure over five turns](papers/Multi_Turn_Agent_Harnesses_Under_Adversarial_Framing_and_Sycophancy_RedTeaming_2026.pdf) | The 30 talks cannot be found. | Table withdrawn. The design is usable. |
| [With and without Baltor](papers/With_and_Without_Baltor_Ollama_Cloud_Evaluations_and_TAEDRI_2026.pdf) | One row and five task names do not match the files. | Corrected on page 1, with what holds. |
| [Baltor Divergence Engine](papers/Baltor_Divergence_Engine_9_Stage_Architecture_and_Live_Ollama_Ab_Study_2026.pdf) | It says that runs prove the design. It shows none. | Marked as a design. |
| Three more: [benchmarks](papers/Adversarial_Benchmark_Validation_Anti_Benchmaxing_and_Real_User_Experience_2026.pdf), [matching records](papers/Entity_Resolution_at_Billions_Per_Day_and_Cross_Border_Trafficking_Graphs_2026.pdf), [ideas](papers/PolyModal_Hierarchical_Chunking_Perspective_Prisms_and_5W1H_Ideation_Graphs_2026.pdf) | Goals and guesses that read like measurements. | Marked as designs. |

How this happened: agents wrote these papers, and nobody tied each number to a run. Now a number needs a file with one row for each answer before it goes into a paper.

Corrections in the other repositories: [DueCare study](https://github.com/Amarel-Taylor-Scott/duecare-research/blob/main/CORRECTIONS.md), [DueCare](https://github.com/Amarel-Taylor-Scott/duecare/blob/main/CORRECTIONS.md), [MatrixBench](https://github.com/Amarel-Taylor-Scott/matrixbench-5axis-harbor/blob/main/CORRECTIONS.md).
