# -*- coding: utf-8 -*-
"""Freeze stage v17's six new closure pins to the SHAs of the current files (re-runnable).

The six keys are native v4, trainer v6, recorder v1 (from POST_20261108_RAW_STAB_DIAG_V1) and boundary v15, run v15,
diagnostic gate v1 (from this folder). Each run rewrites exactly those six values, whether they hold a placeholder
(`@...`) or an earlier frozen SHA, so a fix after review is followed by a fresh freeze. Every other REVIEWED pin
is left as it is; the bundle builder checks those against the prior bundle.
Each run writes FREEZE_RECORDS/FREEZE_<UTC>.json: old and new values, file SHAs, and the stage SHA before and after.
usage: python -I -B freeze_stage17_closure_v1.py
"""
from __future__ import annotations

import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
STAB = HERE.parent / "POST_20261108_RAW_STAB_DIAG_V1"
STAGE = HERE / "a4_remote_stage_v17.py"
TARGETS = {"formal_native_model_v4.py": STAB, "formal_s6_train_v6.py": STAB, "formal_s6_diag_record_v1.py": STAB,
           "formal_training_boundary_v15.py": HERE, "formal_training_run_v15.py": HERE,
           "formal_diag_calibration_run_v1.py": HERE}
OLD_COMMENT = "    # filled by the bundle builder from the reviewed files (see DIAG_BATCH_CHAIN_DESIGN_V1.md)"
NEW_COMMENT = "    # frozen by freeze_stage17_closure_v1.py from the current files (FREEZE_RECORDS/)"


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def main():
    before = STAGE.read_bytes()
    text = before.decode("utf-8")
    record = {"schema": "skillformer_stage17_closure_freeze_v1", "stage_sha256_before": sha(before), "pins": {}}
    for name, folder in TARGETS.items():
        actual = sha((folder / name).read_bytes())
        pattern = re.compile(r'(?m)^(    "%s": ")([^"]*)(",\r?)$' % re.escape(name))
        found = pattern.findall(text)
        if len(found) != 1 or not (found[0][1].startswith("@") or re.fullmatch(r"[0-9a-f]{64}", found[0][1])):
            raise SystemExit("stage pin line for %s not found exactly once" % name)
        record["pins"][name] = {"old": found[0][1], "new": actual, "source": str(folder / name)}
        text = pattern.sub(lambda m: m.group(1) + actual + m.group(3), text)
    if OLD_COMMENT in text:
        text = text.replace(OLD_COMMENT, NEW_COMMENT)
    if NEW_COMMENT not in text:
        raise SystemExit("freeze comment line differs")
    if re.search(r'": "@', text):
        raise SystemExit("a placeholder remains")
    after = text.encode("utf-8")
    STAGE.write_bytes(after)
    record.update(stage_sha256_after=sha(after), at_utc=datetime.now(timezone.utc).isoformat(),
                  changed=before != after)
    folder = HERE / "FREEZE_RECORDS"
    folder.mkdir(exist_ok=True)
    out = folder / ("FREEZE_%s.json" % datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ"))
    with open(out, "x", encoding="utf-8") as handle:
        handle.write(json.dumps(record, indent=1, sort_keys=True) + "\n")
    print(json.dumps(record, indent=1, sort_keys=True))


if __name__ == "__main__":
    main()
