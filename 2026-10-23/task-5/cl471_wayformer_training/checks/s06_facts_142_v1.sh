# CL471 supplement 06: read-only facts before building v3.1 and its start step.
nvidia-smi -L
echo "CLOCK142 $(date -Iseconds)"
W=/home/thsxw/wf_train; T=/tmp3/thsxw_wf
echo "### processes"
echo "formal_daemons $(pgrep -u thsxw -fc '[t]ools/formal_daemon')"
echo "train_entry $(pgrep -u thsxw -fc '[t]rain_entry[.]py')"
echo "repack $(pgrep -u thsxw -f '[r]epack_daemon.sh' | tr '\n' ' ')"
echo "### candidates and targets that must be absent"
for p in $T/train $T/formal_logs $W/refs $W/tools/formal_daemon_v3.py $W/tools/formal_daemon_v3_1.py $W/tools/launch_preconditions_v1.py $W/frozen/FREEZE_RECORD_f20.json; do
  if [ -e "$p" ] || [ -L "$p" ]; then echo "present $p"; else echo "absent $p"; fi
done
echo "### top of the work area"; ls -la $T
echo "### shas"
cd $W && sha256sum daemon_state.json GATES_PASSED.json configs/gate2b_s1_pin.json configs/approved_env_exceptions_142.json tools/make_frozen.py tools/make_config.py entry/*.py frozen/acceptance_train-s02-batch-0001-wayformer-full-a2.json
echo "### state"; cat $W/daemon_state.json; echo
echo "### mounts used by the daemon and by training"
for p in $W $T /tmp /dev/shm; do echo "$p -> $(findmnt -n -o TARGET,SOURCE,FSTYPE -T $p)"; done
df -B1 --output=target,avail /home /tmp3 /tmp /dev/shm
echo "TMPDIR=[${TMPDIR:-unset}] HOME=$HOME"
echo "### fstab lines for the two disks"; grep -nE "[[:space:]]/(home|tmp3)[[:space:]]" /etc/fstab
echo "### age-based cleaners that name /tmp3"
grep -rIl "tmp3" /etc/tmpfiles.d /usr/lib/tmpfiles.d /etc/cron.d /etc/cron.daily /etc/crontab 2>/dev/null
echo "(end of matches; unreadable files are not searched)"
echo "### tools on 142 that name the old log path or the daemon file"
grep -nE "wf_train/logs|/logs/%s\.out|formal_daemon" $W/tools/* $W/entry/*.py $T/cl471/code/* 2>/dev/null | cut -c1-200
