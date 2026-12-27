nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv,noheader
# read only: are the 08/07 chains, the b1 waiter, the release files, the resume watchers and the lab drive ready; writes nothing
R=/tmp3/thsxw_mtr_formal
N=/home/thsxw/labdrive_home
date -Is
echo "== processes"
for p in 2406576 2406577 2162124 4053039 4053042; do
  if [ -d /proc/$p ]; then echo "ALIVE $p $(tr '\0' ' ' < /proc/$p/cmdline | cut -c1-170)"; else echo "GONE $p"; fi
done
echo "== release files, configs, launchers"
for s in 08 07; do I=$R/control/cl829-mtr-nuplan-s202610$s; sha256sum $I/RELEASE_S$s.json $I/RELEASE_RESUME_S$s.json $I/MTR_NUPLAN_S202610${s}_CANDIDATE.json $I/launch_${s}_a0001.py; done
echo "== stop files"
ls $R/mtr0708_chain/state_08/STOP $R/mtr0708_chain/state_07/STOP 2>&1
echo "== lab drive (the chain's own test: test -w)"
grep " $N " /proc/self/mountinfo
df -BG --output=avail,target $N | tail -n 1
for s in 08 07; do timeout -k 5s 20s test -w $N/mtr_formal/nuplan/202610$s; echo "WRITABLE_RC $s $?"; done
date -Is
echo READ_READY_DONE
