# CL181 step 1 on 243: READ-ONLY. Only ls / stat / tail / sha256sum / cat inside the two allowed dirs (CL181 v4 §0).
# No ps, no python, nothing outside DD / WD. Parsing happens locally.
DD=/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3
WD=/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL107_formal_v3/formal-s20261006-v3
N="ionice -c2 -n7 nice -n 19"
date -Iseconds
echo "== ls DD"; $N ls -la $DD < /dev/null
echo "== ls DD/job"; $N ls -la $DD/job < /dev/null
echo "== ls DD/logs"; $N ls -la $DD/logs < /dev/null
echo "== ls WD"; $N ls -la $WD < /dev/null
echo "== ls WD/runs"; $N ls -la $WD/runs < /dev/null
echo "== ls WD/checkpoints"; $N ls -la $WD/checkpoints < /dev/null
echo "@@BEGIN terminal.json"; $N cat $DD/job/terminal.json < /dev/null; echo; echo "@@END terminal.json"
echo "@@BEGIN config"; $N sha256sum $DD/configs/formal-s20261006-v3.json; $N cat $DD/configs/formal-s20261006-v3.json < /dev/null; echo; echo "@@END config"
echo "@@BEGIN job_payload"; $N sha256sum $DD/job_payload.json; $N cat $DD/job_payload.json < /dev/null; echo; echo "@@END job_payload"
echo "@@BEGIN lineage"; $N stat -c '%s %Y' $WD/RUN_LINEAGE.jsonl; $N sha256sum $WD/RUN_LINEAGE.jsonl; $N cat $WD/RUN_LINEAGE.jsonl < /dev/null; echo "@@END lineage"
echo "@@BEGIN job_stderr"; $N stat -c '%s' $DD/job/stderr.txt; $N tail -n 40 $DD/job/stderr.txt < /dev/null; echo "@@END job_stderr"
echo "@@BEGIN train_stderr"; $N stat -c '%s' $DD/logs/formal-s20261006-v3.stderr; $N tail -n 40 $DD/logs/formal-s20261006-v3.stderr < /dev/null; echo "@@END train_stderr"
echo === end
