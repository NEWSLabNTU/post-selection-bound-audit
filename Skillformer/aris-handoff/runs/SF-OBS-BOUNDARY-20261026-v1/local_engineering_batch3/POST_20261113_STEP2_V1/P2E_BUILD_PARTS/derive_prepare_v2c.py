# -*- coding: utf-8 -*-
"""Derive P2E/prepare_step2_v2c.py from the frozen P2B/prepare_step2_v2.py (P2B_FROZEN_SHAS_20261115.txt) with exact
asserted replacements (package 2e; PACKAGE2E_RUNCAP_DESIGN_V2.md section 3.1, design PASS CODEX_REVIEW_ATTEMPT40;
amendment v6.3 V2, confirmed 2026-11-16). Changes:
- config key `v63` (null or the pin of the confirmed amendment v6.3 V2 text);
- the cap rule (both directions) in build, right after the batch rows are fixed, so live generation and the frozen
  regeneration both run it: an E-det segment needs every row at EDET_UPDATES, seconds <= 21,600 and no v63 pin; a
  non-E-det segment whose rows all train U_LENGTH = 38,400 needs seconds exactly 36,000 and the v63 pin of the
  confirmed text; a non-E-det segment at another registered U keeps seconds <= 21,600 and no pin; mixed updates refuse;
- the command line sets up the verified closure path (as prepare_step2_v1t).
usage: python -I -B derive_prepare_v2c.py <P2B folder> <out P2E folder>
"""
import hashlib
import sys
from pathlib import Path

P2B, OUT = Path(sys.argv[1]), Path(sys.argv[2])
SRC = P2B / "prepare_step2_v2.py"
SRC_SHA = "d3e5403068d0ba22b44383c92884d0bc61f403ccbe57286265834de19c3fe0eb"
raw = SRC.read_bytes()
assert hashlib.sha256(raw).hexdigest() == SRC_SHA, "prepare_step2_v2 differs from its frozen SHA"
src = raw.decode("utf-8")


def rep(old, new):
    global src
    assert src.count(old) == 1, (old[:70], src.count(old))
    src = src.replace(old, new)


rep('''"""Deterministic generator of a batch-E batch (package 2b;''',
    '''"""prepare_step2_v2c (package 2e, 2026-11-16; PACKAGE2E_RUNCAP_DESIGN_V2.md section 3.1, design PASS CODEX_REVIEW_ATTEMPT40).
Derived from the frozen prepare_step2_v2 (d3e54030...) by P2E_BUILD_PARTS/derive_prepare_v2c.py. Changes (amendment
v6.3 V2, 092461d7..., confirmed by the user 2026-11-16):
- config key `v63`: null or the pin {path, sha256} of the confirmed amendment v6.3 V2 text;
- the cap rule (both directions), run in build for live generation and frozen regeneration alike:
  - E-det segment: every row at EDET_UPDATES (960), limits.seconds <= 21,600, v63 null;
  - non-E-det segment, every row at U_LENGTH = 38,400: limits.seconds exactly 36,000, v63 pinned to the confirmed text;
  - non-E-det segment at another registered U: limits.seconds <= 21,600, v63 null;
  - mixed update counts in one batch: refused;
- the command line sets up the verified closure path.
Nothing else changes.

Predecessor text follows.

Deterministic generator of a batch-E batch (package 2b;''')
rep('''                         "rulings", "joint_decision", "edet_inputs", "q1c_proceed"})''',
    '''                         "rulings", "joint_decision", "edet_inputs", "q1c_proceed", "v63"})  # v2c''')
rep('''PLAN_DIR = "a4_s2e_plan"''',
    '''PLAN_DIR = "a4_s2e_plan"
V63_EXCERPT_SHA256 = "092461d79bdca9bed85d44cc26a9422186fd16365e3191d1d9ffab27abf2099f"  # v2c: amendment v6.3 V2
V63_SECONDS = 36000  # v2c: T_E (amendment v6.3 section 2 item 2)
U_LENGTH = 38400  # v2c: the confirmed U (2026-11-16); v6.3 applies to rows that train exactly this many updates
GENERAL_SECONDS_MAX = 6 * 3600  # v2c: the user's general per-run cap (common v26 RUN_SECONDS_MAX), unchanged''')
rep('''    require(isinstance(config["q1c_proceed"], list), "q1c_proceed is a list of pins")''',
    '''    require(isinstance(config["q1c_proceed"], list), "q1c_proceed is a list of pins")
    require(config["v63"] is None or (isinstance(config["v63"], dict) and set(config["v63"]) == {"path", "sha256"}),
            "v63 pin differs")  # v2c


def cap_rule(config, segment, batch_rows, roster):
    """v2c (amendment v6.3, both directions; design V2 section 3.1). Returns the rule branch applied."""
    seconds = config["limits"]["seconds"]
    updates = {row["updates"] for row in batch_rows}
    require(len(updates) == 1, "a batch mixes update counts")
    (count,) = updates
    if segment in roster.EDET_SEGMENTS:
        require(count == roster.EDET_UPDATES and seconds <= GENERAL_SECONDS_MAX and config["v63"] is None,
                "an E-det batch keeps at most 21,600 s and carries no v63 pin")
        return "EDET"
    if count == U_LENGTH:
        require(seconds == V63_SECONDS and config["v63"] is not None,
                "a 38,400-update batch-E batch runs at exactly 36,000 s with the confirmed v6.3 text pinned")
        require(sha(_read_pinned(config["v63"], "amendment v6.3")) == V63_EXCERPT_SHA256,
                "the v63 pin is not the confirmed amendment v6.3 V2 text")
        return "V63"
    require(seconds <= GENERAL_SECONDS_MAX and config["v63"] is None,
            "a batch outside amendment v6.3 keeps at most 21,600 s and carries no v63 pin")
    return "GENERAL"''')
rep('''    batch_rows = [seg_rows[rid] for rid in config["rows"]]
    roster.check_d6_order(batch_rows)''',
    '''    batch_rows = [seg_rows[rid] for rid in config["rows"]]
    roster.check_d6_order(batch_rows)
    cap_rule(config, segment, batch_rows, roster)  # v2c''')
rep('''if __name__ == "__main__":
    sys.path[:0] = [str(HERE), str(HERE.parent.parent / "POST_20261110_FORMAL_CHAIN_V1"),
                    str(HERE.parent)]
    raise SystemExit(main(sys.argv[1:]))''',
    '''if __name__ == "__main__":
    sys.path[:0] = [str(HERE), str(HERE.parent / "P2B"), str(HERE.parent.parent / "POST_20261110_FORMAL_CHAIN_V1"),
                    str(HERE.parent)]
    import s2_paths_v1  # v2c: the verified closure path
    s2_paths_v1.setup()
    raise SystemExit(main(sys.argv[1:]))''')
OUT.mkdir(exist_ok=True)
out = OUT / "prepare_step2_v2c.py"
assert not out.exists(), "prepare_step2_v2c.py exists already"
out.write_bytes(src.encode("utf-8"))
print(out, hashlib.sha256(out.read_bytes()).hexdigest())
