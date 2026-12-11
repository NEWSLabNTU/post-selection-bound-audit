# CL181 step 1b on 243: READ-ONLY (ls / stat / tail / sha256sum / cat) inside WD/runs/<run_id>/ and the epoch-100 ckpt only.
WD=/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL107_formal_v3/formal-s20261006-v3
R=$WD/runs/067089d59cd14d7d871774d6019af63a
N="ionice -c2 -n7 nice -n 19"
date -Iseconds
echo "== ls R"; $N ls -la $R < /dev/null
echo "@@BEGIN run_end_record"; $N sha256sum $R/run_end_record.json; $N cat $R/run_end_record.json < /dev/null; echo; echo "@@END run_end_record"
echo "@@BEGIN run_events"; $N stat -c '%s' $R/run_events.jsonl; $N cat $R/run_events.jsonl < /dev/null; echo "@@END run_events"
echo "@@BEGIN step_log_tail"; $N stat -c '%s' $R/step_log_rank0.jsonl; $N tail -n 5516 $R/step_log_rank0.jsonl < /dev/null; echo "@@END step_log_tail"
echo "@@BEGIN ckpt_sha"; $N stat -c '%s %Y' "$WD/checkpoints/epoch=100-b067089d59cd14d7d.ckpt"; $N sha256sum "$WD/checkpoints/epoch=100-b067089d59cd14d7d.ckpt"; echo "@@END ckpt_sha"
echo === end
