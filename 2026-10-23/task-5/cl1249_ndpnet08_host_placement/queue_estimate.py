"""Schedule sensitivity only. Counts, timestamps and an earlier estimate, no scientific outputs."""
from pathlib import Path
from datetime import datetime,timedelta
import re,json,hashlib
root=Path(__file__).resolve().parents[1]
site=root/'cl131_post_seed2_tools/phase_b/ssh_log/9351_10.4.42.243'
base=root/'cl993_ndpnet_densetnt_seed08_ledger_criticalpath'
n1=base/'cl1180_n1zero243'
n2=base/'cl1187_n2_06_243'
sha=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
record=json.loads((site/'meta.json').read_text())
snap=(site/'stdout.txt').read_text()
assert record['rc']==0 and sha(site/'stdout.txt')==record['stdout_sha256']
assert sha(Path(__file__).with_name('queue243.sh'))==record['request_sha256']
n1cfg=root/'cl1185_approval_243_n1zero_frames_and_118_plan/files/config_N1_02.json'
for f in [n1cfg,n1/'code/runner.py',n1/'code/check_zero.py',n2/'code/config_N2_06.json',n2/'code/switch_n2_06.sh']:
    assert re.search('^'+sha(f)+'  [^ ]+/'+re.escape(f.name)+'$',snap,re.M)
    print('MATCH',f.name,sha(f))
print('N1 order',json.loads(n1cfg.read_text())['order'])
print('N2 order',json.loads((n2/'code/config_N2_06.json').read_text())['order'])
d=datetime.fromisoformat
s=d(re.search(r'^(\S+) SHARD_START N1_20261006_s00',snap,re.M)[1])
t=d(snap.splitlines()[-1])
tz_adjust=d(record['end'])-t
n=int(re.search(r'^N1_20261006 done (\d+)',snap,re.M)[1])
total=len(json.loads((n1/'shards/SHARDS.json').read_text())['shards'])
assert n==len(re.findall(r' SHARD_RC \S+ rc=0 ',snap)) and 0<n<total
print('Host clock',t,'PC receipt',record['end'],'first shard',s,'done',n,'of',total)
print('elapsed_s',(t-s).total_seconds(),'minutes per completed shard including unfinished time',(t-s).total_seconds()/60/n)
end=d(record['end'])+(t-s)*((total-n)/n)
print('N1 linear clock estimate, PC time',end)
est=(n2/'outputs/ESTIMATE_N2_06.txt').read_text()
for stage,lo,hi in re.findall(r'^SEED06 (\w+) .*? hours ([\d.]+) to ([\d.]+) end ',est,re.M):
    if stage=='zero_N2':
        early=end+timedelta(hours=float(lo))
        late=end+timedelta(hours=float(hi))
        print('N2 extrapolation for 06',early,late)
    if stage=='subset_01m':
        print('06 0.1 m if signed and immediate',early+timedelta(hours=float(lo)),late+timedelta(hours=float(hi)))
print('No transition time, no interruption, no extra runs. These are scenarios, not bookings.')
