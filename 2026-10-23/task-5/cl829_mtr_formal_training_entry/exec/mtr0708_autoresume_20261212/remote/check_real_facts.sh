nvidia-smi --query-gpu=index,uuid,memory.used --format=csv,noheader
# read only: every binding of the two production facts on 142, trial rendering of the launchers; starts nothing
P=/tmp3/thsxw_mtr_formal/mtr0708_resume/package_r1
date -Is
/usr/bin/python3 -I -S -B $P/tools/auto_resume_142.py --facts $P/facts/FACTS_S07.json --facts-sha256 0f29a4490c9153d7fb439c91b89d22799bf4e31f4a012b461d8a7c9a441c53e4 --check
/usr/bin/python3 -I -S -B $P/tools/auto_resume_142.py --facts $P/facts/FACTS_S08.json --facts-sha256 7c10a5988e520804ddfa3c153b6ceec8ed47107395b6ecf1cb0c7040da645bc6 --check
# the refusal without a release file
/usr/bin/python3 -I -S -B $P/tools/auto_resume_142.py --facts $P/facts/FACTS_S08.json --facts-sha256 7c10a5988e520804ddfa3c153b6ceec8ed47107395b6ecf1cb0c7040da645bc6; echo "rc $?"
ls -la /tmp3/thsxw_mtr_formal/mtr0708_resume
tail -n 1 /tmp3/thsxw_mtr_formal/mtr0708_chain/state_0*/chain.log | cut -c1-260
python3 - <<'PY'
import json
print('FORMAL_UNCHANGED', json.load(open('/tmp3/thsxw_mtr_formal/mtr0708_resume/rehearsal_01/RESULTS.json'))['formal_files_unchanged'])
PY
cat /tmp3/thsxw_mtr_formal/mtr0708_resume/rehearsal_01/timeout_advance_oom/control/cl829-mtr-nuplan-s20261006/RESUME_RECORD.jsonl | cut -c1-420
