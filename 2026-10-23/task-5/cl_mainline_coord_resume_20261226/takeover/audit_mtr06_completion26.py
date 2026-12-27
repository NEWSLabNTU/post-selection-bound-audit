"""PC only, close first seed by original administrative material; no query or new experiment."""
from pathlib import Path
import re, json, hashlib, ast, datetime
root=Path(__file__).resolve().parents[2]
run=root/r'cl829_mtr_formal_training_entry\exec\cl1330_mt\run1_1226_pc'
def H(b):return hashlib.sha256(b).hexdigest()
def eq(name,a,b):
    print(name,'observed',a,'expected',b)
    if a!=b:raise ValueError(name)
def data(p,h):
    b=p.read_bytes()
    eq(str(p.relative_to(root)),H(b),h)
    return b
def split(p):return p.read_text(encoding='utf-8').splitlines()
d=root/r'cl_mainline_coord_resume_20261226\takeover\DISPATCH_MTR_WOMD_SINGLE06_20261226_r2.md'
order=data(d,'fbed8c453aa7704d7d8204250d61e199d454aa90b2d14fbcafd1e60e0a632f76').decode().splitlines()
receipt=data(root/r'cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_MTR_WOMD_SINGLE06_20261226_r2.txt','6d13337edbff15b9c8a6bbc0b1a19bd658226883413f19a45dd87b14e62133f2').decode().splitlines()
eq('06 order check',('draft sha256 after fill: '+H(d.read_bytes()) in receipt,receipt[-1]),(True,'RESULT: PASS'))
pins={}
for l in order:
    if ' | sha | ' in l or ' | exec | ' in l:
        k,_,a,h=l.split(' | ')
        p=root/a[3:]
        data(p,h)
        pins[k]=(p,h)
ev=data(run/'records'/'s06_provenance.txt','1ed0f7cc221a43d2e0db36629793caf79021c05439dae24fcc3814ac5d0d6c09').decode().splitlines()
base=set()
for line in ev:
    if re.match(r'^(?:premise|background|tool) ',line) and ' lines ' in line and re.fullmatch('[a-f0-9]{64}',line.split()[-1]):
        p=line.split(' lines ')[0].split()[-1]
        if p.startswith(str(run/'records')+'\\'):
            data(Path(p),line.split()[-1])
            base.add(Path(p).name)
eq('required local review evidence',set('s06seal.txt s06close.txt s06end_readback.txt compare12706.txt s06bind.txt s06z.txt'.split())<=base,True)
raw={}
stamps={}
expected=['C59','C03','C68','C75']+['C14']*5+['C11','C76']
for n,k in enumerate(expected,12705):
    p=root/'cl131_post_seed2_tools'/'phase_b'/'ssh_log'/(str(n)+'_10.4.42.241')
    one=[l for l in ev if l.startswith(str(n)+' '+k+' ')]
    eq('wire count '+str(n),len(one),1)
    m=json.loads((p/'meta.json').read_bytes())
    eq('metadata in original output',m,ast.literal_eval(one[0][one[0].index('{'):]))
    eq('original command',(m['n'],m['host'],m['rc'],m['request_sha256']),(n,'10.4.42.241',0,pins[k][1]))
    eq('request except Windows newline',(p/'request.txt').read_bytes().replace(b'\r\n',b'\n')==pins[k][0].read_bytes().replace(b'\r\n',b'\n'),True)
    raw[n]=data(p/'stdout.txt',m['stdout_sha256']).decode()
    eq('empty stderr',(H((p/'stderr.txt').read_bytes()),m['stderr_sha256']),(H(b''),H(b'')))
    stamps[n]=[datetime.datetime.fromisoformat(m[q]) for q in ('start','end')]
    eq('job order',stamps[n][0]<=stamps[n][1] and (n==12705 or stamps[n-1][1]<=stamps[n][0]),True)
    if 12710<=n<=12713:print('handoff seconds',n,(stamps[n][0]-stamps[n-1][1]).total_seconds())
for n in range(12709,12714):
    eq('same 06', 'step 20261006_01 started 2026-12-26T20:30:27+0800' in raw[n],True)
    eq('product seen '+str(n),any('F_product' in l.split('<-')[0].split('sealed:')[-1] for l in raw[n].splitlines() if 'sealed:' in l),n==12713)
eq('first seen',stamps[12713][1].isoformat(),'2026-12-26T21:15:18+08:00')
eq('interval after product',(stamps[12714][1]-stamps[12713][1]).total_seconds()<=1800,True)
s=raw[12714]
for line in ['seed 20261006: label opened 2026-12-26T20:32:27+0800;', 'seed 20261006: label files read; asked for again 0 times','gate passed", last "F ACCEPTED, C accepted"','EXIT rc 0 yes; gate passed yes; F ACCEPTED, C accepted yes; HANDED acceptance 0, judged none, open empty yes','no step is running; the joint step is not done']:
    eq(line,line in s,True)
sealed=next(l.split('sealed: ')[1].split(', ') for l in s.splitlines() if 'sealed: ' in l)
eq('also sealed',all(k in sealed for k in ('F_product','F_decision','F_gain','F_pick')),True)
eq('side issue','TELL THE OWNER' in s,False)
c=json.loads(raw[12715].splitlines()[-1])
eq('four checks',(c['seed'],c['opened'],c['read_again'],c['exit_rc'],c['points'],c['release']),('20261006',True,0,0,[True]*4,pins['C92'][1]))
a,b=(root/'cl250_womd_eval_ledger_forward'/'WOMD_EVAL_TRUTH_ACCESS_LOG.md').read_bytes().splitlines()[159:161]
x,y=json.loads(a),json.loads(b)
eq('startup',(x['kind'],x['release_sha256'],x['owner_ruling_sha256'],x['seeds']),('start',pins['C92'][1],pins['C16'][1],[20261006,20261007,20261008]))
eq('close joins',(y['kind'],y['seed'],y['exit_code'],y['label_openings'],y['read_again'],y['start_line_sha256'],y['access_record_sha256'],y['handed_sha256'],y['release_sha256'],y['close_receipt']),('end',20261006,0,1,0,H(a),c['access'],c['handed'],c['release'],12715))
print('06 complete',c['at'],y['time'],'orders',len(pins),'additional files',len(base),'admin only')
