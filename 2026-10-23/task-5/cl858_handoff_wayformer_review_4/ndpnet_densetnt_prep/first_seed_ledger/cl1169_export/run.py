from pathlib import Path
import csv,hashlib,sqlite3,datetime,sys,shutil,io,os,json,struct,time
import emit,independent
W=Path('/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203')
X=W/'cl1169_recv_export'
M=X/'code'
def now():return datetime.datetime.now().astimezone().isoformat(timespec='seconds')
def log(*a):print(now(),*a,flush=True)
def H(b):return hashlib.sha256(b).hexdigest()
def sha(p):
    h=hashlib.sha256()
    with p.open('rb') as stream:
        for block in iter(lambda:stream.read(8388608),b''):h.update(block)
    return h.hexdigest()
def write(p,data):
    with p.open('xb') as out:out.write(data)
def save(p,obj):write(p,(json.dumps(obj,sort_keys=True,indent=1)+'\n').encode())
def space():
    avail=shutil.disk_usage(X).free
    log('FREE_243',avail,'expected >=',100000000000)
    assert avail>=100000000000,'DISK_STOP'
    return avail
def check(p,actual,expected):
    log(p,'observed',actual,'expected',expected)
    assert actual==expected,p
def pins(f,stage):
    db=Path(f['database'])
    p=Path(f['receipt'])
    log(stage,'HASH_BEGIN',db)
    assert db.resolve()==db and p.resolve()==p
    check('sidecars',[x for x in ('-wal','-shm','-journal') if os.path.lexists(str(db)+x)],[])
    state=[db.stat().st_size,sha(db),sha(p)]
    check(stage,state,[int(f['size']),f['sha256'],f['receipt_sha256']])
    return state
def connect(f):
    p=Path(f['database'])
    db=sqlite3.connect(p.as_uri()+'?mode=ro&immutable=1',uri=True)
    db.execute('PRAGMA query_only=ON')
    db.execute('PRAGMA temp_store=MEMORY')
    db.execute('PRAGMA cache_size=-131072')
    return db
def bad(name,fn,expected):
    try:fn()
    except AssertionError as e:
        assert expected in str(e),(expected,str(e))
        log('NEGATIVE',name,'observed rejected',e,'expected',expected)
    else:raise RuntimeError('negative accepted: '+name)
def trial(f,w,actions,receipt):
    small=w[:1]
    db=connect(f)
    a=io.BytesIO()
    idx,h=emit.write(db,small,a,actions,receipt['seed'],receipt['checkpoint_sha256'],log)
    db.close()
    db=connect(f)
    refs=independent.from_source(db,small,receipt,log)
    first=db.execute("SELECT xy60 FROM predictions WHERE window_id=? AND action='S0'",(w[0]['window_id'],)).fetchone()[0]
    db.close()
    def test(data):return independent.read_file(io.BytesIO(data),refs,idx,w[0]['actions'])
    val=a.getvalue()
    check('TRIAL_POSITIVE',test(val),h)
    bad('T-1',lambda:test(val[:-2933]),'SHORT')
    bad('T-2',lambda:test(val[:5]+first[:2880]+val[2885:]),'SLICE')
    bad('T-3',lambda:test(val[2933:5866]+val[:2933]+val[5866:]),'ORDER')
    tmp=bytearray(val)
    for offset in range(5,2885,8):
        x=struct.unpack_from('<d',val,offset)[0]
        tmp[offset:offset+8]=struct.pack('<d',struct.unpack('<f',struct.pack('<f',x))[0])
        if tmp!=val:break
    bad('T-4',lambda:test(tmp),'SLICE')
    bad('T-5',lambda:check('trial source SHA',f['sha256'],'0'*64),'trial source SHA')
    write(X/'trial06.bin',val)
    check('trial disk',sha(X/'trial06.bin'),h)
    log('TRIAL_PASS',len(val),len(refs),w[0]['actions'])

