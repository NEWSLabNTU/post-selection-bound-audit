set -u
date -Is
P=/home/thsxw/k11_k6_a03/probe_01
echo "== probe process"
ps -o pid=,ppid=,nlwp=,etimes=,time=,pcpu=,rss=,comm= -p 2329586 2>/dev/null || echo "probe 2329586 not present"
echo "== probe files"
ls -l --time-style=full-iso "$P/runs" 2>/dev/null
echo "== term"
cat "$P/runs/S1_full_241_01.term" 2>/dev/null || echo "no term file"
echo "== log lines"
wc -l "$P/runs/S1_full_241_01.jsonl" 2>/dev/null
head -c 1200 "$P/runs/S1_full_241_01.jsonl" 2>/dev/null
echo
echo "== log tail"
tail -n 4 "$P/runs/S1_full_241_01.jsonl" 2>/dev/null | cut -c1-900
echo "== host"
cat /proc/loadavg
grep -E 'MemAvailable|MemTotal' /proc/meminfo
nvidia-smi -i 0 --query-gpu=memory.used,memory.free --format=csv,noheader,nounits
nvidia-smi -i 0 --query-compute-apps=pid --format=csv,noheader,nounits | wc -l
echo "== own python-like processes"
ps -u 1000090 -o pid=,ppid=,etimes=,comm= | grep -E 'python|torchrun' || true
echo "== disk"
df -B1 --output=target,avail,iavail /home /mnt/evo 2>/dev/null
echo "== heldout names (names only)"
ls -la --time-style=long-iso /home/thsxw/cl131/cl1005_multiobj/heldout | cut -c1-160
date -Is
