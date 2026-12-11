#!/bin/bash
# CL968 supplement 07, round 18 on 241 (read-only). Before writing anything (supplement 07 item 3 and section 3):
# CPU load, memory, /home free space, GPU state; the target dir must not exist yet; the CL133 code / E package / inputs /
# plan digests under /home/thsxw/cl133 (read in place); the CL133 interpreter and UniTraj source digests the CL133 plan
# binds; the E writer's native_write signature and its batch_id use; the current dev H5 directory (stat only, no open);
# whether 241 still reaches 243 with the CL133 pull key: rsync --list-only of supplement 06's out_h0_a (read-only on 243,
# 243 side nice -n 19 ionice -c2 -n7, as REPORT_CL133 line 199). No writes on either host.
# Every output line passes fm after an on-server self-test.
set -u
export LC_ALL=C
B=/home/thsxw/cl133
T=/home/thsxw/cl968_h5rehearsal
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
UR=/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch
DH=/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl133/h5_b1
R243=/mnt/disk1/thsxw/unitraj_av2_v1/cl968_rehearsal
fm() { awk '{ l=tolower($0); if (l ~ /split|confirm|heldout|sealed|truth|judgement/ || $0 ~ /留出|封存|真值/) { d++; next }
  if (gsub(/[0-9][0-9][0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]_veh-[0-9]+/, "<REC>")) m++; print }
  END { print "   [filter: dropped " d+0 " protected-word lines; masked recording ids on " m+0 " lines]" }'; }
echo "== filter self-test on this server's awk (synthetic token, not a real recording); abort unless masked"
ST=$(printf 'x/2000.01.01.00.00.00_veh-0_00001_00002.db\nsecret_split_name\nplain line\n' | fm)
printf '%s\n' "$ST"
case "$ST" in *'x/<REC>_00001_00002.db'*'dropped 1 protected-word lines; masked recording ids on 1 lines'*) echo "SELFTEST PASS";; *) echo "SELFTEST FAIL: stop"; exit 3;; esac
case "$ST" in *secret_split_name*) echo "SELFTEST FAIL (protected line printed): stop"; exit 3;; esac
{ echo "== host / clock"; hostname; date '+%F %T %z'
  echo "== nvidia-smi"; nvidia-smi --query-gpu=index,name,memory.used,memory.total,utilization.gpu --format=csv,noheader 2>&1
  nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader 2>&1
  echo "== free -g"; free -g 2>&1
  echo "== load"; cat /proc/loadavg; echo "nproc $(nproc)"
  echo "== top cpu users (pcpu, user, comm)"; ps -eo pcpu=,user=,comm= --sort=-pcpu | head -8
  echo "== df /home"; timeout 60 df -B1 /home; df -h /home | tail -1
  echo "== target dir"; if [ -e "$T" ] || [ -L "$T" ]; then echo "EXISTS: $T"; ls -la "$T"; else echo "absent: $T"; fi
  echo "== /home/thsxw realpath: $(readlink -f /home/thsxw)"
} 2>&1 | fm
{ echo "== CL133 code / E / inputs / plan digests (in place)"
  (cd $B && timeout 60 sha256sum code/* E/*.py inputs/* plan_cl133_b1.json)
  echo "== src tree: digest of the sorted per-file sha list (CL133 evidence/step2/src_sha256.txt format)"
  L=$(cd $B/src && timeout 300 nice -n 19 find . -type f ! -path '*/__pycache__/*' -print0 | sort -z | xargs -0 sha256sum)
  echo "src lines $(printf '%s\n' "$L" | wc -l) list-sha $(printf '%s\n' "$L" | sha256sum | cut -c1-64)"
  unset L
  echo "== __pycache__ entries under $B: $(timeout 60 find $B -name __pycache__ | wc -l)"
  echo "== interpreter"; ls -l "$PY"; readlink -f "$PY"
  echo "== UniTraj sources bound by the CL133 plan"; (cd $UR && sha256sum unitraj/datasets/autobot_dataset.py unitraj/datasets/base_dataset.py)
  echo "== E writer: native_write signature and batch_id lines"
  grep -n "def native_write" -A3 $B/E/run_dynamic_autobot_sample.py
  grep -n "batch_id" $B/E/run_dynamic_autobot_sample.py | head -20
  echo "== CL133 work/output dirs (exist check only)"; ls -ld $B/work $B/logs 2>&1
  echo "== current dev H5 dir (stat only)"; ls -l --time-style=full-iso $DH 2>&1
  echo "== pull key"; ls -l $HOME/.ssh/id_pull243 2>&1
} 2>&1 | fm
echo "== 241 -> 243 reachability: rsync --list-only of out_h0_a (243 side nice/ionice)"
SSHCMD="ssh -i $HOME/.ssh/id_pull243 -o BatchMode=yes -o StrictHostKeyChecking=yes -o ConnectTimeout=20"
RP="nice -n 19 ionice -c2 -n7 rsync"
{ timeout 120 rsync --list-only --rsync-path="$RP" -e "$SSHCMD" "thsxw@10.4.42.243:$R243/out_h0_a/" < /dev/null; echo "[list top rc $?]"
  echo "-- recursive file count under out_h0_a/scenarios/"
  timeout 120 rsync --list-only -r --rsync-path="$RP" -e "$SSHCMD" "thsxw@10.4.42.243:$R243/out_h0_a/scenarios/" < /dev/null | grep -c '^-'
} 2>&1 | fm
echo "== end $(date '+%F %T %z')"
