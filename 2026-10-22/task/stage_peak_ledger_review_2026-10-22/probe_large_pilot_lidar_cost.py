"""Bounded read-only cost probe of lidar_pc columns in one large fixed-pilot DB."""
import base64
import shlex
import subprocess
import sys

remote = r'''
import hashlib,json,os,pathlib,sqlite3,time
p=pathlib.Path('/mnt/disk1/thsxw/unitraj_av2_v1/data/extracted/nuplan_v1.1_split_v2/data/cache/test/2021.06.28.16.57.59_veh-26_04745_06261.db')

def proc_io():
    out={}
    for line in pathlib.Path('/proc/self/io').read_text().splitlines():
        key,value=line.split(':',1)
        out[key]=int(value)
    return out

def pressure():
    return pathlib.Path('/proc/pressure/io').read_text().strip()

def diskstats():
    rows=[]
    for line in pathlib.Path('/proc/diskstats').read_text().splitlines():
        parts=line.split()
        if len(parts)>=14 and parts[2] in {'sda','sdb','nvme0n1'}:
            rows.append(line.strip())
    return rows

before={'self_io':proc_io(),'pressure':pressure(),'diskstats':diskstats(),'loadavg':pathlib.Path('/proc/loadavg').read_text().strip()}
t0=time.monotonic()
con=sqlite3.connect('file:'+str(p)+'?mode=ro&immutable=1',uri=True)
con.execute('PRAGMA query_only=ON')
calls=0
def yield_progress():
    global calls
    calls+=1
    if calls % 200 == 0:
        time.sleep(0.001)
    return 0
con.set_progress_handler(yield_progress,1000)
plan=con.execute('EXPLAIN QUERY PLAN SELECT token,timestamp,prev_token,next_token FROM lidar_pc').fetchall()
count=0; min_ts=None; max_ts=None
digest=hashlib.sha256()
for token,timestamp,prev_token,next_token in con.execute('SELECT token,timestamp,prev_token,next_token FROM lidar_pc'):
    count+=1
    ts=int(timestamp)
    min_ts=ts if min_ts is None or ts<min_ts else min_ts
    max_ts=ts if max_ts is None or ts>max_ts else max_ts
    digest.update(token); digest.update(str(ts).encode())
con.close()
elapsed=time.monotonic()-t0
after={'self_io':proc_io(),'pressure':pressure(),'diskstats':diskstats(),'loadavg':pathlib.Path('/proc/loadavg').read_text().strip()}
delta={k:after['self_io'].get(k,0)-before['self_io'].get(k,0) for k in after['self_io']}
print(json.dumps({'path':str(p),'size':p.stat().st_size,'query_plan':plan,'rows':count,'min_timestamp':min_ts,'max_timestamp':max_ts,'digest':digest.hexdigest(),'elapsed_s':elapsed,'progress_calls':calls,'self_io_delta':delta,'before':before,'after':after},sort_keys=True))
'''
encoded=base64.urlsafe_b64encode(remote.encode()).decode()
bootstrap=f"import base64;exec(base64.urlsafe_b64decode('{encoded}').decode())"
command=' '.join(shlex.quote(x) for x in ['nice','-n','19','ionice','-c3','python3','-B','-c',bootstrap])
cp=subprocess.run([
    'ssh.exe','-o','BatchMode=yes','-o','ConnectTimeout=15',
    '-i',r'C:\Users\12254\.ssh\id_ed25519','thsxw@10.4.42.243',command
],text=True,capture_output=True,timeout=180)
sys.stdout.write(cp.stdout)
sys.stderr.write(cp.stderr)
raise SystemExit(cp.returncode)
