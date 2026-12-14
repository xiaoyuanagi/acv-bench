#!/usr/bin/env python3
"""Score predictions against ACV-Bench gold answers."""
import argparse, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))


def norm(s: str) -> str:
    s = (s or "").strip().lower()
    s = s.replace("，", ",").replace("、", ",")
    s = re.sub(r"\s+", " ", s)
    s = re.sub(r"\s*,\s*", ",", s)
    s = s.rstrip(".")
    return s


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--predictions", required=True)
    ap.add_argument("--items", default=os.path.join(HERE, "data", "items.jsonl"))
    args = ap.parse_args()

    items = [json.loads(l) for l in open(args.items, encoding="utf-8") if l.strip()]
    preds = {}
    for line in open(args.predictions, encoding="utf-8"):
        if line.strip():
            row = json.loads(line)
            preds[row["id"]] = row.get("answer", "")

    subset_stats, rows = {}, []
    for it in items:
        gold = {norm(g) for g in it["gold"]}
        ans = norm(preds.get(it["id"], ""))
        ok = ans in gold
        st = subset_stats.setdefault(it["subset"], [0, 0])
        st[1] += 1
        st[0] += int(ok)
        rows.append((it["id"], it["subset"], ok, ans, sorted(gold)))

    total_ok = sum(r[2] for r in rows)
    print(f"overall accuracy: {total_ok}/{len(rows)} = {total_ok / len(rows):.3f}")
    for name, (ok, n) in sorted(subset_stats.items()):
        print(f"  {name:14s} {ok}/{n}")
    print("\nfailures:")
    for rid, subset, ok, ans, gold in rows:
        if not ok:
            print(f"  {rid} [{subset}] predicted={ans!r} accepted={gold}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
