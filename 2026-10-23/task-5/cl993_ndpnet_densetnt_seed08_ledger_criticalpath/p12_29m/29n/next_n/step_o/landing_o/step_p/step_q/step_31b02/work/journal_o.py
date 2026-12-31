"""Full original wrapper journal reconciliation. Private bytes in memory only.
No launch function. Does not accept grants or publish metadata."""
import json,hashlib,math,re,datetime
from pathlib import Path
D=Path(__file__).resolve().parent
PIN='ba5f01cb9aca4b5ddd9434d05628925f254aa040008f4db5dad2d867342f7b5b'
BASE='a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2'
DOMAIN='P12_DT_31B_AUDIT02'
HOST='10.4.42.241'
LABELS={'total','read','project-and-draw'}|{w+'/'+step for w in ('AB','none','A','B')
    for step in ('generate','fit-combine','fixed','profile')}
FILES={'request.txt','meta.json','stdout.txt','stderr.txt'}
def need(ok,key):
    if not ok:raise ValueError(key)
def sha(b):
    return hashlib.sha256(b).hexdigest()
def wire(x):
    return json.dumps(x,sort_keys=True,allow_nan=False,separators=(',',':')).encode('ascii')
def win(b):
    return b.replace(b'\n',b'\r\n')
def digest(s):
    return type(s) is str and s!='0'*64 and re.fullmatch('[0-9a-f]{64}',s)
def serial(n):
    need(type(n) is int and n in (1,2),'slot')
    return '%04d_%s'%(n,HOST)
def key(n,attempt,purpose):
    serial(n)
    need(purpose==('software','control-supervise')[n-1] and type(attempt) is str
         and re.fullmatch('[A-Za-z0-9_.-]{1,96}',attempt) and attempt not in ('.','..'),'role')
    return dict(cell='DenseTNT',purpose=purpose,attempt=attempt,domain=DOMAIN,sequence=n)
def logs(data,index,requests,outer):
    # data is a list of the four raw files per call, in exact original instance order.
    need(type(outer) is int and outer==0,'outer-exit')
    need(type(data) is list and type(requests) is list and 1<=len(data)==len(requests)<=2,'prefix')
    expected=bytearray()
    receipts=[]
    for n,(group,request) in enumerate(zip(data,requests,strict=True),1):
        need(type(group) is dict and set(group)==FILES and all(type(x) is bytes for x in group.values()),'streams')
        need(type(request) is bytes and request.isascii() and b'\r' not in request and
             group['request.txt']==win(request),'request')
        need((sha(request)==PIN)==(n==1),'sequence')
        m=json.loads(group['meta.json'])
        need(type(m) is dict and set(m)==set('n host start end rc request_sha256 stdout_sha256 stderr_sha256'.split())
             and win(json.dumps(m,indent=1).encode())==group['meta.json'],'metadata')
        expected.extend(win((json.dumps(m)+'\n').encode()))
        need(type(m['n']) is int and m['n']==n and m['host']==HOST and m['request_sha256']==sha(request),'number')
        a,b=[datetime.datetime.fromisoformat(m[k]) for k in ('start','end')]
        need(a.tzinfo and b.tzinfo and a<=b,'clock')
        need(m['stdout_sha256']==sha(group['stdout.txt']) and m['stderr_sha256']==sha(group['stderr.txt']),'stream-pin')
        need(type(m['rc']) is int and m['rc']==0,'inner-exit')
        need(group['stderr.txt']==b'','stderr-review')
        receipts.append(dict(number=n,exit=m['rc'],start=m['start'],end=m['end'],fields={k:sha(group[k]) for k in FILES}))
    need(type(index) is bytes and index==bytes(expected),'index')
    return receipts
def software(out):
    src=b''
    for k,h in (('tree_o.py','bc3bc30f2f4ff3070d2b170ccf543c0b007087cc2991e8985f58897bf10e112d'),
                ('control_o.py.in','8a8ce704e0e045c36d484c9c73c8e6b8054a77ee017fe72b2d41361076269415')):
        b=(D/k).read_bytes()
        need(sha(b)==h,'verifier')
        src+=b+b'\n'
    g={'__name__':'receipt_validation'}
    exec(compile(src,'<verified-receipt-check>','exec'),g)
    return g['proof'](out,sha(out))
def stages(out):
    a=json.loads(out)
    need(type(a) is dict and wire(a)+b'\n'==out and set(a)==set(
        'terminal worker_exit stages sample_misses unmeasured failed_stages'.split()),'projection')
    need(a['terminal']=='ok' and all(type(a[k]) is int and a[k]==0 for k in ('worker_exit','sample_misses'))
         and a['unmeasured']==[] and a['failed_stages']==[] and type(a['stages']) is dict and set(a['stages'])==LABELS,'worker')
    for v in a['stages'].values():
        need(type(v) is dict and set(v)=={'seconds','tree_peak_rss_bytes','status','misses'} and
             v['status']=='ok' and type(v['misses']) is int and v['misses']==0 and
             type(v['seconds']) in (int,float) and math.isfinite(v['seconds']) and v['seconds']>=0 and
             type(v['tree_peak_rss_bytes']) is int and v['tree_peak_rss_bytes']>0,'row')
    return a
def reconcile(groups,index,requests,outer):
    evidence=logs(groups,index,requests,outer)
    software(groups[0]['stdout.txt'])
    if len(groups)==2:stages(groups[1]['stdout.txt'])
    # Not operational acceptance. Actual limits and the common grant remain independently checked.
    return evidence
