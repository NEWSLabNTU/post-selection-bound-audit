"""Measure one bounded SQLite metadata query using read-only/query-only mode."""
import base64,json,shlex,subprocess,sys
remote=r'''
import json,os,pathlib,sqlite3,time
p=pathlib.Path('/mnt/disk1/thsxw/unitraj_av2_v1/data/extracted/nuplan_v1.1_split_v2/data/cache/train_boston/2021.09.30.19.04.00_veh-28_00025_00106.db')
def io():
 d={}
 for x in pathlib.Path('/proc/self/io').read_text().splitlines():
  k,v=x.split(':');d[k]=int(v)
 return d
before=io();t=time.monotonic()
con=sqlite3.connect('file:'+str(p)+'?mode=ro&immutable=1',uri=True)
con.execute('PRAGMA query_only=ON')
schema=con.execute("SELECT type,name,tbl_name,sql FROM sqlite_master WHERE type IN ('table','index') ORDER BY type,name").fetchall()
cols=con.execute('PRAGMA table_info(lidar_pc)').fetchall()
plan=con.execute('EXPLAIN QUERY PLAN SELECT MIN(timestamp),MAX(timestamp),COUNT(*) FROM lidar_pc').fetchall()
result=con.execute('SELECT MIN(timestamp),MAX(timestamp),COUNT(*) FROM lidar_pc').fetchone()
con.close();elapsed=time.monotonic()-t;after=io()
print(json.dumps({'path':str(p),'size':p.stat().st_size,'elapsed_s':elapsed,'read_bytes_delta':after['read_bytes']-before['read_bytes'],'rchar_delta':after['rchar']-before['rchar'],'lidar_columns':cols,'query_plan':plan,'result':result,'indexes':[{'name':x[1],'table':x[2],'sql':x[3]} for x in schema if x[0]=='index' and x[2]=='lidar_pc'],'tables':[x[1] for x in schema if x[0]=='table']}))
'''
enc=base64.urlsafe_b64encode(remote.encode()).decode();boot=f"import base64;exec(base64.urlsafe_b64decode('{enc}').decode())"
cmd=' '.join(shlex.quote(x) for x in ['nice','-n','19','ionice','-c3','python3','-B','-c',boot])
cp=subprocess.run(['ssh.exe','-o','BatchMode=yes','-o','ConnectTimeout=15','-i',r'C:\Users\12254\.ssh\id_ed25519','thsxw@10.4.42.243',cmd],text=True,capture_output=True,timeout=60)
sys.stdout.write(cp.stdout);sys.stderr.write(cp.stderr);raise SystemExit(cp.returncode)
