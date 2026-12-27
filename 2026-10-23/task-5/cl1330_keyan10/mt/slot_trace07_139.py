"""PC-side formatter for the one 07 diagnostic after the real 08 return.
No SSH, model, waiting loop or job submission. Use only at the actual handover.
The coordinator supplies the independent review, receipt hashes, and any growth
still outside the live measurements, after checking other work and throughput.
"""
from datetime import datetime
from pathlib import Path
import hashlib, json, math, os, re, sys, time

HERE = Path(__file__).resolve().parent
MT = HERE.parents[1] / 'cl829_mtr_formal_training_entry/exec/cl1330_mt'
ORIGIN = MT / 'link08prod'
BUNDLE = MT / 'trace139r1'
SAMPLE = '6210857aa18ffef9b71a87e8d1bb4872b9e9871601abd7058bd9b7f134cf3d62'
ISSUE = '8cf7b14a80564bf96f09443c68cb69ee30629acb707691d7be18f4d6edc3d463'
START = '4dbec96c9242c625f652c0002c60dd5d6c5bc5b371f27e04dbaccc48c1f24f27'
RESOURCE = '27257236365373bd58a5631eafe9a40346ba007d6522f88d341a067ede8bd62d'
GPU = 'GPU-e60def5c-10c0-7af4-fe88-85515bcea7f6'
NS = 10**9
RAM = 16 << 30
MIB = 12288
DURATION = 600 * NS
WINDOW = 2400 * NS

def need(ok, reason):
    if not ok:
        raise ValueError(reason)

def sha(data):
    return hashlib.sha256(data).hexdigest()

def pack(x):
    return (json.dumps(x, sort_keys=True, separators=(',', ':'), allow_nan=False)+'\n').encode()

def exact(p, digest):
    b = p.read_bytes()
    need(sha(b) == digest, p.name)
    return b

def verify_previous():
    exact(ORIGIN/'contact08.py','7a9307045cef25467733b7dd8b07f3741735ff408766d916fde02290aa2c5b33')
    initial = exact(ORIGIN/'actual08.out','d5a5347711ac63f56a7ccf0f64c4abdea50a65d93417e41fd4cb8137fabfb75d')
    begin = exact(ORIGIN/'startnow08.out','305cd70b44d5495ca4c131867343c47ed91b9f57bbc61b10734ef34c83f44d9d')
    need(('reserved issue08.once '+ISSUE).encode() in initial.splitlines(), '08 issue')
    need(('MT139-CL1311-08-a01 START.json '+START).encode() in begin.splitlines()
         and RESOURCE.encode() in begin, '08 start')
    schedule = json.loads(exact(HERE/'decision08p/resource.json',RESOURCE))['schedule']
    basis = json.loads(exact(HERE/'decision08p/sample_basis.json',SAMPLE))
    need(schedule['peak_proof']==SAMPLE and schedule['mode']=='shared'
         and schedule['peak_mib']+schedule['margin_mib']==24576, '08 budget')
    need(basis['device']==GPU and basis['F'][-1]==6718 and basis['C'][-1]==6444, '139 samples')

def slot(data, digest, review, package, other_bytes, other_mib):
    need(sha(data)==digest, 'transport')
    a = json.loads(data)
    need(data==pack(a) and a['state']=='READY', '08 has not returned or slot unavailable')
    need(a['run']=='MT139-CL1311-07-a01' and a['issue08']==ISSUE and a['start08']==START, 'wrong run')
    need(all(re.fullmatch('[0-9a-f]{64}',x) for x in (a['closed08'],review,package)), 'binding')
    need(re.fullmatch('[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}',a['boot']), 'boot')
    need((a['gpu'],a['driver'])==(GPU,'580.105.08'), '139 placement')
    need(all(type(x) is int and x>=0 for x in (other_bytes,other_mib,a['epoch_ns'],a['free_mib'],
        a['ram'],a['space'],a['inodes'],a['fd'])), 'units')
    need(a['ram']>=RAM+other_bytes and a['free_mib']>=MIB+other_mib, 'remaining growth')
    need(a['space']>1<<30 and a['inodes']>128 and a['fd']>=128, 'storage')
    for k in ('id','wa','si','so','bi','bo'):
        need(len(a[k])==3 and all(type(v) is int and v>=0 for v in a[k]), 'intervals')
    need(type(a['cores']) in (float,int) and math.isfinite(a['cores'])
         and a['cores']*sum(a['id'])>=300 and sum(a['wa'])<300, 'cpu sample')
    need(not all(x+y>0 for x,y in zip(a['si'],a['so'])), 'sustained swapping')
    # The original site verifies actual resources again before START.
    start = a['epoch_ns']
    need(start>1797745130718880077, 'chronology')
    out = {k:a[k] for k in ('run','start08','closed08','issue08','boot','epoch_ns')}
    out.update(seed='07',resource_sha=digest,package=package,budget_sha=review,sample_sha=SAMPLE,
               sample_mib=6718,margin_mib=MIB-6718,trace_mib=MIB,trace_bytes=RAM,upper_bound=False,
               other_unfunded_bytes=other_bytes,other_unfunded_mib=other_mib,
               continuous_window=True,cpu_io_ok=True,throughput_ok=True,priority_clear=True,
               from_ns=start,until_ns=start+WINDOW,reserve_ns=DURATION)
    return pack(out)

def prepare(review_sha, receipt_sha, other_bytes, other_mib):
    verify_previous()
    review = json.loads(exact(HERE/'review_trace139r1.json',review_sha))
    need(review['seed']=='07' and review['scope']=='timing_only' and review['review']=='PASS', 'scope')
    package = review['package']
    files = json.loads(exact(BUNDLE/'FILES',package))
    for name,pin in files.items():
        exact(BUNDLE/name,pin)
    base = ORIGIN/'trace139r1_admit'
    need(base.with_suffix('.cmd').read_bytes()==exact(BUNDLE/'admit.cmd',review['admit']), 'command')
    need(base.with_suffix('.input.sha256').read_bytes()==sha(b'').encode()
         and not base.with_suffix('.err').read_bytes(), 'transport')
    begin,end,rc = json.loads(base.with_suffix('.status').read_bytes())
    first,last = (datetime.fromisoformat(x).timestamp() for x in (begin,end))
    need(rc==0 and first<=last<=time.time(), 'contact status')
    # Use elapsed PC time only. All absolute validity times come from the 139 clock.
    need((time.time()-first)*NS+DURATION<WINDOW, 'window exhausted')
    data = slot(exact(base.with_suffix('.out'),receipt_sha),receipt_sha,review_sha,package,
                int(other_bytes),int(other_mib))
    dest = HERE/'slot_trace07_139.json'
    with dest.open('xb') as f:
        f.write(data)
        f.flush()
        os.fsync(f.fileno())
    exact(dest,sha(data))
    s = json.loads(data)
    print(dest.name,sha(data),package,review_sha,s['from_ns'],s['until_ns'],DURATION//NS)

if __name__=='__main__':
    prepare(*sys.argv[1:])
