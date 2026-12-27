"""Operator preparation only. Use after the preceding stage closes and resources are verified."""
from pathlib import Path
import sys,hashlib,json,shlex,time
w=Path(__file__).resolve().parent
src=(w/'make06.py').read_bytes()
assert hashlib.sha256(src).hexdigest()=='1df1943b49df1452df6e45d8e9d6d6e8d71a0615bceaab9bf42c5fcfcf477035'
src=src.decode()
exec(src[:src.index('seed=20261006')])
tag,record,pin,baseline,baseline_sha,*extra=sys.argv[1:]
assert not extra or (tag=='p08' and len(extra)==4)
assert tag=='p08'
schedule=check(rev/'mt/PRIORITY_FOLLOW30_r2.md','26721788fdd340de0a22f3f48a265f41dfd369f89fc65feb87ecd57fc39f1e07')
deadline=epoch('23:59')
q6=check(rev/'q6/PRIORITY_Q6.txt','078a92eb40468cede1318855dbf75a6d752f25d52586754dd71891079aee3561')
logged(int(baseline),baseline_sha)
base=json.loads((log/(baseline+'_10.4.42.241/stdout.txt')).read_text().splitlines()[1])
assert base['state']=='CLOSED' and base['stage'][0]==tag[0] and base['stage'][1:]<tag[1:] and base['parent_exit']==0 and base['rows']==36854
assert base['codes']==([0,0] if tag[0]=='p' else [0])
assert base['grant']==sha((w/('grant06.json' if base['stage']=='p06' else base['stage']+'.grant.json')).read_bytes())
span=base['end']-base['begin']
assert span>0
floor=(60 if tag[0]=='p' else 30)*60*10**9
# Keep original minimum. If exceeded, round observed duration up, plus five minutes for handoff.
duration=floor if span<=floor else ((span+60*10**9-1)//(60*10**9)+5)*60*10**9
assert time.time_ns()+duration<deadline
print('stage, baseline, ns, reserve_ns',tag,baseline,span,duration)
order=['p06','c06','p07','c07','p08','c08']
assert tag in order[1:]
prev=order[order.index(tag)-1]
capacity=logged(int(record),pin)
raw=(log/(record+'_10.4.42.241/stdout.txt')).read_text()
z=json.loads(raw.splitlines()[1])
assert z['state']=='CLOSED' and z['stage']==prev and z['parent_exit']==0 and z['rows']==36854
assert z['codes']==([0,0] if prev.startswith('p') else [0])
assert z['grant']==sha((w/('grant06.json' if prev=='p06' else prev+'.grant.json')).read_bytes())
assert 'room_after_8' in raw
a=next(v.split() for v in raw.splitlines() if v.startswith('admit '))
assert 0<=time.time()-float(a[1])<=240 and a[2::2]==['ram','credit','net','room_after_8']
plan=6*2**30
net=int(a[3])+int(a[5])-94*2**30
assert net==int(a[7]) and net-8*2**30==int(a[-1]) and plan<=net<8*2**30
role='pair' if tag[0]=='c' else 'predict'
seed=int('202610'+tag[1:])
stage=str(seed)+'_'+role
prstage='202610'+prev[1:]+('_predict' if prev[0]=='p' else '_pair')
g=json.loads((w/'grant06.json').read_bytes())
g.update(memory_bytes=plan,expires_ns=deadline,schedule=schedule,sharing=q6,role=role,seed=seed,resource_proof=capacity,capacity=capacity,previous_stage=prev,previous_close=z['closed'])
assert g['source']==source and g['review_sha']==priority and g['review_receipt']==proof and g['library_review']==libs
files={}
if role=='pair':
 g.update(model=None,priority_sha=None,prediction_close=z['closed'],duration_ns=duration)
 g=pack(g)
 args=bp.arguments(seed,role,source,sha(g),g,accepted_prediction_close=z['closed'])
else:
 gpu,=[l for l in raw.splitlines() if l.startswith(bp.GPU+',')]
 index=raw.splitlines().index(gpu)
 free=int(gpu.split(',')[2].split()[0])
 assert gpu.split(',')[1].strip()=='610.57.04'
 idle=free>=32000 and gpu.split(',')[3].strip()=='0 %' and raw.splitlines()[index+1]=='0'
 shared={}
 if extra:
  # The two SHA arguments must come from the independent handoff, never inferred from the proposed files.
  proof_file,peak_sha,allow_file,allow_sha=extra
  def signed_file(n,h):
   f=Path(n)
   assert f.is_file() and not f.is_symlink()
   x=f.read_bytes()
   assert sha(x)==h
   y=json.loads(x)
   assert x==pack(y)
   return y
  pk=signed_file(proof_file,peak_sha)
  decision=signed_file(allow_file,allow_sha)
  assert pk['run']==bp.RUN and pk['source']==source and pk['gpu']==bp.GPU and pk['driver']=='610.57.04'
  assert pk['host']=='newslab-server-241' and pk['stage'] in ('p06','p07') and pk['stage']<tag
  assert pk['placement']=='single_row' and pk['rows']==36854 and (pk['scope'],pk['coverage']) in (('process_device_full_lifetime','complete'),('process_device_samples','observed_only'))
  assert pk['closed']==base['closed'] and pk['stage']==base['stage'] and pk['grant']==base['grant']
  assert pk['runtime']==base['runtime'] and len(pk['runtime'])==64
  assert type(pk['peak_mib']) is int and pk['peak_mib']>0
  # Independently pinned original evidence. Samples must identify our own GPU worker.
  assert type(pk['native_record']) is int and pk['native_record']>0
  logged(pk['native_record'],pk['native_sha'])
  if pk['scope']=='process_device_samples':
   assert pk['upper_bound'] is False and pk['duration_ns']==span and pk['start']==base['start']
   receipt=(log/(str(pk['native_record'])+'_10.4.42.241/stdout.txt')).read_text().splitlines()
   assert json.loads(receipt[1])==dict(stage=pk['stage'],state='PENDING',started=True,hold=False)
   observed=int(datetime.datetime.fromisoformat(receipt[0]).timestamp())*10**9
   assert base['begin']<=observed<base['end']
   assert receipt[3].startswith('GPU '+bp.GPU+', 610.57.04, ')
   key=receipt[4].split()
   assert key[::2]==[pk['stage']+'_pane','worker','tick','used_mib'] and len(key)==8
   assert all(v.isdigit() and int(v)>0 for v in key[1::2])
   assert list(map(int,key[1::2]))==[pk['pane'],pk['worker'],pk['tick'],pk['peak_mib']]
  margin=decision['margin_mib']
  assert type(margin) is int and margin>0 and free>=pk['peak_mib']+margin
  assert decision==dict(decision='SHARED_VERIFIED',stage=tag,run=bp.RUN,capacity=capacity,
   source=source,peak_sha=peak_sha,margin_mib=margin,sharing=q6,schedule=schedule,
   duration_ns=duration,expires_ns=deadline,cpu_io_ok=True,throughput_ok=True,
   k6_t1_clear=True,remaining_host_bytes=decision['remaining_host_bytes'])
  other=decision['remaining_host_bytes']
  assert type(other) is int and 0<=other<=net-plan
  shared=dict(mode='shared',peak_proof=peak_sha,peak_mib=pk['peak_mib'],margin_mib=margin,
              shared_review=allow_sha,host_bytes=plan+other)
  if pk['scope']=='process_device_samples':
   shared.update(peak_basis='observed_only',upper_bound=False)
 else:assert idle
 model=g['model']
 path=w/('candidate'+tag[1:]+'.json')
 if seed==20261007:
  logged(10114,'c8767919d9a459b480c978d661828c204847cd153bae6b9bc0f0063e69c2d3d9')
  check(path,'bc07af18999194f9357605f4bc925b7642d93201de9cfa178e9dd4c292aeef94')
 else:
  check(path,'918e7bea87762c3908f4d1a02262c9c0346c5ba8c8dc57e008172f394434d81d')
 model.update(files=json.loads(path.read_bytes()),sidecar=json.loads((w/'sidecars.json').read_bytes())[str(seed)])
 p=json.loads((w/'priority06.json').read_bytes());p.update(host_bytes=plan,expires_ns=deadline,priority_proof=schedule,sharing=q6,seed=seed,resource_proof=capacity,duration_ns=duration)
 p.update(shared)
 p=pack(p)
 files[str(seed)+'.GPU0.priority.json']=p
 g.update(priority_sha=sha(p))
 g=pack(g)
 args=bp.arguments(seed,role,source,sha(g),g,priority_bytes=p)
files[stage+'.grant.json']=g
exec(src[src.index('entry="""'):src.index('cmd="""')])
job=job.replace('p06.',tag+'.')
cmd="""set -euC
umask 077
date -Is
test "$(id -u)" = 1000090
test "$(hostname)" = newslab-server-241
cd /home/thsxw/mtr_formal_241/mt_cl1308_a02
test "$(pwd -P)" = /home/thsxw/mtr_formal_241/mt_cl1308_a02
"""+f"""test "$(cat {prev}.exit)" = 0
test "$(tail -1 {prev}.receipt)" = 'CLOSED {z['closed']}'
test "$(sha256sum {prstage}/CLOSED.json|cut -c1-64)" = {z['closed']}
test "$(sha256sum downstream/FILES.tsv|cut -c1-64)" = {source}
for f in TRAINING_HOLD HOLD.json PRECHECK.json {prstage}/HOLD.json {stage} {' '.join(files)} {tag}.receipt {tag}.errors {tag}.exit;do
if test -e "$f" || test -L "$f";then exit 45;fi
done
if tmux has-session -t '=MT_CL1308_a02_{tag}' 2>/dev/null;then exit 46;fi
test "$(ulimit -n)" -ge 128
test "$(df --output=iavail .|tail -1)" -gt 100
/usr/bin/python3 -IBS - <<'INSTALL'
import os,time
from pathlib import Path
import subprocess
def live_cpu(rows,capacity):
 columns=rows[1].split()
 data=[list(map(int,row.split())) for row in rows[3:]]
 assert len(data)==3 and all(len(row)==len(columns) for row in data)
 def total(name):return sum(row[columns.index(name)] for row in data)
 # id excludes wait and steal. Use the interval, not the first (cumulative) line.
 print('admission_cpu',capacity,'load1',os.getloadavg()[0], 'interval_sums_id_wa_si_so_bi_bo',*[total(k) for k in ('id','wa','si','so','bi','bo')],flush=True)
 if capacity*total('id')<2*100*len(data):raise SystemExit('defer:current idle')
 if all(row[columns.index('si')]+row[columns.index('so')]>0 for row in data):raise SystemExit('defer:active swapping')
rows=subprocess.check_output(['/usr/bin/vmstat','-n','1','4'],text=True,env=dict(LC_ALL='C',PATH='/usr/bin:/bin'),timeout=12).splitlines()
live_cpu(rows,len(os.sched_getaffinity(0)))
files={files!r}
for n,b in files.items():
 with Path(n).open('xb') as f:
  f.write(b);f.flush();os.fsync(f.fileno());os.fchmod(f.fileno(),0o400)
fd=os.open('.',os.O_DIRECTORY|os.O_RDONLY);os.fsync(fd);os.close(fd)
INSTALL
sha256sum --quiet -c - <<'CHECK'
"""+''.join(sha(b)+'  '+n+'\n' for n,b in files.items())+f"""CHECK
sha256sum downstream/FILES.tsv {' '.join(files)}
tmux new-session -d -s MT_CL1308_a02_{tag} -c "$PWD" /bin/bash --noprofile --norc -c """+shlex.quote(job)+"""
echo PARENT_SUBMITTED
date -Is
"""
compile(cmd.split("<<'INSTALL'\n")[1].split('\nINSTALL\n')[0],'install','exec')
check(w/'receipt_stage.py','5ea1bedff3a8d7875c2836ee766dda5911f8881034e30b034ecb0332e1c37006')
status=(w/'stage_p06.sh').read_text().replace(' p06 2fc9dd4d3b915f236665a84913f0429d4474bd8e97553564acc5b15e52ccdebe ',' '+tag+' '+sha(g)+' ')
assert sha(g) in status
write('stage_'+tag+'.sh',status.encode())
write(tag+'.grant.json',g)
if role=='predict':write(tag+'.priority.json',p)
write('issue_'+tag+'.sh',cmd.encode())
