from pathlib import Path
import hashlib,sys,json,gzip,csv,re
o=Path(__file__).resolve().parent
t=o.parents[3]
l=o.parent
rec=o/'records'
def h(b):return hashlib.sha256(b).hexdigest()
def sha(p):return h(p.read_bytes())
def check(k,a,b):
 print(k,'observed',a,'expected',b)
 if a!=b:raise ValueError(k)
def table(name,rows):
 with (o/name).open('x',encoding='utf8',newline='') as f:
  wr=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter='\t',lineterminator='\n')
  wr.writeheader()
  wr.writerows(rows)
 print(name,'records',len(rows),'sha256',sha(o/name))
approval=Path.home()/'.codex/sessions/2026/12/13/rollout-2026-12-13T22-02-30-01a26fb6-563a-7ef3-ba9b-254c24511ea7.jsonl'
evidence=[]
for n,line in enumerate(approval.open(encoding='utf8'),1):
 if n not in [223,227,271]:continue
 r=json.loads(line)
 p=r['payload']
 val=p['output'] if n==223 else json.loads(p['arguments'])['message'] if n==227 else p['content'][0]['text']
 if not isinstance(val,str):val=json.dumps(val,ensure_ascii=False)
 evidence.append(dict(line=n,stamp=r['timestamp'],kind=p['type'],text=val))
 if n==271:break
check('authorization',evidence[-1]['text'].strip(),'明确允许')
with (rec/'approval.json').open('x',encoding='utf8') as g:json.dump(evidence,g,ensure_ascii=False,indent=2)
space=(rec/'space.txt').read_text('utf-8-sig').splitlines()
check('terminal status',space[-1].strip(),next(line for line in space if re.match(r'^\[ssh_log\] #\d+ host=10\.4\.42\.243 rc=0$',line)))
check('no attached 08 production after completion marker',[x.strip() for x in space[space.index('NDP08_FORMAL_READBACK_COMPLETE')+1:] if x.strip() and not x.startswith('[ssh_log]')],[])
check('exit',space[space.index('NDP08_FORMAL_READBACK_COMPLETE')-1],'EXIT 0')
print('space observation',space[1])
summary=[]
files=[]
for s in ['06','07','08']:
 d=o/('s'+s+'_a')
 f=json.loads((d/'facts.json').read_bytes())
 k=f['seed']
 check('seed',str(k),'202610'+s)
 check('verification',(rec/('verify'+s+'_a.txt')).read_text('utf-8-sig').strip().splitlines()[-1],'RESULT: PASS '+str(k))
 check('signed marker',f['marker'].split()[0],'NDP'+s+'_FORMAL_READBACK_COMPLETE')
 check('DB timings',f['exit_mtime']<f['hash_start']<=f['hash_end']<=f['finish'],True)
 check('export',sha(o/('export'+s+'.sh')),f['export_sha256'])
 for a,b in [('receipt.json','receipt_sha256'),('readback.json','readback_sha256'),('history.tsv','manifest_sha256'),('s0_rows_%s.gz'%k,'gzip_sha256')]:
  check(a,sha(d/a),f[b])
 check('S0 stream',h(gzip.decompress((d/('s0_rows_%s.gz'%k)).read_bytes())),f['stream_sha256'])
 check('S0 rows',f['verified_rows'],f['s0'])
 check('score bound',0<=f['min_score']<=f['max_score']<=1,True)
 for p in sorted(d.iterdir()):
  files.append(dict(seed=k,path=p.relative_to(o).as_posix(),bytes=p.stat().st_size,sha256=sha(p)))
 line=space.index(f['root'])
 device,mount,avail=space[line+2].split()
 print('free',f['root'],device,mount,avail)
 print('full hash observation',s,f['hash_start'],f['hash_end'],'exit mtime',f['exit_mtime'],'start proxy',f['log_birth'],'SSH',f['ssh']['n'])
 print('identity',s,f['sha256'],f['receipt_sha256'],f['index_sha256'],f['manifest_sha256'],f['adapter_sha256'])
 print('count',f['rows'],f['size'],f['verified_rows'],f['history_bytes'],f['path_agrees'])
 row={a:f[a] for a in ('seed','database','launch','path_agrees','exit_path','exit','exit_mtime','log_birth','marker','log','log_sha256','readback_line','readback_sha256','rows','size','sha256','receipt','receipt_sha256','checkpoint_sha256','hash_start','hash_end','start','finish','nice','verified_rows','stream_bytes','stream_sha256','compressed_bytes','gzip_sha256','export_sha256','min_score','max_score','index','index_sha256','history_bytes','manifest_sha256','descriptor','descriptor_sha256','adapter','adapter_sha256','actions_sha256','verifier_sha256','free_bytes')}
 row.update(source_ssh=f['ssh']['n'],source_stdout_sha256=f['ssh']['stdout_sha256'],pc_directory=d.name,history_root=f['root']+'/native_v1/payloads',history_tsv=d.name+'/history.tsv',device=device,mount=mount,latest_space_time=space[1],latest_free_bytes=int(avail))
 summary.append(row)
table('FACTS.tsv',summary)
table('FILES.tsv',files)
print('S0 total',sum(x['verified_rows'] for x in summary))
print('distinct manifest digests',len(set(x['manifest_sha256'] for x in summary)))
print('RESULT: PASS')
