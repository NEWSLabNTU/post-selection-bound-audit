"""Lines of the SIZE part of LOOK.txt and of the stopped segment without quotation marks, for the report. usage: python -I -B sum_sizes.py ANSWER_7718.txt ANSWER_7715.txt ANSWER_7714.txt"""
import json, re, sys
read = lambda p: [x.strip() for x in open(p, encoding="utf-8", errors="replace")]
s = [json.loads(x.split(" ", 1)[1]) for x in read(sys.argv[1]) if x.startswith("SIZE ")]
for lo, hi in ((1, 100), (112, 128)):
    p = [x for x in s if lo <= x["n"] <= hi]
    print("SIZES window 760, S0 in batches of %d to %d rows, %d forwards: six modes differ from S0 by %.6f to %.6f m, all 64 by %.6f to %.6f m" % (lo, hi, len(p), min(x["six_m"] for x in p), max(x["six_m"] for x in p), min(x["all64_m"] for x in p), max(x["all64_m"] for x in p)))
t = [x for x in s if x["n"] == 30]
print("SIZES window 760, 30 rows forwarded twice: the same numbers %s, six modes %.6f m, all 64 %.6f m ; all rows of one batch equal each other in every forward: %s" % (t[0] == t[1], t[0]["six_m"], t[0]["all64_m"], all(x["rows_equal_each_other"] for x in s)))
w = [x for x in read(sys.argv[2]) if x.startswith("WIN ")]
for x in w:
    b = [y.split(":") for y in x.split("max_six/max_64 ")[1].split(" ")]
    print("STOPPED window %s: %d batches, equal to S0 bit for bit in x and y: %d, others: %s" % (x.split(" ")[1], len(b), sum(v == "0.00e+00/0.00e+00" for _, v in b), [n + " rows " + v for n, v in b if v != "0.00e+00/0.00e+00"]))
f = json.loads(next(x for x in read(sys.argv[3]) if x.startswith("ZERO_CHECK_FAILED ")).split(" ", 1)[1])
e = json.loads(next(x for x in read(sys.argv[3]) if x.startswith("NOISE_END ")).split(" ", 1)[1])
print("STOPPED segment: ordinal %d, rows %d, rows above 1e-4 m %d, six modes %.6f m, all 64 %.6f m, Top-1 differs %d ; V %s ; windows forwarded %d, %s rows/s beside another program" % (f["ordinal"], f["R"]["rows"], f["R"]["rows_six_above_1e-4"], f["R"]["max_six_m"], f["R"]["max_64_m"], f["R"]["top1_differs"], "PASS" if f["V"]["pass"] else "FAIL", e["windows_this_process"], round(e["rows_per_s"], 1)))
