#!/bin/bash
# CL999B step 1 on 241 (read-only, no writes). Dispatch section 2 item 2: reachable; available space; the target root
# is absent (the dispatch names only the rehearsal root /home/thsxw/cl999_build_rehearsal); plus the host identity
# lines property 3 asks the build to record and whether the bound build inputs used by s08_job.sh are in place
# (existence and sha256 only). Every output line passes fm after an on-server self-test.
set -u
export LC_ALL=C
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
fm() { awk '{ l=tolower($0); if (l ~ /split|confirm|heldout|sealed|truth|judgement/ || $0 ~ /留出|封存|真值/) { d++; next }
  if (gsub(/[0-9][0-9][0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]\.[0-9][0-9]_veh-[0-9]+/, "<REC>")) m++; print }
  END { print "   [filter: dropped " d+0 " protected-word lines; masked recording ids on " m+0 " lines]" }'; }
echo "== filter self-test on this server's awk (synthetic token, not a real recording); abort unless masked"
ST=$(printf 'x/2000.01.01.00.00.00_veh-0_00001_00002.db\nsecret_split_name\nplain line\n' | fm)
printf '%s\n' "$ST"
case "$ST" in *'x/<REC>_00001_00002.db'*'dropped 1 protected-word lines; masked recording ids on 1 lines'*) echo "SELFTEST PASS";; *) echo "SELFTEST FAIL: stop"; exit 3;; esac
case "$ST" in *secret_split_name*) echo "SELFTEST FAIL (protected line printed): stop"; exit 3;; esac
{ echo "== clock"; date '+%F %T %z'
  echo "== nvidia-smi"; nvidia-smi --query-gpu=index,name,memory.used,memory.total,utilization.gpu --format=csv,noheader 2>&1
  echo "== free -g"; free -g 2>&1; echo "== load"; cat /proc/loadavg
  echo "== host"; hostname; nproc; grep -m1 'model name' /proc/cpuinfo; uname -sr; grep '^PRETTY_NAME=' /etc/os-release
  echo "== df -B1"; df -B1 /home /mnt/evo 2>&1
  echo "== target root /home/thsxw/cl999_build_rehearsal: exists $([ -e /home/thsxw/cl999_build_rehearsal ] && echo yes || echo no)"
  echo "== bound build inputs (existence, sha256)"
  echo "python: exists $([ -x "$PY" ] && echo yes || echo no); version $("$PY" -I -B -c 'import sys,h5py,numpy; print(sys.version.split()[0], h5py.__version__, numpy.__version__)' 2>&1)"
  for f in /home/thsxw/cl133/code/run_cl133_b1.py /home/thsxw/cl133/code/base_dataset_provenance_cl133.py /home/thsxw/cl133/code/cl133_compare.py; do
    echo "$f: $([ -f "$f" ] && sha256sum "$f" | cut -c1-64 || echo absent)"; done
  echo "pull key ~/.ssh/id_pull243: present $([ -f "$HOME/.ssh/id_pull243" ] && echo yes || echo no) (content not read)"
  echo "CL968 rehearsal dir /home/thsxw/cl968_h5rehearsal: exists $([ -d /home/thsxw/cl968_h5rehearsal ] && echo yes || echo no)"
} 2>&1 | fm
echo "== end $(date '+%F %T %z')"
