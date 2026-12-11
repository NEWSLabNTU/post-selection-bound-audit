
import hashlib,json,os,shutil,sqlite3,subprocess,sys,time
from pathlib import Path
P=Path('/mnt/disk1/thsxw/unitraj_av2_v1')
PROD_CFG=P/'configs/task_C_cross_stage_ledger_v1_0/production.json'
PROD_CFG_SHA='1fea061fd6537ea27f01a47fafac49291ede93b0faae82860f2a567474e7d7a3'
def sha(p):
    h=hashlib.sha256()
    with Path(p).open('rb') as f:
        for b in iter(lambda:f.read(1<<20),b''):h.update(b)
    return h.hexdigest()
def ticks(pid):
    p=Path('/proc',str(pid),'stat')
    try:raw=p.read_text()
    except FileNotFoundError:return None
    return int(raw.rsplit(')',1)[1].split()[19])
def prod_summary():
    assert sha(PROD_CFG)==PROD_CFG_SHA
    cfg=json.loads(PROD_CFG.read_text());db=Path(cfg['ledger_path'])
    c=sqlite3.connect(db.as_uri()+'?mode=ro',uri=True);c.row_factory=sqlite3.Row;c.execute('BEGIN')
    try:data={t:[dict(r) for r in c.execute('SELECT * FROM '+t+' ORDER BY rowid')] for t in ('reservations','artifacts','events','budgets','metadata')}
    finally:c.close()
    openers={}
    for p in (db,Path(str(db)+'-wal'),Path(str(db)+'-shm'),Path(cfg['endpoint']['path'])):
        r=subprocess.run(['fuser',str(p)],stdin=subprocess.DEVNULL,capture_output=True,text=True,timeout=30)
        openers[str(p)]={'exit_code':r.returncode,'pids':r.stdout.split()}
    return {'business_sha256':hashlib.sha256(json.dumps(data,sort_keys=True,separators=(',',':')).encode()).hexdigest(),
        'counts':{t:len(v) for t,v in data.items()},
        'unsettled':[{k:r[k] for k in ('token','task_id','state','reserved_bytes','actual_written_bytes','output_root')} for r in data['reservations'] if r['state'] in ('ACTIVE','HELD')],
        'openers':openers,'scheduler_893054_ticks':ticks(893054),'server_ns':time.time_ns(),'free_bytes':shutil.disk_usage(P).free}
GPU=subprocess.run(['nvidia-smi'],stdin=subprocess.DEVNULL,capture_output=True,text=True,timeout=30,check=True).stdout
PROD_BEFORE=prod_summary()

import pickle
def _ro(event,args):
    if event=='open':
        m,f=args[1],args[2]
        if (isinstance(m,str) and any(c in m for c in 'wax+')) or (isinstance(f,int) and f&(os.O_WRONLY|os.O_RDWR|os.O_CREAT|os.O_TRUNC|os.O_APPEND)):
            raise RuntimeError('diagnostic write forbidden: '+str(args[0]))
    if event in ('os.mkdir','os.remove','os.rename','os.rmdir','os.chmod','os.chown','os.truncate','os.link','os.symlink','socket.connect','os.system'):
        raise RuntimeError('diagnostic mutation forbidden: '+event)
    if event=='subprocess.Popen' and list(args[1])[:1]!=['fuser']:raise RuntimeError('only fuser subprocess allowed')
    if event=='sqlite3.connect' and 'mode=ro' not in str(args[0]):raise RuntimeError('read-only SQLite required')
