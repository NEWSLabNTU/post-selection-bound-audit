"""CL1056 coordinator check: how much gain the best real replacement reaches under the
CL1053 round-1 planted direction signal, from the generator's constants alone.

Usage: python -B -X utf8 check_menu_reach.py GENERATE_PY RECORDS_DIR
Reads constants from the executor's generate.py (no data), and the three arm means
printed on the 'A3 mean arm gains' line of P1a/P1b stdout. Noise (0.005 m) is ignored.
The truth offset from S0 is along x: bias(speed) + sign * amplitude. A replacement with
Top-1 shift s leaves error |offset - s|; S0 leaves |offset|.
"""
import importlib.util
import re
import sys
from pathlib import Path


def load(path):
    spec = importlib.util.spec_from_file_location("cl1053_generate", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def main(gen_path, records):
    g = load(gen_path)
    shifts = sorted(set(g.SHIFTS))
    print("SHIFTS_M", shifts)
    print("BIAS_M", dict(g.BIAS), "AMPLITUDES_M", dict(g.AMPLITUDES))
    for case, amp in g.AMPLITUDES.items():
        rows = []
        for speed in g.SPEEDS:
            for sign in (1, -1):
                off = g.BIAS[speed] + sign * amp
                best = min(shifts, key=lambda s: abs(off - s))
                gain = abs(off) - abs(off - best)
                rows.append((speed, sign, off, best, gain))
                print("%s GROUP speed %.0f sign %+d offset_m %+.3f best_shift_m %+.2f menu_gain_mm %.1f ideal_gain_mm %.1f"
                      % (case, speed, sign, off, best, 1000 * gain, 1000 * abs(off)))
        exp_s = 1000 * sum(r[4] for r in rows) / len(rows)
        ideal = 1000 * sum(abs(r[2]) for r in rows) / len(rows)
        text = (Path(records) / (case + ".stdout.txt")).read_text(encoding="utf-8")
        m = re.search(r"A3 mean arm gains \[([-0-9.e]+), ([-0-9.e]+), ([-0-9.e]+)\]", text)
        ce, n6, s = (float(x) for x in m.groups())
        print("%s EXPECTED_S_MM %.1f OBSERVED_S_MM %.1f DIFFERENCE_MM %.1f" % (case, exp_s, s, s - exp_s))
        print("%s IDEAL_MM %.1f OBSERVED_N6_MM %.1f OBSERVED_CE_MM %.3f" % (case, ideal, n6, ce))
        print("%s OBSERVED_S_MINUS_N6_MM %.3f EXPECTED_S_MINUS_OBSERVED_N6_MM %.1f" % (case, s - n6, exp_s - n6))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
