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

## Baseline results



Five frontier models, one run each, temperature 0 where the endpoint supports it, all served through the same OpenAI-compatible proxy. Nine items, so every item is worth 11 points — read these as a floor and a signal, not as a leaderboard.



| model | score | false_premise | counting | geometry | time | text_geometry |



| --- | --- | --- | --- | --- | --- | --- |



| gemini-4-neon | 9/9 (1.000) | 4/4 | 2/2 | 1/1 | 1/1 | 1/1 |



| gpt-5.6-sol | 8/9 (0.889) | 4/4 | 2/2 | 1/1 | 0/1 | 1/1 |



| gpt-6.3-astra | 6/9 (0.667) | 2/4 | 2/2 | 1/1 | 0/1 | 1/1 |



| claude-opus-5 | 5/9 (0.556) | 3/4 | 1/2 | 0/1 | 0/1 | 1/1 |



| kimi-k3.1-pro | 5/9 (0.556) | 3/4 | 0/2 | 1/1 | 0/1 | 1/1 |



The analog clock is the most robust failure: four of five models missed it, three with a concrete wrong reading. False premises split the field — gpt-5.6-sol and gemini-4-neon refuse all four, gpt-6.3-astra answers `2` on two of them, claude-opus-5 answers `3` on one. Counting exposes the hallucination plainly: claude-opus-5 reports 24 keys on a 30-key ring.



Raw predictions and per-subset tallies are in [`results/`](results/). A single generation per item, no self-consistency, and a grader that accepts a gold number anywhere in the response — so do not rank models on nine items.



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
