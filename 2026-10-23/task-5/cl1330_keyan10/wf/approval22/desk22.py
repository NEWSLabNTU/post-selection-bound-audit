"""WF 7b desk cross-check. PC-only administrative receipts, no grant or archive access."""
import csv, hashlib, io, json, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
T = HERE.parents[2]
Q = T / 'wayformer_posttraining_ports/policy31/cl1206_7b'
PUB = T / 'cl1303_custody_local_only/WF241_CL1330/adm02'
LOG = T / 'cl131_post_seed2_tools/phase_b/ssh_log'
HASH = lambda b: hashlib.sha256(b).hexdigest()
HEX = lambda s: isinstance(s,str) and bool(re.fullmatch('[0-9a-f]{64}',s))
DUMP = lambda obj: (json.dumps(obj, sort_keys=True, separators=(',',':'), ensure_ascii=True, allow_nan=False)+'\n').encode()
def check(test):
    if not test: raise ValueError('WF 7b desk mismatch')
def raw(p, pin=None):
    check(p.is_file() and not p.is_symlink())
    b = p.read_bytes()
    if pin is not None: check(HEX(pin) and HASH(b)==pin)
    return b
def tsv(b):
    return list(csv.DictReader(io.StringIO(b.decode('utf8')), delimiter='\t'))
def frames(n, pin, names):
    path = LOG / (str(n)+'_10.4.42.241')
    meta = json.loads(raw(path/'meta.json'))
    check(meta['n']==n and meta['host']=='10.4.42.241' and meta['rc']==0 and meta['stdout_sha256']==pin)
    check(not raw(path/'stderr.txt',meta['stderr_sha256']))
    stream=io.BytesIO(raw(path/'stdout.txt',pin))
    parts={}
    while True:
        line=stream.readline(256)
        if line==b'WF241 END\n': break
        label,k,size,digest=line.decode('ascii').rstrip('\n').split(' ')
        check(label=='WF241' and k in names and k not in parts and 0<int(size)<=65536)
        b=stream.read(int(size))
        check(len(b)==int(size) and HASH(b)==digest)
        parts[k]=b
    check(set(parts)==set(names) and not stream.read(1))
    return parts

