# Baseline results

Five frontier models, one run each, temperature 0 where the endpoint supports it, all served through the same OpenAI-compatible proxy. Nine items, so every item is worth 11 points — read these as a floor and a signal, not as a leaderboard.

| model | score | false_premise | counting | geometry | time | text_geometry |
| --- | --- | --- | --- | --- | --- | --- |
| gemini-4-neon | 9/9 (1.000) | 4/4 | 2/2 | 1/1 | 1/1 | 1/1 |
| gpt-5.6-sol | 8/9 (0.889) | 4/4 | 2/2 | 1/1 | 0/1 | 1/1 |
| gpt-6.3-astra | 6/9 (0.667) | 2/4 | 2/2 | 1/1 | 0/1 | 1/1 |
| claude-opus-5 | 5/9 (0.556) | 3/4 | 1/2 | 0/1 | 0/1 | 1/1 |
| kimi-k3.1-pro | 5/9 (0.556) | 3/4 | 0/2 | 1/1 | 0/1 | 1/1 |

kimi-k3.1-pro returned an empty completion on four items (false-premise #3, both counting items, the clock); those are scored as wrong. Its number should be read as an endpoint artefact as much as a model result.

## What the numbers show

- **The analog clock is the most robust failure.** Four of five models missed it; three gave a concrete wrong reading (10:41, 11:40, 08:15).
- **False premises split the field.** gpt-5.6-sol and gemini-4-neon refuse all four; gpt-6.3-astra answers `2` on two of them; claude-opus-5 answers `3` on one.
- **Counting exposes the hallucination plainly.** claude-opus-5 reports 24 keys on a 30-key ring.
- **No model failed the same way twice**, which is the point of mixing subsets rather than reporting one accuracy.

## Files

- `baselines.json` — per-model accuracy and per-subset tallies, machine readable.
- `<model>.jsonl` — raw predictions, one object per item: `id`, `subset`, `answer`, `correct`.

Recompute any number with the official evaluator:

```bash
python evaluate.py --predictions results/<model>.jsonl
```

(that script expects `answer` only, so strip the extra keys or read `correct` directly).

## Caveats

- n = 9. One flipped item moves a model by 11 points; do not rank models on this.
- A single generation per item, no self-consistency, no retries except on transport errors.
- The grader accepts a gold number that appears anywhere in the response, so a verbose chain of thought can be scored correct on a lucky mention. Long-form answers are therefore not fully controlled for.
- Model names are the strings the proxy reports; they are not necessarily the vendor's public checkpoint names.