sys.addaudithook(_ro)
def emit(kind,**kw):print(json.dumps({'kind':kind,**kw},sort_keys=True,default=str),flush=True)
def load(p):return json.loads(Path(p).read_text(encoding='utf-8'))
def key(r):return [str(r['recording_id']),int(r['actual_anchor_timestamp_us'])]
PLAN=P/'code/task_D_continuation_v0_27/config/MACHINE_PLAN_V0_27.json'
assert sha(PLAN)=='29da9469d2c5a2eeb44a07ae7df4442cb6b20f6d25a7bb65455f6f736a5f2c47'
R=P/'runtime/task_D_train_s02_continuation_v0_27'
cfg=json.loads(PROD_CFG.read_text())
# Short autocommit reads only: no long-held read transaction on the live production WAL.
db=sqlite3.connect(Path(cfg['ledger_path']).as_uri()+'?mode=ro',uri=True);db.row_factory=sqlite3.Row
def ledger(task):
    rows=[dict(r) for r in db.execute('SELECT * FROM reservations WHERE task_id=?',(task,))]
    arts=[dict(r) for r in db.execute('SELECT * FROM artifacts WHERE task_id=?',(task,))]
    ev=[(r['sequence'],r['kind'],json.loads(r['payload_json']),r['unix_ns']) for r in db.execute('SELECT sequence,kind,payload_json,unix_ns FROM events WHERE task_id=? ORDER BY sequence',(task,))]
    created=[p for s,k,p,u in ev if k=='reservation_created']
    auth=[p for s,k,p,u in ev if k=='write_authorized']
    return {'reservations':rows,'artifacts':arts,'event_counts':{k:sum(1 for e in ev if e[1]==k) for k in sorted({e[1] for e in ev})},
      'created_bytes':[p.get('bytes') for p in created],'extensions':[p for s,k,p,u in ev if k=='reservation_extended'],
      'committed_events':[{'sequence':s,'payload':p,'unix_ns':u} for s,k,p,u in ev if k=='reservation_committed'],
      'held_events':[{'sequence':s,'payload':p,'unix_ns':u} for s,k,p,u in ev if k=='reservation_held'],
      'peak_write_authorization_bytes':max([int(p['actual_written_bytes'])+int(p['next_write_bytes']) for p in auth],default=None),
      'write_authorized_events':len(auth)}
def walk(root):
    """sha256_manifest + tree_allocated_bytes + per-file hashes in one read pass."""
    entries=[root,*root.rglob('*')]
    if any(p.is_symlink() for p in entries):raise RuntimeError('symlink in '+str(root))
    alloc=0;dirs=[];files={}
    for p in entries:
        s=p.stat();a=int(s.st_blocks*512);alloc+=a
        if p.is_dir():dirs.append({'path':'.' if p==root else p.relative_to(root).as_posix(),'alloc':a,'mtime_ns':s.st_mtime_ns,'ctime_ns':s.st_ctime_ns})
    tree=hashlib.sha256()
    for p in sorted(x for x in entries if x.is_file()):
        rel=p.relative_to(root).as_posix();tree.update(rel.encode()+b'\0');h=hashlib.sha256()
        before=p.stat()
        with p.open('rb') as f:
            for b in iter(lambda:f.read(1<<20),b''):tree.update(b);h.update(b)
        after=p.stat()
        files[rel]={'sha256':h.hexdigest(),'size':after.st_size,'alloc':after.st_blocks*512,'mtime_ns':after.st_mtime_ns,'ctime_ns':after.st_ctime_ns,
            'stable':(before.st_size,before.st_mtime_ns,before.st_ino)==(after.st_size,after.st_mtime_ns,after.st_ino)}
    return tree.hexdigest(),alloc,dirs,files
