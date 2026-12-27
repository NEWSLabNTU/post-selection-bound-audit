"""CL1149 section 3: the receipt of the 32-window single-action check of seed 08 (CERT32_RESULT.json of cert_check.py) written out by the two parts of the main certificate.
Reads stored files only, computes no forward, no labels.
usage: python3 -I -B split_cert32.py CERT32_RESULT.json CERT_WINDOWS_32.json MERGED_RUN_IDENTITY.json OUT.json
MERGED_RUN_IDENTITY.json = certificate/RUN_IDENTITY.json of the merged certificate (its "merged_parts" names the windows of part A and part B, part_A / part_B their hosts).
For each part: how many of the 32 windows lie in it, whether every one is bitwise equal, where the part was computed, which host did the check, and whether that is another host.
Exit 0 all 32 equal; 4 a window differs (the twin of seed 08 is not computed: stop and report); 3 refused (the files do not belong together)."""
import hashlib
import json
import sys
from pathlib import Path

RULE = [k * 5858 // 32 for k in range(32)]


class Refused(SystemExit):
    def __init__(self, why):
        print("SPLIT_REFUSED", why)
        super().__init__(3)


def need(ok, why):
    if not ok:
        raise Refused(why)


def split(receipt, picks_raw, merged):
    r, picks, m = receipt, json.loads(picks_raw)["windows"], merged["merged_parts"]
    need(r.get("packing") == "certificate" and r["summary"]["mode"] == "real", "the receipt is not a real single-action check")
    need(r["identity"]["seed"] == 20261008, "the receipt is of seed %s" % r["identity"]["seed"])
    need(r["picks_sha256"] == hashlib.sha256(picks_raw).hexdigest(), "the receipt was made with another window list")
    need([w["ordinal"] for w in r["windows"]] == RULE == [p["ordinal"] for p in picks], "the windows are not the 32 of the rule")
    a, b = m["a_range"], m["b_range"]
    need(a[0] == 0 and a[1] + 1 == b[0] and b[1] == 5857 and m["a_windows"] == a[1] + 1 and m["b_windows"] == b[1] - b[0] + 1, "the two parts are not two unbroken pieces of 5858 windows")
    out, checked_on = {}, r["host"]
    for name, (lo, hi) in (("A", a), ("B", b)):
        made_on = merged["part_" + name]["host"]
        rows = [w for w in r["windows"] if lo <= w["ordinal"] <= hi]
        need(rows and all(made_on.endswith(w["computed_on"]) for w in rows), "part %s: the window list names another host than the merged certificate (%s)" % (name, made_on))
        equal = [w for w in rows if w["pass"] is True and w["one_action_per_call"] is True and w["fed_inputs_equal"] is True and w["kept_traj_bitwise"] is True and not any(w["rows_differing"].values())]
        out[name] = {"windows_of_the_part": [lo, hi], "made_on": made_on, "checked_on": checked_on, "other_host": made_on != checked_on, "windows_checked": len(rows), "windows_bitwise_equal": len(equal),
                     "actions_checked": sum(w["n_actions"] for w in rows), "all_bitwise_equal": len(equal) == len(rows), "ordinals": [w["ordinal"] for w in rows],
                     "ordinals_differing": [w["ordinal"] for w in rows if w not in equal], "rows_differing": {k: sum(w["rows_differing"][k] for w in rows) for k in rows[0]["rows_differing"]},
                     "max_abs_diff": {k: max(w["max_abs_diff"].get(k, 0.0) for w in rows) for k in ("traj", "probs")}, "top1_flips": sum(w.get("argmax_probs_flips", 0) for w in rows)}
    need(sum(p["windows_checked"] for p in out.values()) == 32, "the parts do not hold 32 windows")
    need(sum(p["other_host"] for p in out.values()) == 1, "the checking host %s made neither or both of the parts" % checked_on)
    return out


def main():
    rec, picks, merged, dst = (Path(x) for x in sys.argv[1:5])
    raw, praw, mraw = rec.read_bytes(), picks.read_bytes(), merged.read_bytes()
    r = json.loads(raw)
    parts = split(r, praw, json.loads(mraw))
    ok = all(p["all_bitwise_equal"] for p in parts.values()) and r["summary"]["controls_failed_as_required"] is True
    need(ok == (r["summary"]["all_windows_bitwise_equal"] is True and r["summary"]["controls_failed_as_required"] is True), "the windows and the summary of the receipt disagree")
    doc = {"seed": 20261008, "all_32_bitwise_equal": ok, "controls_found": r["summary"]["controls_failed_as_required"], "gpu_uuid": r.get("gpu_uuid"), "parts": parts,
           "cross_host_evidence_from_part": next(n for n, p in parts.items() if p["other_host"]),
           "sha256": {"CERT32_RESULT.json": hashlib.sha256(raw).hexdigest(), "CERT_WINDOWS_32.json": hashlib.sha256(praw).hexdigest(), "RUN_IDENTITY.json": hashlib.sha256(mraw).hexdigest()}}
    with open(dst, "x", encoding="utf-8") as f:
        json.dump(doc, f, indent=1)
    for n, p in sorted(parts.items()):
        print("SPLIT part %s windows %d equal %d actions %d made_on %s checked_on %s other_host %s" % (n, p["windows_checked"], p["windows_bitwise_equal"], p["actions_checked"], p["made_on"], p["checked_on"], p["other_host"]))
    print("SPLIT_%s" % ("PASS" if ok else "DIFFERS stop and report"))
    return 0 if ok else 4


if __name__ == "__main__":
    sys.exit(main())
