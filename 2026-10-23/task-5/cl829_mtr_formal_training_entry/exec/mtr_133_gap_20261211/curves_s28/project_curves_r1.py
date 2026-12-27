"""Projection of the curve runs from the seed-07 0.1 m segments (all three kinds), by rows. usage: REC139 REC133"""
import json, sys
H = {}
for h, p in (("139", sys.argv[1]), ("133", sys.argv[2])):
    R = {tuple(j["range"]): j for j in (json.loads(l[10:]) for l in open(p, encoding="utf-8") if l.startswith("NOISE_END "))}; H[h] = R; assert len(R) == 4
for h, R in H.items():
    T = B = t1 = b1 = tz = 0
    for r, j in sorted(R.items()):
        n = j["rows"]; s = sum(n.values()); c = (n["n1"] + n["n1b"]) / s; sec = j["loop_seconds"]; T += sec; B += j["bytes"]; t1 += sec * c; b1 += j["bytes"] * c; tz += sec * n["n2"] / s
        print("PROJECT", h, "segment %d-%d" % r, "0.1m_min %.1f" % (sec / 60), "one_curve_amplitude_min %.1f" % (sec * c / 60), "GB %.1f" % (j["bytes"] * c / 1e9))
    print("PROJECT", h, "0.1m_h %.2f GB %.1f | one amplitude h %.2f GB %.1f | three amplitudes h %.2f GB %.1f | three seeds h %.1f GB %.0f | N2 0.01 m per seed h %.2f" % (T / 3600, B / 1e9, t1 / 3600, b1 / 1e9, 3 * t1 / 3600, 3 * b1 / 1e9, 9 * t1 / 3600, 9 * b1 / 1e9, tz / 3600))
