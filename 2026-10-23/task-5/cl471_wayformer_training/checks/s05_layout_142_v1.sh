# CL471 supplement 05: read-only facts the rehearsal must mirror (live layout, formats, sizes).
nvidia-smi
date -Iseconds
W=/home/thsxw/wf_train; T=/tmp3/thsxw_wf
echo "### W"; find $W -maxdepth 1 -printf '%y %s %p\n' | sort
for d in configs control logs tools frozen; do echo "### $d"; ls -la $W/$d 2>&1 | head -60; done
echo "### write domain"; ls -ld $T/train 2>&1
echo "### state"; cat $W/daemon_state.json
echo; echo "### daemons"; pgrep -u thsxw -fa 'formal_daemon|repack_daemon|train_entry' | cut -c1-200
echo "### lzf"; du -sh --apparent-size $T/repack/lzf/*
echo "### one marker"; cat $T/repack/markers/train-s02-batch-0001-wayformer-full-a2.ok; cat $T/xfer/markers/train-s02-batch-0001-wayformer-full-a2.verified; echo
echo "### file_list format, first item only (training input index)"
nice -n 19 /home/thsxw/cl464/venv310/bin/python -B - <<'PY'
import pickle
d = pickle.load(open('/tmp3/thsxw_wf/repack/lzf/train-s02-batch-0001-wayformer-full-a2/file_list.pkl', 'rb'))
print(type(d), len(d))
k = next(iter(d))
print(repr(k), repr(d[k]))
PY
echo "### space"; df -B1 --output=target,size,avail /home /tmp3
