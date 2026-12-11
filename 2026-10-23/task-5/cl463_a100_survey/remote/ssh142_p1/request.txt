# CL463 pass 1 on 142 (read-only; writes nothing; no installs; no CUDA init except torch.cuda.is_available()).
nvidia-smi
echo "=== 0 host"; date -Iseconds; hostname; whoami; id; uptime
echo "=== 1 nvidia-smi -L / query"
nvidia-smi -L
nvidia-smi --query-gpu=index,name,uuid,driver_version,memory.total,memory.used,memory.free,utilization.gpu,compute_mode,mig.mode.current,mig.mode.pending --format=csv
echo "--- mig instances"
nvidia-smi mig -lgi 2>&1
nvidia-smi mig -lci 2>&1
nvidia-smi mig -lgip 2>&1 | head -60
echo "--- compute apps"
nvidia-smi --query-compute-apps=gpu_uuid,pid,process_name,used_memory --format=csv 2>&1
for p in $(nvidia-smi --query-compute-apps=pid --format=csv,noheader 2>/dev/null); do ps -o pid=,user=,lstart=,etime=,args= -p "$p" | cut -c1-260; done
echo "--- nvcc"; (command -v nvcc && nvcc --version) 2>&1; ls -d /usr/local/cuda* 2>&1
echo "=== 2 reverse reachability"
for h in 10.4.42.243 10.4.42.241 10.4.42.139; do
  if timeout 3 bash -c "</dev/tcp/$h/22" 2>/dev/null; then echo "$h PORT22=OPEN"; else echo "$h PORT22=CLOSED_OR_TIMEOUT rc=$?"; fi
  ip route get $h 2>&1 | head -1
done
for u in https://pypi.org/simple/torch/ https://files.pythonhosted.org/ https://download.pytorch.org/whl/cu128/torch/ https://repo.anaconda.com/pkgs/main/linux-aarch64/repodata.json https://conda.anaconda.org/conda-forge/linux-aarch64/repodata.json https://github.com/; do
  echo "$u -> $(curl -sI -m 10 -o /dev/null -w '%{http_code} %{time_total}s' "$u" 2>&1)"
done
env | grep -iE '^(https?|no)_proxy=' | sed -E 's#//[^@/]*@#//<redacted>@#' || echo "no proxy env"
echo "--- pip config (names only)"; ls ~/.pip ~/.config/pip /etc/pip.conf ~/.condarc 2>&1
echo "=== 3 os / arch / glibc / cpu / mem"
uname -a; cat /etc/os-release | head -6; ldd --version 2>&1 | head -1
nproc; lscpu | grep -E '^(Architecture|Model name|Vendor ID|CPU\(s\)|Socket|NUMA node\(s\))'
free -b
echo "=== 4 conda / python / torch"
for c in conda mamba micromamba python3 python pip3; do printf '%s: ' $c; command -v $c || echo none; done
ls -d ~/miniconda3 ~/anaconda3 ~/miniforge3 ~/mambaforge /opt/conda /opt/miniconda3 /opt/anaconda3 /opt/miniforge3 2>&1
python3 -c 'import sys; print(sys.version)' 2>&1
python3 -B -c 'import torch; print("torch", torch.__version__, "cuda", torch.version.cuda, "avail", torch.cuda.is_available())' 2>&1 | tail -2
for C in ~/miniconda3 ~/anaconda3 ~/miniforge3 /opt/conda /opt/miniconda3 /opt/anaconda3 /opt/miniforge3; do
  [ -x "$C/bin/conda" ] || continue
  echo "--- conda at $C"; "$C/bin/conda" --version; "$C/bin/conda" env list 2>&1
  for P in "$C"/bin/python "$C"/envs/*/bin/python; do [ -x "$P" ] || continue
    echo "  $P: $("$P" -B -c 'import sys,platform;print(sys.version.split()[0],platform.machine())' 2>&1)"
    "$P" -B -c 'import torch; print("   torch", torch.__version__, "cuda", torch.version.cuda, "avail", torch.cuda.is_available())' 2>&1 | tail -1
  done
done
echo "=== 5 disks"
lsblk -o NAME,ROTA,TYPE,SIZE,FSTYPE,MOUNTPOINT,MODEL 2>&1
df -B1 -T -x tmpfs -x devtmpfs -x overlay -x squashfs
echo "--- mount options"; findmnt -no TARGET,SOURCE,FSTYPE,OPTIONS / /home /tmp /tmp3 2>&1
grep -E ' /tmp3 | /home | / ' /etc/fstab 2>&1
echo "--- /tmp3"; ls -ld /tmp3; ls -la /tmp3 2>&1 | head -40
for f in /tmp3/README* /tmp3/readme* /tmp3/*.txt /tmp3/*.md; do [ -f "$f" ] && { echo "### $f"; head -c 4000 "$f"; echo; }; done
echo "--- write permission tests (test -w only, nothing created)"
for t in ~ /tmp3 /tmp /data /scratch; do [ -e "$t" ] && echo "$t writable=$([ -w "$t" ] && echo yes || echo no)"; done
echo "--- home"; echo "$HOME"; ls -ld ~; du -sh ~ 2>/dev/null
echo "--- quota"; (command -v quota && quota -s) 2>&1; (command -v repquota >/dev/null && echo repquota-present)
echo "--- tmp cleanup config"; cat /etc/tmpfiles.d/*.conf /usr/lib/tmpfiles.d/tmp.conf 2>/dev/null | grep -vE '^\s*(#|$)' | head -30
crontab -l 2>&1 | head; ls /etc/cron.d /etc/cron.daily 2>&1; grep -rl tmp3 /etc/cron* 2>/dev/null
echo "=== 6 rules"
echo "--- /etc/motd"; cat /etc/motd 2>&1
echo "--- /etc/issue.net"; cat /etc/issue.net 2>&1
echo "--- sshd banner setting"; grep -iE '^\s*banner' /etc/ssh/sshd_config /etc/ssh/sshd_config.d/* 2>&1
echo "--- update-motd.d (names)"; ls /etc/update-motd.d 2>&1
for f in /etc/update-motd.d/*; do grep -lE 'echo|cat' "$f" >/dev/null 2>&1 && grep -vE '^\s*#' "$f" | grep -iE 'gpu|rule|please|queue|register|登記|登记|規|规|使用' | head -10; done
echo "--- notice files"; ls -la / | grep -iE 'readme|rule|notice|usage'; ls ~ 2>&1 | head -40
for f in ~/README* ~/readme* /home/README* /etc/profile.d/*motd* /etc/profile.d/*notice*; do [ -f "$f" ] && { echo "### $f"; head -c 4000 "$f"; echo; }; done
echo "--- users with home (count) and who is logged in"; ls /home | wc -l; who 2>&1 | awk '{print $1}' | sort | uniq -c
echo "=== end"