totals={'recordings':0,'scenes':0,'scene_mismatch':0,'tree_mismatch':0,'alloc_mismatch':0}
for n in range(2,7):
    w=R/('train-s02-batch-%04d'%n);bid=w.name
    spec=load(w/'c_dispatch_spec.json');view_sha=sha(w/'c_execution_view.json')
    rows=load(spec['batch_list']['path'])['rows'];assert sha(spec['batch_list']['path'])==spec['batch_list']['sha256']
    out=Path(spec['output_root'])
    emit('batch',batch_id=bid,spec_sha256=sha(w/'c_dispatch_spec.json'),view_sha256=view_sha,view_matches_spec=view_sha==spec['plan_sha256'],
         output_root=str(out),recordings=len(spec['recordings']),anchors=len(rows),index_task_id=spec['index']['task_id'],batch_list=spec['batch_list'])
    idx=out/'index';il=ledger(spec['index']['task_id']);expect={}
    if idx.is_dir():
        th,al,dirs,files=walk(idx)
        art=il['artifacts'];row=il['reservations']
        sm=load(idx/'scene_manifest.json') if (idx/'scene_manifest.json').is_file() else None
        if sm:
            for s in sm['scenes']:expect[tuple(key(s))]=s['sha256']
        emit('index',batch_id=bid,root=str(idx),tree_sha256=th,allocated=al,files={k:{x:v[x] for x in ('sha256','size','alloc','mtime_ns','ctime_ns')} for k,v in files.items()},dirs=dirs,
             ledger=il,committed_tree_match=bool(art) and art[0]['sha256']==th,committed_alloc_match=bool(art) and art[0]['actual_allocated_bytes']==al,
             scene_manifest_rows=len(sm['scenes']) if sm else None)
    else:emit('index',batch_id=bid,root=str(idx),exists=False,ledger=il)
    for pos,item in enumerate(spec['recordings']):
        root=out/'recordings'/('%06d'%pos);L=ledger(item['task_id'])
        sub=load(item['list']['path'])['rows'];assert sha(item['list']['path'])==item['list']['sha256']
        th,al,dirs,files=walk(root)
        man=load(root/'production_manifest.json');pub=man['published']
        with (root/'dataset_summary.pkl').open('rb') as f:smy=pickle.load(f)
        with (root/'dataset_mapping.pkl').open('rb') as f:mp=pickle.load(f)
        names=[x['export_name'] for x in pub]
        art=L['artifacts'][0] if len(L['artifacts'])==1 else None;res=L['reservations'][0] if len(L['reservations'])==1 else None
        scene_fail=0
        for r in pub:
            f=files.get('scenarios/'+r['export_name']);ok=f is not None and f['sha256']==r['sha256']
            ie=expect.get(tuple(key(r)))
            scene_fail+=not ok
            emit('scene',batch_id=bid,recording_ordinal=pos,recording_id=r['recording_id'],actual_anchor_timestamp_us=int(r['actual_anchor_timestamp_us']),
                 export_name=r['export_name'],scenario_id=r['scenario_id'],manifest_sha256=r['sha256'],index_manifest_sha256=ie,
                 actual_sha256=f['sha256'] if f else None,size=f['size'] if f else None,alloc=f['alloc'] if f else None,stable=f['stable'] if f else None,
                 pass_manifest=ok,pass_index=(ie==r['sha256']) if ie is not None else None)
        nonscene={k:v for k,v in files.items() if not k.startswith('scenarios/')}
        emit('recording',batch_id=bid,ordinal=pos,recording_id=item['recording_id'],task_id=item['task_id'],root=str(root),
             ledger=L,current_tree_sha256=th,current_allocated=al,
             committed_tree_sha256=art['sha256'] if art else None,committed_bytes=res['actual_written_bytes'] if res else None,
             tree_match=bool(art) and art['sha256']==th,alloc_match=bool(res) and res['actual_written_bytes']==al,
             alloc_decrease=(res['actual_written_bytes']-al) if res else None,
             scenes=len(pub),scene_files=sum(1 for k in files if k.startswith('scenarios/')),scene_sha_failures=scene_fail,
             identity_order_matches_sublist=[key(x) for x in pub]==[key(x) for x in sub],
             summary_mapping_order_ok=list(smy)==list(mp)==names,mapping_all_scenarios=all(mp[x]=='scenarios' for x in names),
             manifest_fields=sorted(man),dispatch_context=man.get('dispatch_context'),list_inputs=man.get('list_inputs'),
             nonscene_files=nonscene,dirs=dirs,unstable_files=[k for k,v in files.items() if not v['stable']],
             artifact=art,reservation=res)
        totals['recordings']+=1;totals['scenes']+=len(pub);totals['scene_mismatch']+=scene_fail
        totals['tree_mismatch']+=not(bool(art) and art['sha256']==th);totals['alloc_mismatch']+=not(bool(res) and res['actual_written_bytes']==al)
db.close()
RESULT={'totals':totals,'finished_ns':time.time_ns()}

PROD_AFTER=prod_summary()

print('__RESULT__'+json.dumps({'gpu':GPU,'prod_before':PROD_BEFORE,'prod_after':PROD_AFTER,'result':RESULT},default=str),flush=True)
