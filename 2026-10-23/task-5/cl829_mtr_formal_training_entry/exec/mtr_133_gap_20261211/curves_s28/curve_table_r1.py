"""Per-segment projection table and the space projection on 133. Projection only: seed-07 0.1 m loop seconds and bytes x share of N1 and N1b rows.
usage: REC139 REC133 FREE133 B_REST_BYTES"""
import json, sys
free, b_rest = float(sys.argv[3]), float(sys.argv[4]); gb = {}
order = {"139": [(0, 750), (750, 1500), (1500, 2250), (2250, 3000)], "133": [(5250, 5858), (4500, 5250), (3750, 4500), (3000, 3750)]}
for h, p in (("139", sys.argv[1]), ("133", sys.argv[2])):
    R = {tuple(j["range"]): j for j in (json.loads(l[10:]) for l in open(p, encoding="utf-8") if l.startswith("NOISE_END "))}; tot = tb = n1 = 0
    for k, r in enumerate(order[h], 1):
        j = R[r]; n = j["rows"]; c = (n["n1"] + n["n1b"]) / sum(n.values()); m = j["loop_seconds"] * c / 60; g = j["bytes"] * c / 1e9; tot += m; tb += g; n1 += n["n1"] + n["n1b"]
        print("TABLE %s order %d windows %d-%d minutes %.0f GB %.1f" % (h, k, r[0], r[1] - 1, m, g))
    gb[h] = tb; noise = sum(j["bytes"] for j in R.values()) / 1e9
    print("TOTAL %s one curve %.2f h %.1f GB; one seed %.1f h %.0f GB; three seeds %.1f h %.0f GB; 0.1 m per seed %.2f h %.1f GB; rows per curve %d, at 624 rows/s %.2f h" % (h, tot / 60, tb, tot / 20, 3 * tb, tot * 9 / 60, 9 * tb, sum(j["loop_seconds"] for j in R.values()) / 3600, noise, n1, n1 / 624 / 3600))
    if h == "133":
        left = free / 1e9 - b_rest / 1e9 - 2 * noise - 29.0
        print("SPACE 133 free %.1f - rest of part B %.1f - seeds 06 and 08 at 0.1 m %.1f - reserve 29.0 = %.1f GB for curves; needed %.1f GB; short %.1f GB; segments that fit about %d of 36" % (free / 1e9, b_rest / 1e9, 2 * noise, left, 9 * tb, 9 * tb - left, int(left / (tb / 4))))
