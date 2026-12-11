# CL548 section 5 (the package), note 02 A.1: the facts on 142 that the package and the first training step depend on and that no rehearsal saw.
# Read-only: prints only; writes nothing, signals nothing, starts nothing that stays.  Named paths of this task and named system tools only.
# Of the daemon's environment only whether five named variables are set is printed, never a value.
nvidia-smi --query-gpu=index,uuid,pci.bus_id,memory.used,mig.mode.current --format=csv,noheader | sed 's/^/GPU /'
echo "NOW $(date -Iseconds)"
nvidia-smi -L | sed 's/^/DEVICE /'
echo "COMPUTE [$(nvidia-smi --query-compute-apps=gpu_uuid,pid --format=csv,noheader | tr '\n' ';')]"
W=/home/thsxw/wf_train
T=/tmp3/thsxw_wf
L=$T/repack/lzf
MK=$T/repack/markers
XM=$T/xfer/markers
OLDLOG=$T/formal_logs/formal_daemon_v3_1.log
P=$(pgrep -u thsxw -f '[t]ools/formal_daemon_v3_1[.]py')
echo "DAEMON [$P]"
if [ -r "/proc/$P/environ" ]; then
  for k in CUBLAS_WORKSPACE_CONFIG CUDA_DEVICE_ORDER CUDA_VISIBLE_DEVICES PYTHONHASHSEED PYTHONPATH TMPDIR TEMP TMP; do
    if tr '\0' '\n' < "/proc/$P/environ" | cut -d= -f1 | grep -qx "$k"; then echo "ENV $k set"; else echo "ENV $k unset"; fi
  done
  grep -E '^Max (open files|processes|file size|core file size)' "/proc/$P/limits" | tr -s ' ' | sed 's/^/LIMIT /'
fi
grep -E '^(MemTotal|MemAvailable):' /proc/meminfo | tr -s ' ' | sed 's/^/MEM /'
for d in $W/frozen $W/configs $W/control $W/logs $T/formal_logs; do
  LC_ALL=C ls -A "$d" | sed "s#^#NAME $d #"
  echo "LISTED $d"
done
echo "TASKDIR $(stat -c '%U %a %d %F' $T) tmp3_dev=$(stat -c %d /tmp3)"
for p in $T/formal_v3_2 $T/formal_logs/formal_daemon_v3_2.log $T/train $MK/HOLD_CL522.released $L/SHA256SUMS_LZF.txt $L/SHA256SUMS_LZF.txt.part; do
  if [ -e "$p" ] || [ -L "$p" ]; then echo "EXISTS $p"; else echo "ABSENT $p"; fi
done
echo "STAGING_COUNT $(LC_ALL=C ls -A $T | grep -c '^formal_v3_2[.]staging[.]')"
echo "OLDLOG_START $(grep -cF 'daemon start; state' $OLDLOG)"
echo "OLDLOG_FORBIDDEN $(grep -cE 'A\(lzf sums\)=True|make_frozen|ALERT|launched|preconditions ok' $OLDLOG)"
echo "OLDLOG_LAST $(tail -n 1 $OLDLOG)"
LC_ALL=C ls -A $MK | sed 's/^/MARKER /'
LC_ALL=C ls -A $XM | sed 's/^/XFER /'
(cd $L && LC_ALL=C ls -d train-s02-batch-*/ | sed 's#/$##; s/^/LZFDIR /')
for p in $L/*/file_list.pkl; do echo "PKL $(stat -c %s "$p") $p"; done
for f in GATES_PASSED.json daemon_state.json configs/approved_env_exceptions_142.json configs/gate2b_s1_pin.json refs/autobot_formal-s20261007-v1.json \
  entry/entry_budget.py entry/entry_checkpoint.py entry/entry_config.py entry/entry_determinism.py entry/entry_env.py entry/entry_launcher.py \
  entry/entry_ledger.py entry/entry_lr_adapter.py entry/entry_samples.py entry/entry_stop.py entry/entry_verification.py entry/lineage_check.py \
  entry/train_entry.py tools/formal_daemon_v3_1.py tools/launch_preconditions_v1.py tools/make_config.py tools/make_frozen.py \
  frozen/acceptance_train-s02-batch-0001-wayformer-full-a2.json; do
  echo "FILE $(sha256sum "$W/$f")"
done
echo "REPACK $(sha256sum $T/cl471/code/repack_daemon.sh)"
echo "BEFORE_0001 $(head -n 1 $T/formal_logs/acceptance_0001.before.sha256)"
for m in / /home /tmp3 /dev/shm; do echo "AVAIL $m $(df -B1 --output=avail $m | tail -n 1 | tr -d ' ')"; done
for d in /tmp /var/tmp /usr/tmp; do if [ -d "$d" ]; then echo "TEMPDIR present $d"; else echo "TEMPDIR absent $d"; fi; done
# the standard library's choice of a temporary directory, as installed here (source lines only, nothing is called)
/usr/bin/python3 -I -S -B - <<'SOURCE'
import inspect
import tempfile
import multiprocessing.util as u
for name, fn in (('candidates', tempfile._candidate_tempdir_list), ('default', tempfile._get_default_tempdir), ('mp', u.get_temp_dir)):
    lines, first = inspect.getsourcelines(fn)
    for n, line in enumerate(lines, first):
        print('SOURCE %s %s:%d %s' % (name, inspect.getsourcefile(fn), n, line.rstrip()))
SOURCE
echo END_PACKAGE_FACTS
