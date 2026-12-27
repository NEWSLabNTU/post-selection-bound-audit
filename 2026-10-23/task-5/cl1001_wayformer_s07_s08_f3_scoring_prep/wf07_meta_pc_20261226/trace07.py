"""Offline administrative provenance only. No candidate imports or external lookups."""
import hashlib, json, re
from pathlib import Path

W = Path(__file__).resolve().parent
T = W.parent
R = T / 'records'
out = W / 'records'
out.mkdir(exist_ok=False)
def sha(b):
    return hashlib.sha256(b).hexdigest()
def required(label, got, want):
    ok = got == want
    print(label, 'observed', got, 'expected', want, 'MATCH' if ok else 'STOP', flush=True)
    if not ok:
        raise ValueError(label)
def raw(p):
    if p.resolve() != p or T not in p.parents or not p.is_file():
        raise ValueError(p.name)
    return p.read_bytes()
def rel(p):
    return p.relative_to(T).as_posix()
def lineof(lines, needle):
    return [i for i,v in enumerate(lines,1) if needle in v]
def admin(p):
    data=raw(p)
    sources[p]=sha(data)
    return data.decode('utf-16' if data.startswith((b'\xff\xfe',b'\xfe\xff')) else 'utf-8-sig').splitlines()
def witness(p,i,text):
    row=f'{rel(p)}:{i} {text}'
    print(row, file=log)
sources={}
expected=['5126b09f03afed51185601b46a6f1f4ee342035dda17404a9ddceae70cb8b583',
          'abf339fceaea350d20176d0078689965a7134e6628802542c6b5bf84cce6ec5d']
path='/mnt/evo/thsxw/unitraj_av2_v1/data/dev_cl447_wayformer/real/h5/dev-v1-wayformer-full/0.h5'
digest='b31ee1e9dee5d99e2ae2b26febfb26fe03c0e7fb32c0cc079f8fa658725b8560'
rx=re.compile(r'(?i)\b(?:st_)?mtime(?:_ns)?\b|\bst_size\b|\bh5[_ .-]?(?:size|bytes|stat|mtime)|\b(?:bytes|size|mtime)[_-]?h5|\b0\.h5\b|\bH5\s+/mnt/|%[yYs]\b.*h5|(?:修改时|字节数).*H5|H5.*(?:修改时|字节数)|\b63(?:6[678]|9[123])\b|prelaunch_s07_241')
with (out/'evidence.txt').open('x',encoding='utf8',newline='\n') as log:
    for i,(stage,purpose,check) in enumerate([('f3','minimum_usability_gate','access_h5_digest'),('score','scoring','access_opened_usable')]):
        p=R/f'RECONCILE_REAL_{stage.upper()}_S07_OUTPUT_01.txt'
        lines=admin(p)
        required('C'+str(48+i),sources[p],expected[i])
        events=json.loads(lines[0].removeprefix('EVENTS '))
        required(stage+' transaction',[(v['number'],v['event'],v['purpose'],v['split']) for v in events],
                 [(73+i,event,purpose,'dev') for event in ('reserved_before_open','closed')])
        witness(p,1,[v['timestamp'] for v in events])
        for literal in ('CHECK '+check+' PASS','CHECK closed_after_reservation PASS'):
            required(literal,lines.count(literal),1)
            witness(p,lines.index(literal)+1,literal)
        folder=R/f'real_{stage}_s07_01'
        req=folder/'request.json'
        fields=folder/'release_fields.json'
        a,b=admin(req),admin(fields)
        request,release=json.loads('\n'.join(a)),json.loads('\n'.join(b))
        required(stage+' request',sources[req],release['request']['sha256'])
        required(stage+' purpose',release['purpose'],purpose)
        required(stage+' formal',request['formal']['sha256'],events[0]['formal_sha256'])
        required(stage+' H5 path',request['h5_path'],path)
        required(stage+' H5 sha',request['h5_sha256'],digest)
        for literal in (path,digest):
            witness(req,lineof(a,literal),literal)
        witness(fields,lineof(b,sources[req]),sources[req])
        for src,rows in [(req,a),(fields,b),(p,lines)]:
            for n,txt in enumerate(rows,1):
                if re.search(r'(?i)bytes|mtime|\bsize\b|st_size',txt):
                    witness(src,n,'metadata field reference '+txt[:100])
        sh=folder/'prelaunch_s07_241.sh'
        sl=admin(sh)
        stat=[n for n,t in enumerate(sl,1) if re.search(r'\bstat\b|\b0\.h5\b|mtime|st_size',t)]
        witness(sh,'1-'+str(len(sl)),f'H5/stat references {stat}')
        for n in stat:
            witness(sh,n,sl[n-1])
    # Only public texts, source, and enumerated admin records. No descent into any artifacts.
    scan=[*T.glob('*.md'),*T.glob('CLAIMS_*.txt'),*(T/'exec').glob('*.py'),
          *(T/'p5_s07').glob('*.md'),*(T/'p5_s07').glob('CLAIMS_*.txt')]
    scan += [R/name for name in (
        'DELIVERY_LOCK_SHA_CLAIMS_DRAFT.txt','GEN_REAL_SCORE_S07_OUTPUT_01.txt',
        'RELEASE_2_3_COLLECTION_NOTE_01.txt','NETWORK_DROP_6440_NOTE_01.txt',
        'step1_241.sh','MAKE_P5_REQUESTS_s07_OUTPUT.txt',
        'PROGRESS_CL1001_EXECUTOR_20261207_1050.md','STATUS_INTERVAL_SLIP_02.txt','STATUS_INTERVAL_SLIP_03.txt')]
    skip=re.compile(r'(?i)(?:_S08(?:_|\.)|_s08_)')
    for p in sorted(set(scan)):
        if skip.search(p.name) and 'S07' not in p.name:
            continue
        lines=admin(p)
        for n,t in enumerate(lines,1):
            hit=rx.search(t)
            if hit:
                witness(p,n,'metadata locator '+hit.group(0)[:60])
            if re.match(r'^H5\s+'+re.escape(path)+r'\s+\d+\s+-?\d+\s*$',t):
                witness(p,n,'STAT OUTPUT '+t)
            if p.name in ('reconcile_real_score.py','reconcile_real_f3.py') and 'h5_sha256' in t:
                witness(p,n,t.strip())
    print('named administrative and public files',len(sources))
with (out/'sources.tsv').open('x',encoding='utf8',newline='\n') as f:
    for p,h in sources.items():
        print(rel(p),h,sep='\t',file=f)
with (out/'scope.txt').open('x',encoding='utf8',newline='\n') as f:
    for folder in (T,R,T/'exec',T/'p5_s07',R/'real_f3_s07_01',R/'real_score_s07_01'):
        names=sorted(p.name for p in folder.iterdir() if re.search(r'(?i)prelaunch|stat[_\.]|h5[_\.]|mtime|6368|6393',p.name))
        print(rel(folder),'direct names matching prelaunch/stat/H5/mtime/6368/6393',names,file=f)
print('script',sha(Path(__file__).read_bytes()))
