nvidia-smi
date -Is
df -B1 --output=avail,target /tmp3 /home/thsxw/labdrive_home 2>&1
findmnt -rn --mountpoint /home/thsxw/labdrive_home -o SOURCE,FSTYPE
R=/tmp3/thsxw_mtr_formal
ls -la $R $R/control $R/frozen/nuplan $R/nuplan_short_20261202_a $R/nuplan_short_20261202_a/bindings 2>&1
ls -la $R/control/cl829-mtr-nuplan-s20261007 $R/control/cl829-mtr-nuplan-s20261008 $R/runs $R/mig08_acceptance_20261206 2>&1
ls -ld /home/thsxw/labdrive_home/mtr_formal/nuplan/* 2>&1
sha256sum $R/nuplan_short_20261202_a/entry/*.py
for a in s1 s2 ref_a ref_b ref_c native_a native_b timing_non_strict; do echo "== $a"; sha256sum $R/nuplan_short_20261202_a/$a/entry/train_entry.py $R/nuplan_short_20261202_a/$a/*.py $R/nuplan_short_20261202_a/$a/*.json 2>/dev/null; done
sha256sum $R/frozen/nuplan/* $R/nuplan_short_20261202_a/bindings/membership_*.jsonl
which tmux setsid flock; free -b | head -2; nproc
ls -la /tmp3/thsxw_wf/womd_v1/train 2>&1; ls -la /tmp3/thsxw_wf/womd_v1/train/*/runs/*/run_end_record.json 2>&1
sha256sum $R/runs/cl829-mtr-nuplan-s20261006-a0002/RUN_LINEAGE.jsonl
echo PROBE_01_DONE
