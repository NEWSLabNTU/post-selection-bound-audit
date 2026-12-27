from pathlib import Path
import csv,json,datetime,hashlib,re,sys,shutil
import relay as a
import copier as c
o=a.o
r=a.r
rec=o/'records'
spec=a.spec
def read(p):return p.read_text('utf-8-sig').splitlines()
def dt(v):return datetime.datetime.fromisoformat(v)
def check(k,a,b):
    print(k,'observed',a,'expected',b,flush=True)
    if a!=b:raise ValueError(k)
def tab(name,rows):
    with (o/name).open('x',encoding='utf8',newline='') as f:
        w=csv.DictWriter(f,list(rows[0]),delimiter='\t',lineterminator='\n')
        w.writeheader();w.writerows(rows)
    print(name,'rows',len(rows),'SHA256',c.sha(o/name))
check('route','ROUTE_B' in read(rec/'route_once.txt'),True)
check('NAS key verdict','KEY_EXIT 255' in read(rec/'route_once.txt'),True)
lines=read(rec/'final_log.txt')
check('exit','EXIT 0' in lines,True)
check('export completion',sum(x.endswith('EXPORT_PASS '+c.sha(o/'VERIFIED.json')) for x in lines),1)
check('negative cases',sum(' NEGATIVE T-' in x for x in lines),5)
check('packed','PACK_PASS' in read(rec/'pack03.txt'),True)
pins=list(csv.DictReader((o.parent/'cl1118_inputs/FACTS.tsv').open(),delimiter='\t'))
pinf={int(x['seed']):x for x in pins}
check('packets',len(spec),3)
details=[]
rs=[]
for obj in spec:
    seed=obj['seed']
    f=pinf[seed]
    path=obj['manifest']
    raw,_,_=a.validate(r/(path+'.0.wire'),path+'.0',obj['manifest_bytes'])
    check('manifest',c.H(raw),obj['manifest_sha256'])
    out=o/path
    if out.exists():check('local manifest',c.sha(out),obj['manifest_sha256'])
    else:
        with out.open('xb') as h:h.write(raw)
    info=json.loads(raw)
    check('file',info['sha256'],obj['sha256'])
    check('rows',[info[x] for x in ['rows','row_bytes','bytes','verified_windows']],[3299254,2933,9676711982,5858])
    check('facts',info['source']==f,True)
    for k in ['source_before','source_after']:check(k,info[k],[int(f['size']),f['sha256'],f['receipt_sha256']])
    check('receipt',c.H(info['origin_receipt_utf8'].encode()),f['receipt_sha256'])
    check('readback',c.H(info['origin_readback_utf8'].encode()),f['readback_sha256'])
    for script,digest in info['scripts'].items():
        check(script,c.sha(o/script if script!='FACTS.tsv' else o.parent/'cl1118_inputs/FACTS.tsv'),digest)
    index=o.parent.parent/'post_checkpoint_executor/work/final_evidence_r4/native/windows.jsonl'
    check('table',c.sha(index),f['index_sha256'])
    rows=[json.loads(line) for line in index.read_bytes().splitlines()]
    start=0
    for w,j in zip(rows,info['windows']):
        assert (w['window_id'],w['actions'],start)==(j['window_id'],j['rows'],j['first'])
        assert all(re.fullmatch('[0-9a-f]{64}',j[k]) for k in ['key_sha256','stream_sha256'])
        start+=w['actions']
    check('final offset',start,3299254)
    details.append(dict(seed=seed,export_start=info['start'],export_end=info['end'],export_s=int((dt(info['end'])-dt(info['start'])).total_seconds()),free_before=info['before_free'],free_after=info['after_free'],original_db=f['database'],db_sha256=f['sha256'],receipt_sha256=f['receipt_sha256'],windows=info['verified_windows'],rows=start,row_bytes=2933,file=obj['file'],bytes=obj['bytes'],sha256=obj['sha256'],manifest=path,manifest_bytes=obj['manifest_bytes'],manifest_sha256=obj['manifest_sha256']))
if sys.argv[1]=='metadata':
    tab('EXPORT.tsv',details)
    print('RESULT: PASS')
    sys.exit()
