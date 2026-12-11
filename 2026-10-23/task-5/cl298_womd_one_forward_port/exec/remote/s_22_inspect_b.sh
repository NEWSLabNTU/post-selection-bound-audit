N=/home/thsxw/cl131/cl298_womd_port
date -Ins
ls -la $N/real_b; cat $N/real_b.started $N/real_b.done $N/real_b.rc
cat $N/real_b/DEV_TRUTH_AUDIT_s20261006.json $N/real_b/B_REF_IDENTITY_s20261006.json
ls $N/real_b | grep -c STARTED; pgrep -u thsxw -f cl298 || echo "no cl298 process"; ls $N | grep c_run || echo "c_run absent"
python3 -c "import json;d=json.load(open('$N/real_b/RUN_B_META.json'));print(json.dumps(d['counts']), d['keep_equals_fold_mask'], d['started'])"