def main():
    assert __debug__ and os.nice(0)==19 and Path.cwd()==X
    check('config',sha(M/'FACTS.tsv'),'88cd925ccdd2c589bc7f17886fb1e9f2d3c141fcd29f6f3d66820cc6f5d7b579')
    facts=list(csv.DictReader((M/'FACTS.tsv').open(),delimiter='\t'))
    assert [f['seed'] for f in facts]==['20261006','20261007','20261008']
    code=W/'entry/shared_actions.py'
    check('generator',sha(code),facts[0]['actions_sha256'])
    sys.path.insert(0,str(code.parent))
    from shared_actions import actions
    scripts={p:sha(M/p) for p in ('run.py','emit.py','independent.py','FACTS.tsv')}
    log('SCRIPTS',scripts)
    all_files=[]
    for f in facts:
        seed=int(f['seed'])
        base='ndpnet_'+str(seed)
        start=now()
        log('BEGIN',seed)
        pre=pins(f,'BEFORE')
        r=Path(f['receipt']).read_bytes()
        receipt=json.loads(r)
        check('original receipt',[receipt[k] for k in ('prediction_sha256','model','seed','checkpoint_sha256','rehearsal','predictions','sqlite_bytes')],[f['sha256'],'ndpnet',seed,f['checkpoint_sha256'],False,3299254,28961202176])
        ix=Path(f['index'])
        check('windows',sha(ix),f['index_sha256'])
        check('generator',sha(code),f['actions_sha256'])
        sign=Path(f['log']).read_bytes().splitlines(keepends=True)[int(f['readback_line'])-1]
        check('signoff',H(sign),f['readback_sha256'])
        assert json.loads(sign)['sqlite_sha256']==pre[1] and json.loads(sign)['result']=='PASS'
        windows=[json.loads(x) for x in ix.read_bytes().splitlines()]
        assert len(windows)==len({w['window_id'] for w in windows})==5858 and sum(w['actions'] for w in windows)==3299254
        if seed==20261006:
            space()
            trial(f,windows,actions,receipt)
        free0=space()
        path=X/(base+'.bin')
        db=connect(f)
        assert {k:json.loads(v) for k,v in db.execute('SELECT key,value FROM metadata')}=={k:v for k,v in receipt.items() if k not in ['predictions','sqlite_bytes','prediction_sha256']}
        with path.open('xb',buffering=4194304) as output:
            idx,writer=emit.write(db,windows,output,actions,seed,receipt['checkpoint_sha256'],log)
            output.flush()
            os.fsync(output.fileno())
        db.close()
        check('derived bytes',path.stat().st_size,9676711982)
        db=connect(f)
        refs=independent.from_source(db,windows,receipt,log)
        db.close()
        with path.open('rb') as inp: full=independent.read_file(inp,refs,idx,3299254)
        check('independent stream',full,writer)
        post=pins(f,'AFTER')
        free1=space()
        records=[dict(window_id=u,first=q,rows=n,key_sha256=k,stream_sha256=v) for u,q,n,k,v in refs]
        manifest=dict(file=path.name,bytes=path.stat().st_size,sha256=full,model='ndpnet',seed=seed,rows=3299254,row_bytes=2933,
            layout='no header/padding, LE uint32 global zero-based ordinal, uint8 native top_index, LE float64 xy60[:,0:30,:] C order then LE float64 scores[6] unchanged',
            key_encoding='Within each window concatenate ASCII json.dumps([ordinal,model,seed,checkpoint_sha256,window_id,sdc_id,anchor,action,consumed_ids_array,outgoing,incoming],separators=(",",":")) + LF in generator order. Nulls are JSON null.',
            windows=records,source=f,source_before=pre,source_after=post,scripts=scripts,
            origin_receipt_utf8=r.decode(),origin_readback_utf8=sign.decode(),generator=str(code),
            start=start,end=now(),before_free=free0,after_free=free1,verified_windows=len(records),status='PASS')
        meta=X/(base+'.manifest.json')
        save(meta,manifest)
        pack=dict(file=path.name,bytes=path.stat().st_size,sha256=full,manifest=meta.name,manifest_bytes=meta.stat().st_size,manifest_sha256=sha(meta),seed=seed)
        log('SEED_PASS',json.dumps(pack))
        all_files.append(pack)
    save(X/'VERIFIED.json',all_files)
    log('EXPORT_PASS',sha(X/'VERIFIED.json'))
if __name__=='__main__':main()