land=read(rec/'landed.txt')
i=land.index('{')
j=land.index('}')
raw=('\n'.join(land[i:j+1])+'\n').encode()
check('LANDED',json.loads(raw)==dict(files=spec,verified=True,model='ndpnet'),True)
check('marker SHA',c.H(raw),next(x.split()[0] for x in land if x.endswith('  LANDED_CL1169.json')))
with (o/'LANDED_CL1169.json').open('xb') as out:out.write(raw)
proofs=[json.loads(line) for line in land if line.startswith('{"file":')]
check('verified receipts',len(proofs),6)
for name,n,h in a.entries(spec):
    p,=[x for x in proofs if x['file']==name]
    check('arrival '+name,(p['bytes'],p['observed'],p['expected']),(n,h,h))
    local=json.loads((r/(name+'.verified.json')).read_bytes())
    check('PC '+name,(local['bytes'],local['sha256']),(n,h))
    ticket=[]
    for idx in range((n+a.B-1)//a.B):
        chunk=json.loads((r/(name+'.'+str(idx)+'.json')).read_bytes())
        assert chunk['part']==idx and chunk['name']==name and chunk['down']['rc']==chunk['up']['rc']==0
        assert chunk['down']['stdout_sha256']==chunk['up']['request_sha256']==chunk['wire_sha256']
        assert min(chunk['pc_free_before'],chunk['pc_free_after'])>=60000000000
        assert min(chunk['remote_free_before'],chunk['remote_free_after'])>=460000000000
        rs.append(dict(name=name,idx=idx,length=chunk['length'],raw_sha256=chunk['sha256'],compressed_sha256=chunk['compressed_sha256'],wire_sha256=chunk['wire_sha256'],wire_bytes=chunk['wire_bytes'],ssh_down=chunk['down']['n'],ssh_up=chunk['up']['n'],download_start=chunk['down']['start'],upload_end=chunk['up']['end'],download_seconds=chunk['down']['seconds'],upload_seconds=chunk['up']['seconds'],pc_before=chunk['pc_free_before'],pc_after=chunk['pc_free_after'],target_before=chunk['remote_free_before'],target_after=chunk['remote_free_after']))
        ticket.append(chunk)
    check('chunks '+name,sum(x['length'] for x in ticket),n)
    p.update(chunk_count=len(ticket),pc_first_bytes_free=ticket[0]['pc_free_before'],pc_last_bytes_free=ticket[-1]['pc_free_after'],pc_min_free=min(x['pc_free_before'] for x in ticket),download_start=ticket[0]['down']['start'],upload_end=ticket[-1]['up']['end'],wire_bytes=sum(x['wire_bytes'] for x in ticket),down_seconds=sum(x['down']['seconds'] for x in ticket),up_seconds=sum(x['up']['seconds'] for x in ticket))
    if name.endswith('.bin'):
        t=name.split('.')[0][-2:]
        clean=json.loads((rec/('cleanup_'+t+'_a.json')).read_bytes())
        check('cleanup identity',clean['sha256'],h)
        pending=[x['path'] for x in clean['items'] if Path(x['path']).exists()]
        print('CLEAN_REPORT',t,'planned',len(clean['items']),'retained',pending,'released logical storage bytes',sum(x['size'] for x in clean['items'] if x['kind']!='wire' and x['path'] not in pending))
tab('TRANSPORT.tsv',rs)
tab('ARRIVAL.tsv',proofs)
for leg in ['down','up']:
    print('METRIC',leg,'raw_bytes',sum(p['bytes'] for p in proofs),'active_success_s',sum(p[leg+'_seconds'] for p in proofs),'logical_MBps',sum(p['bytes'] for p in proofs)/1e6/sum(p[leg+'_seconds'] for p in proofs))
print('CALL_SPAN',min(p['download_start'] for p in proofs),max(p['upload_end'] for p in proofs),(max(dt(p['upload_end']) for p in proofs)-min(dt(p['download_start']) for p in proofs)).total_seconds())
print('FREE min checked before transfer D',min(x['pc_before'] for x in rs),'home',min(x['target_before'] for x in rs),'D now',shutil.disk_usage(o).free,'C now',shutil.disk_usage('C:/').free)
print('actual transferred coded body per direction',sum(x['wire_bytes'] for x in rs))
print('RESULT: PASS')
