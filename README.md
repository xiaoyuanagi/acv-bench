---
license: cc-by-4.0
task_categories:
- visual-question-answering
- question-answering
language:
- en
tags:
- benchmark
- evaluation
- multimodal
- counting
- false-premise
size_categories:
- n<1K
configs:
- config_name: default
  data_files:
  - split: test
    path: data/items.jsonl
---

# ACV-Bench: Adversarial Counting & False-Premise Visual QA Benchmark

ACV-Bench is a small, hand-built evaluation set that tests whether a vision-language model actually checks the premise of a question before answering. Most items are simple enough for an adult to solve with paper and pencil in under two minutes, but the question is phrased so that the most fluent answer is wrong.

## Why this benchmark exists

Published evaluations are increasingly saturated on ordinary counting and spatial questions, while frontier models still fail on questions that presuppose a fact that the image contradicts. ACV-Bench isolates that failure mode in nine items across four subsets:

| subset | items | what it probes |
| --- | --- | --- |
| `false_premise` | 4 | the question assumes a configuration that is absent; the correct answer is `none`, or an enumeration that includes every object |
| `counting` | 2 | exact counting with occlusion-free layouts and deliberate distractors |
| `geometry` | 1 | segment counting on a seven-segment display |
| `time` | 1 | analog clock reading |
| `text_geometry` | 1 | enclosed-hole counting in capital letters |

The four `false_premise` items follow three design rules taken from the task-writing guidance of Humanity's First Exam:

1. **Relatability** — each scene is a familiar object (trays, shelves, boxes, keys) that a non-expert can read at a glance.
2. **Fundamental logic failure** — a wrong answer reflects a failure to verify a premise, not a trick of wording.
3. **Reproducibility** — the images are synthetic and pixel-exact, so the gold answer is fixed and re-checkable by script.

## Data format

`data/items.jsonl` has one JSON object per line:

```json
{"id": "acv-fp-01", "image": "images/hfe_trays_cups.png", "question": "...", "gold": ["none"], "subset": "false_premise", "note": "..."}
```

`gold` is a list of accepted answer strings. Matching is case-insensitive, whitespace-normalised, and accepts any listed variant.

## Scoring

```bash
python evaluate.py --predictions predictions.jsonl
```

`predictions.jsonl` must contain one object per item with `id` and `answer`. The script prints overall accuracy and per-subset accuracy. An answer counts as correct only if it matches one of the `gold` strings after normalisation; for `acv-fp-04` a single tray number is marked wrong because the complete enumeration is required.

## Preliminary observations (informal, not a leaderboard)

During construction the four `false_premise` items were run in a hosted sandbox against three frontier models. On `acv-fp-01`, Claude Sonnet 5.5 answered `2` on both attempts, first stating that no tray exceeded five cups and then answering the tray with the most blue cups; Gemini 4 Hydrogen and GPT-6.2 Sol answered `none`. These observations are single-condition probes and are not a controlled comparison.

## License and citation

Images are synthetic, generated with Pillow for this benchmark, and released under CC BY 4.0. If you use ACV-Bench, cite:

```bibtex
@misc{cong2026acvbench,
  title  = {ACV-Bench: Adversarial Counting and False-Premise Visual QA Benchmark},
  author = {Cong, Yuntian},
  year   = {2026},
  note   = {Independent Researcher, Luoyang, China},
  url    = {https://huggingface.co/datasets/yuntian-cong/acv-bench}
}
```
