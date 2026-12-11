import subprocess, pathlib, json, os, time, hashlib, sys
L=pathlib.Path(__file__).resolve().parents[1]
D=L/'completed_BC'; D.mkdir(exist_ok=True)
HOST='root@connect.bjb1.seetacloud.com'
N='/root/autodl-tmp/autobot_train_v1/'
log=L/'logs/completion_transfer_pids.jsonl'
def register(pid,label,argv):
 with log.open('a',encoding='utf-8') as f:f.write(json.dumps(dict(pid=pid,label=label,argv=argv,utc=time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime())))+'\n')
register(os.getpid(),'fetch_completed',sys.argv)
def fetch(names,label):
 argv=['scp','-P','48329','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','ConnectTimeout=15','-p',*[HOST+':'+N+x for x in names],str(D)]
 with (D/(label+'.log')).open('wb') as f:
  p=subprocess.Popen(argv,stdout=f,stderr=subprocess.STDOUT);register(p.pid,label,argv)
  while p.poll() is None:
   time.sleep(10)
   if label=='archive':print('ARCHIVE_DOWNLOAD_BYTES',sum((D/x).stat().st_size for x in names if (D/x).exists()),flush=True)
  if p.returncode:raise RuntimeError(label+' transfer failed; see local log')
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(8<<20),b''):h.update(b)
 return h.hexdigest()
fetch(['report.md','FINAL_RECEIPT_B_C.json','FINAL_WEIGHTS.json','B_C_MANIFEST.json','EXECUTOR_FREEZE.json','B_AUTHORIZATION.json','lr_selection.json','PROGRESS.md'],'report_metadata')
r=json.loads((D/'FINAL_RECEIPT_B_C.json').read_text())
assert sha(D/'report.md')==r['report_sha256'],'report SHA mismatch'
print('REPORT_HASH_VERIFIED',r['report_sha256'],flush=True)
fetch(['B_C_OUTPUTS.tgz'],'archive')
assert sha(D/'B_C_OUTPUTS.tgz')==r['archive_sha256'],'archive SHA mismatch'
(D/'LOCAL_TRANSFER_RECEIPT.json').write_text(json.dumps(dict(report_sha256=r['report_sha256'],archive_sha256=r['archive_sha256'],verified=True,utc=time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime())),indent=2),encoding='utf-8')
print('REPORT_AND_ARCHIVE_VERIFIED',flush=True)
