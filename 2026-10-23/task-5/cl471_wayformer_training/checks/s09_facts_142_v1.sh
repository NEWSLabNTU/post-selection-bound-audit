# CL522 section 3 and 4: read-only facts on 142 about our own account only.  Writes nothing.  The .ssh directory is not read or listed.
nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
echo "compute processes: [$(nvidia-smi --query-compute-apps=pid --format=csv,noheader)]"
echo "NOW $(date -Iseconds)"
echo "AVAIL /home $(df -B1 --output=avail /home | tail -1 | tr -d ' ')"
W=/home/thsxw/wf_train; T=/tmp3/thsxw_wf
echo "### live SHA of every script in the chain"
sha256sum $W/tools/formal_daemon_v3_1.py $W/tools/make_frozen.py $W/tools/make_config.py $W/tools/launch_preconditions_v1.py $W/entry/*.py $T/cl471/code/repack_daemon.sh $T/tools/repack_h5.py $T/tools/verify_repack.py $T/tools/manifest142.py
echo "END_LIVE_SHA"
echo "### nothing of the freeze exists yet"
for p in $W/frozen/frozen_h_manifest_f20.jsonl $W/frozen/frozen_roots_f20.json $W/frozen/train_roots_f20.json $W/frozen/FREEZE_RECORD_f20.json $T/repack/lzf/SHA256SUMS_LZF.txt $T/train; do
  if [ -e "$p" ]; then echo "present $p"; else echo "absent $p"; fi
done
echo "formal configs: $(ls $W/configs | grep -c 'formal-s')"
echo "control entries: $(ls -A $W/control | wc -l)"
echo "state $(sha256sum $W/daemon_state.json | cut -d' ' -f1)"
echo "### our processes"
ps -u thsxw -o pid,ppid,stat,etime,args | cut -c1-190
echo "### the daemon's environment: path variables only"
d=$(pgrep -u thsxw -f '[t]ools/formal_daemon_v3_1[.]py')
tr '\0' '\n' < /proc/$d/environ | grep -E '^(HOME|TMPDIR|TMP|TEMP|XDG_[A-Z_]*|MPLCONFIGDIR|TORCH_HOME|HF_HOME|NUMBA_CACHE_DIR|PYTHONDONTWRITEBYTECODE)='
echo "END_ENV"
echo "### our files in /home changed since 2026-11-21 19:00, by directory"
find /home/thsxw -xdev -path /home/thsxw/.ssh -prune -o -newermt '2026-11-21 19:00:00' -printf '%y %h\n' 2>/dev/null | sort | uniq -c | sort -k3
echo "END_CHANGED"
echo "### cache and config directories of our account, directories only"
for p in /home/thsxw/.cache /home/thsxw/.config /home/thsxw/.nv /home/thsxw/.matplotlib /home/thsxw/.local/state; do
  if [ -e "$p" ]; then find "$p" -maxdepth 3 -type d -printf '%TY-%Tm-%Td %TH:%TM %p\n' 2>/dev/null; else echo "absent $p"; fi
done
echo "END_CACHE"
echo "### writable where it would move"
stat -c '%a %U %n' /tmp3 $T $T/formal_logs $T/repack $T/repack/lzf
echo "### markers"
echo "ok $(ls $T/repack/markers/*.ok | wc -l) verified $(ls $T/xfer/markers/*.verified | wc -l) running $(ls $T/repack/markers/*.running 2>/dev/null | wc -l) failed $(ls $T/repack/markers/*.FAILED 2>/dev/null | wc -l)"
stat -c 'MARK %Y %n' $T/repack/markers/*.ok $T/xfer/markers/*.verified
echo "batch numbers $(ls $T/xfer/markers | sed -n 's/^train-s02-batch-\([0-9]*\)-.*[.]verified$/\1/p' | tr '\n' ' ')"
echo "g0001 manifest bytes $(stat -c %s $W/frozen/frozen_h_manifest_g0001.jsonl) rows $(wc -l < $W/frozen/frozen_h_manifest_g0001.jsonl)"
echo "END_FACTS"
