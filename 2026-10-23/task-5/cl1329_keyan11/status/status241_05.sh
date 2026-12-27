set -u
date -Is
P=/home/thsxw/k11_k6_a03/probe_01
echo "== probe process"
ps -o pid=,ppid=,nlwp=,etimes=,time=,pcpu=,rss=,comm= -p 2329586 2>/dev/null || echo "probe 2329586 not present"
echo "== term"
cat "$P/runs/S1_full_241_01.term" 2>/dev/null | tail -n 3 | cut -c1-600
echo "== log events"
/usr/bin/python3 -IBS - "$P/runs/S1_full_241_01.jsonl" <<'PY'
import json,sys
for line in open(sys.argv[1]):
    try:d=json.loads(line)
    except ValueError:
        print('partial line');continue
    e=d.get('event')
    if e=='stage':print('stage',d.get('stage'),'at_s',round(d.get('at_s',0),2),'cpu_s',round(d.get('cpu_s',0),2),'rss',d.get('status',{}).get('VmRSS'))
    elif e in ('group','end','exit','summary'):print(json.dumps({k:v for k,v in d.items() if k not in ('inside',)},sort_keys=True)[:1500])
    else:print(e)
PY
echo "== host"
cat /proc/loadavg
grep -E 'MemAvailable|MemFree|^Cached|Dirty|AnonPages' /proc/meminfo
nvidia-smi -i 0 --query-gpu=memory.used,memory.free --format=csv,noheader,nounits
echo "== memory by user (rss GiB, processes)"
ps -eo user:20,rss --no-headers | awk '{a[$1]+=$2;n[$1]++} END{for(u in a) if(a[u]>1048576) printf "%s %.2f %d\n",u,a[u]/1048576,n[u]}' | sort -k2 -nr | head -n 8
echo "== own python-like processes"
ps -u 1000090 -o pid=,ppid=,etimes=,comm= | grep -E 'python|torchrun' || true
date -Is
