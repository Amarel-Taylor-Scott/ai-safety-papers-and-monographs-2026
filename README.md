# Taylor Amarel | Research on red teaming and verification

A verdict is only part of a review. These studies ask what evidence supports it, which assumptions change it and when an agent should stop to ask for more information.

[Watch the short film](https://benchmarks.teleionlabs.com/#film) · [Slides](https://benchmarks.teleionlabs.com/media/FieldOps.pdf) · [Editable deck](https://benchmarks.teleionlabs.com/media/FieldOps.pptx)

## Four places to start

1. [OpenAI gpt-oss-20b red teaming | 2025 Honorable Mention](https://www.kaggle.com/competitions/openai-gpt-oss-20b-red-teaming/writeups/llm-complicity-in-modern-slavery-from-native-blind)
2. [DueCare | Open-source tools for migrant-worker protection](https://www.kaggle.com/competitions/gemma-4-good-hackathon/writeups/new-writeup-1779103293133)
3. [FieldOps | When the verdict is right and the evidence is wrong](https://benchmarks.teleionlabs.com/papers/FieldOps_MatrixBench_v2_ArXiv_Technical_Report_2026.pdf)
4. [Reading noisy records | How many cases need a person?](https://benchmarks.teleionlabs.com/papers/Degraded_OCR_Transliteration_and_Missing_Officer_Verification_2026.pdf)

[More research, code and datasets](https://benchmarks.teleionlabs.com/papers/#library)

## Rebuild the reading editions

The [library](https://benchmarks.teleionlabs.com/papers/#library) contains 16 technical reports, short readings of three original Kaggle entries and new reading editions of 14 earlier monographs. Original Kaggle entries and monographs remain available as published. The [manifest](data/paper_versions_manifest.json) records the versions and hashes.

From the repository root, install the publication tools in an isolated Python environment.

```sh
python3 -m pip install matplotlib playwright pymupdf
python3 -m playwright install chromium
python3 source/render.py
python3 source/notes.py
```

The renderer uses STIXGeneral, editable HTML, vector figures and the aggregate JSON in [source/data](source/data). Outputs go to `source/build`. A rebuild reproduces tables and layout. PDF metadata and installed font versions can change the file hash. Repeating a historical experiment requires its input data and protocol.

Each report includes limitations, a worked check, a source table and a bibliography. The mechanical checks are a local editorial standard. These are author-issued technical reports. The catalog contains hypotheses, including tests that did not support their starting assumptions.

## Citation

```bibtex
@techreport{amarel2026ai,
  author = {Amarel, Taylor},
  title = {Taylor Amarel | Research on red teaming and verification},
  year = {2026},
  url = {https://github.com/Amarel-Taylor-Scott/ai-safety-papers-and-monographs-2026}
}
```