def lock_rows():
    pin='f79d7cec9c1dfb75dc7f6609bb3a11c1ebc9450c4f0ae3cc278966a8cd186499'
    binds=tsv(raw(Q/'cl1330/split/bindings.tsv',pin))
    check(len(binds)==48)
    def ref(n):
        row=binds[n-1]
        return raw(T/row['t5_relative'],row['sha256'])
    # Inputs are the existing local review index, public terminal records and administrative evidence.
    for i in range(1,49): ref(i)
    index=T/'cl997_heldout7b_approval_package/LOCK_INDEX_ITEM05_FROM_CLONE.txt'
    index_sha='d13c8a3a098fb50cdbec3d14f825674bf8baa27a8656b3ce8cae8427bd15e495'
    lines=raw(index,index_sha).decode('utf8').splitlines()
    versions=[]
    for i,ln in [(6,14),(9,33),(11,45),(12,47),(14,56)]:
        h=HASH(ref(i))
        check(lines[ln-1].startswith(h+'  '))
        header=next(l for l in reversed(lines[:ln]) if l.startswith('== n='))
        _,_,commit,stamp=header.split()
        check(re.fullmatch('[a-f0-9]{40}',commit) and stamp[:10]<='2026-11-30')
        versions.append(dict(row=i,sha256=h,index_line=ln,commit=commit,committed_at=stamp))
    ck=json.loads(ref(45))
    last=json.loads(ref(46))
    check(ck['terminal08']['sha256']==HASH(ref(46)) and set(ck['checkpoints'])=={'20261006','20261007'})
    check(last['completed_epochs']==150 and last['terminal_state']=='finished' and int(last['seed'])==20261008)
    models={**ck['checkpoints'],'20261008':last}
    check(all(m['epoch']==150 and HEX(m['sha256']) for m in models.values()))
    # The independent index commits the plan, not the checkpoint files.
    review=tsv(raw(Q/'cl1330/cuda_review/REVIEW.tsv','3b06d5441f3112e182a81d92be3f8f06d164e9a53e352e8845a29f0e94f693b0'))
    check(len(review)==3)
    logpins=[(10266,'4bd6111d5a8b390e343114d1535da267dd6d3425379a73578269aa756faa2cdc',
             10267,'fba4a7ac9b02d0b8f8073a63d547d24416a3e1fdc56fdec941fdd412934d92e2'),
             (10272,'ccb888117186de7e2424e2f1ed5d4d12df675e8b41958ac02c053a1fb5f0fe51',
             10273,'202bbe4c7823752f92c48173e44452b4d3d0abd6d906284a6082a8a1861023dd'),
             (10277,'469139ec71d8c49e7f726993ffc21ed631566895f8ba70d26271621e769b0036',
             10278,'23893315cd16203b997daba4b4ed4bcb1374998445efdc28b5b66610b03278ad')]
    fits=[]
    previous=None
    for j,(n,x,m,y) in enumerate(logpins):
        s=20261006+j
        a=f'wf{s}_a01'
        p=PUB/a
        check(ref(21+j*2).decode().split()==[a,'SUCCESS_LOCKED'])
        launch,accounted,closure=ref(22+j*2).decode().split()
        check((launch,accounted)==(a,'ACCOUNTED_DECLARATION_ONLY'))
        closed=json.loads(raw(p/'closed',closure))
        check((closed['seed'],closed['attempt'],closed['previous'],closed['status'])==(s,a,previous,accounted))
        parts=frames(n,x,{'first','public'})
        parts.update(frames(m,y,{'intent','child','terminal','consume','admin','done','room'}))
        dig={k:HASH(b) for k,b in parts.items()}
        for k in parts: check(raw(p/k)==parts[k])
        first,pub,term,admin,done=(json.loads(parts[k]) for k in ['first','public','terminal','admin','done'])
        for k in ['public','terminal','admin']: check(closed[k+'_sha']==dig[k])
        for k in ['public','terminal','admin','intent','child','first','consume']: check(done[k+'_sha']==dig[k])
        check(all(o['attempt']==a for o in [first,term,admin,done]))
        check(all(o['seed']==s for o in [first,admin,done]))
        check(first['public_sha']==dig['public'] and json.loads(raw(p/'lock'))==['SUCCESS_LOCKED',a,dig['public']])
        check(term['archive_declaration']=='DECLARED' and term['state']=='EXIT_ZERO' and term['wait_status']==term['exit_code']==0)
        check(term['ticket_sha']==closed['ticket_sha'] and term['child_record_sha']==dig['child'])
        check(admin['event']=='DEV_READ_RESERVED' and admin['status']=='MATCHED')
        check(pub['schema']=='cl449-blindfit-receipt-v1' and pub['entry_version']=='cl1025-wf-blindfit-1.0')
        check(pub['launch_id']==a and pub['system']==s and pub['status']=='SUCCESS' and pub['nonfinite_flag']==pub['exit_status']==0)
        row=review[j]
        check(row['seed']==str(s) and row['attempt']==a and row['binding_sha256']==pub['binding_sha256']==admin['binding_sha256'])
        check(row['manifest_sha256']==pub['code_manifest_sha256'] and HEX(pub['handoff_sha256']))
        fits.append(dict(system=s,launch_id=a,receipt=dig['public'],binding=pub['binding_sha256'],
                    manifest=pub['code_manifest_sha256'],handoff=pub['handoff_sha256'],
                    first=dig['first'],terminal=dig['terminal'],closed=closure,previous=previous,
                    first_log=[n,x],exit_log=[m,y],receipt_utc=pub['receipt_utc'],evidence=accounted,
                    checkpoint_epoch=150,checkpoint=models[str(s)]['sha256']))
        previous=closure
    return dict(desk_only=True,approval=False,archive_attested_independently=False,
                review_index=pin,plan_index=index_sha,versions=versions,systems=fits)

if __name__=='__main__':
    result=lock_rows()
    b=DUMP(result)
    print('48 bindings, 5 plan pins, 3 terminal chains, 6 original logs verified',HASH(b))
    if sys.argv[1:]==['--snapshot']:
        with (HERE/'desk22.json').open('xb') as f:check(f.write(b)==len(b))
    else:check(not sys.argv[1:])
