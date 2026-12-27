import json, sys
n = 0
for x in open(sys.argv[1]):
    k, d = x.split(" ", 1); d = json.loads(d)
    if k in ("POS", "LIST") and not (d["a_equals_b"] == d["a_equals_c"] == d["rows"] and d["stored_equals_a"] == 0 and 1e-5 < d["stored_against_a"]["six_m"] < 4e-5):
        n += 1
        if n < 8: print(k, d)
print(n)
