"""Summary of LOOK.txt (from the stored answer of 241). usage: python -I -B sum_look.py ANSWER.txt"""
import json, sys
t = [json.loads(x.strip().split(" ", 1)[1]) for x in open(sys.argv[1], encoding="utf-8") if x.startswith("TAIL ")]
n = len(t); six = sorted(x["six_m"] for x in t); al = sorted(x["all64_m"] for x in t)
print("SAMPLE windows with N1 rows %d, every 29th of the manifest" % n)
print("SAMPLE last batch equal to S0 in every trajectory value: %d of %d windows" % (sum(x == 0 for x in al), n))
print("SAMPLE six returned modes above 1e-3 m (registered limit): %d of %d windows, largest %.5f m ; above 1e-4 m: %d" % (sum(x > 1e-3 for x in six), n, six[-1], sum(x > 1e-4 for x in six)))
print("SAMPLE all 64 queries above 1e-3 m: %d of %d windows, largest %.5f m" % (sum(x > 1e-3 for x in al), n, al[-1]))
print("SAMPLE Top-1 differs in %d windows, kept set or order differs in %d, largest probability difference %.2e" % (sum(x["top1_differs"] > 0 for x in t), sum(x["kept_differ"] > 0 for x in t), max(x["prob"] for x in t)))
bins = ((1, 31), (32, 63), (64, 95), (96, 111), (112, 128))
for lo, hi in bins:
    s = [x for x in t if lo <= x["last_batch"] <= hi]
    print("SAMPLE last batch of %d to %d rows: %d windows, six modes above 1e-3 m in %d, any trajectory difference in %d" % (lo, hi, len(s), sum(x["six_m"] > 1e-3 for x in s), sum(x["all64_m"] > 0 for x in s)))
rows, tail = sum(x["n1_rows"] for x in t), sum(x["last_batch"] for x in t if x["six_m"] > 1e-3)
print("SAMPLE rows in the batches above the registered limit: %d of %d N1 rows (%.2f %%)" % (tail, rows, 100 * tail / rows))
print("SAMPLE rows in last batches with any trajectory difference: %d of %d (%.2f %%)" % (sum(x["last_batch"] for x in t if x["all64_m"] > 0), rows, 100 * sum(x["last_batch"] for x in t if x["all64_m"] > 0) / rows))
