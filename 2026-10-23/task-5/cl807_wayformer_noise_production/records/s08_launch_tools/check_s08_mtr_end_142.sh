#!/usr/bin/env bash
# check_s08_mtr_end_142.sh: read-only, on 142, once, after MTR run bb2dada5 has written run_end_record.json
# (owner's choice 2026-12-07 21:42, records/OWNER_CHOICE_S08_START_SCRIPT_20261207_2142.txt).
# Runs the end-aware start script's preflight MTR line (line 51 of start_s08_production_r1_endaware_142.sh, copied
# byte for byte, with that script's lines 44-45 to load the approved release and the staged 08 MTR module) under the
# same interpreter flags as the preflight (/usr/bin/python3 -I -S -B: no bytecode, no site). Expected: the end
# record is returned and identity_checked is false. Writes nothing: the s08 folder listing is compared before and
# after, in shell variables; the 07 production folders are not read.
set -eu
root='/tmp3/thsxw_wf/cl807/s08_production_prep_r1'
release="$root/PRODUCTION_RELEASE_APPROVED_CL807_S08_r1.json"
echo "=== remote start $(date '+%F %T')"
before=$(ls -la --time-style=full-iso "$root")
printf '%s  %s\n' \
 '80f5407c5e240a9a023a9094f94c89a9da854fbbd203d2bee684f228bef7d6d4' "$root/cl807_mtr_record_r4.py" \
 '9f2892e59f8a17b930d5cb3c9459fa0b604ad6f2e97581657da33e2eb5510788' "$root/MTR_WATCH_BINDING_S08_RECORD_r1.json" \
 'adcfc9940f15f18a561f1e531750459dd0abc7fd1f797fcbd3ee3a1c835ffbc2' "$release" | sha256sum -c
rc=0
/usr/bin/python3 -I -S -B - "$root" "$release" <<'CHECK' || rc=$?
from pathlib import Path
import json,sys
root=Path(sys.argv[1]);doc=json.loads(Path(sys.argv[2]).read_bytes())
sys.path.insert(0,str(root));import cl807_mtr_record_r4 as control
protected=control.load_control(doc['training_control']);_,mtr_end=control.unless_ended(protected,lambda:control.identity(protected));print('CL807_S08_PREFLIGHT_MTR',json.dumps(dict(identity_checked=mtr_end is None,mtr_end=mtr_end),sort_keys=True),flush=True)
ok=mtr_end is not None and mtr_end['terminal_state'] in control.END_STATES and mtr_end['path']==str(control.end_record_path(protected))
print('CL807_S08_MTR_END_CHECK',json.dumps(dict(identity_checked=mtr_end is None,end_record_returned=mtr_end is not None,
    end_states=list(control.END_STATES),bound_run_id=protected['run_id'],protected_pid=protected['pid'],result='PASS' if ok else 'FAIL'),sort_keys=True),flush=True)
sys.exit(0 if ok else 1)
CHECK
after=$(ls -la --time-style=full-iso "$root")
if [ "$before" = "$after" ]; then echo "S08_FOLDER_LISTING_UNCHANGED"; else echo "S08_FOLDER_LISTING_CHANGED"; printf '%s\n' "$after"; fi
if test -e /tmp3/thsxw_wf/cl807/production_s20261008_r1; then echo "S08_PRODUCTION_DESTINATION present"; else echo "S08_PRODUCTION_DESTINATION absent"; fi
echo "check rc=$rc"
echo "=== remote end $(date '+%F %T')"
exit "$rc"
