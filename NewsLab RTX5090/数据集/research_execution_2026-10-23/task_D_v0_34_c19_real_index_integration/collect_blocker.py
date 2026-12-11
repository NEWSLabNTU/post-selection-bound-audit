"""stdin-only readonly source accounting discrepancy and fresh budget status."""
import hashlib,json,os,sqlite3,subprocess,shutil,socket,sys
from pathlib import Path
P=Path('/mnt/disk1/thsxw/unitraj_av2_v1')
gpu=subprocess.run(['nvidia-smi'],capture_output=True,text=True);assert gpu.returncode==0
date=subprocess.run(['date','--iso-8601=ns'],capture_output=True,text=True).stdout.strip()
def audit(event,args):
    if event=='open':
        mode,flags=args[1],args[2]
        if (isinstance(mode,str) and any(c in mode for c in 'wax+')) or (isinstance(flags,int) and flags&(os.O_WRONLY|os.O_RDWR|os.O_CREAT|os.O_TRUNC|os.O_APPEND)):
            raise RuntimeError('read-only diagnostic write prohibited')
    if event in ('os.mkdir','os.remove','os.rename','os.rmdir','os.chmod','os.truncate','subprocess.Popen'):raise RuntimeError('read-only diagnostic mutation prohibited')
sys.addaudithook(audit)
def sha(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(1<<20),b''):h.update(b)
    return h.hexdigest()
def load(p):return json.loads(p.read_text())
old=P/'runtime/task_D_train_s02_continuation_v0_27/train-s02-batch-0006'
spec=load(old/'c_dispatch_spec.json')
db=P/'runtime/cross_stage_scheduler_v1/cross_stage_ledger.sqlite3'
c=sqlite3.connect(db.as_uri()+'?mode=ro',uri=True);c.row_factory=sqlite3.Row
rows=[];first=None
for i,item in enumerate(spec['recordings']):
    rr=dict(c.execute('SELECT * FROM reservations WHERE task_id=?',(item['task_id'],)).fetchone())
    artifact=dict(c.execute('SELECT * FROM artifacts WHERE task_id=?',(item['task_id'],)).fetchone())
    root=Path(rr['output_root']);paths=[root,*root.rglob('*')]
    assert not any(x.is_symlink() for x in paths)
    actual=sum(x.stat().st_blocks*512 for x in paths)
    r={'ordinal':i,'recording_id':item['recording_id'],'root':str(root),'ledger_committed_bytes':rr['actual_written_bytes'],
       'current_allocated_bytes':actual,'committed_minus_current':rr['actual_written_bytes']-actual,'artifact_tree_sha256':artifact['sha256']}
    if actual!=rr['actual_written_bytes'] and first is None:
        h=hashlib.sha256()
        for path in sorted(x for x in paths if x.is_file()):
            h.update(path.relative_to(root).as_posix().encode()+b'\0')
            with path.open('rb') as f:
                for b in iter(lambda:f.read(1<<20),b''):h.update(b)
        r['current_file_tree_sha256']=h.hexdigest();r['file_tree_sha_matches_commit']=h.hexdigest()==artifact['sha256']
        r['current_directories']=[{'path':x.relative_to(root).as_posix(),'allocated':x.stat().st_blocks*512} for x in paths if x.is_dir()]
        first=i
    rows.append(r)
c.close()
s=socket.socket(socket.AF_UNIX,socket.SOCK_STREAM);s.settimeout(30)
s.connect(str(db.with_name('scheduler.sock')));s.sendall(b'{"op":"status"}\n')
with s.makefile('rb') as f:reply=json.loads(f.readline(32<<20))
s.close();assert reply['ok']
st=reply['result']
print(json.dumps({'server_date':date,'nvidia_first_line':gpu.stdout.splitlines()[0],'recording_allocation_comparison':rows,
 'first_mismatch_ordinal':first,'budget_status':{k:v for k,v in st.items() if k not in ('reservations','artifacts')},
 'unsettled':[r for r in st['reservations'] if r['state'] in ('ACTIVE','HELD')],
 'production_operations':False,'new_server_files':0},sort_keys=True))
