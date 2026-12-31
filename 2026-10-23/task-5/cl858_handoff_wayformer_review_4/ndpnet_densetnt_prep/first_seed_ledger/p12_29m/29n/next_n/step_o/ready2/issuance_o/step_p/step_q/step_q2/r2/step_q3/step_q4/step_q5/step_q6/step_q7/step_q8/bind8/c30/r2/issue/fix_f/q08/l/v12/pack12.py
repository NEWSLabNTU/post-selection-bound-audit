"""PC custodian. Run only under the existing private lock. Never emits an approval.
Inputs are separately authenticated dispatch instructions, not a serialized live
control, member, admin buffer, signature key, witness or observation.
The original authorizer must specifically clear these inputs for the wrapper log."""
import sys,json,time,re,types,base64
from pathlib import Path
from hashlib import sha256
HERE=Path(__file__).resolve().parent
D=HERE.parents[7]
T=D.parents[18]
ROOT=T/'cl_mainline_coord_resume_20261226/takeover'
MAP='d5cb0ebcc2ff577c1c637b9cdc4a024f3c0846586dafb26535161b5593ed56b7'
JOIN='3ba12a32086d14e95fa82bab8538b15cda22deaa650edb965cc10d130e0c830a'
MAIN='e7c2cd4007064a9abd1b4087cb251800481c779cfc619d1cbb8d29444fc0f0c5'
WRAP='a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2'
PREFIX=['NDP_CONTROL_ONCE','P12_ND_29Q12','P12_ND_29Q_AUDIT12','1','241','172800']
HOST='10.4.42.241'
SECTIONS={'holder':{'index','epoch','listed','CP','pair'},
          'review':{'approved_fields','issuer_pin','trust','grant_cap','unit','rows','extra'},
          'desk':{'grant_bytes','terms','quote','valid_from_ns','valid_until_ns','observer','paths',
                  'floor_bytes','floor_nodes'}}
HEAD="""nvidia-smi --help >/dev/null 2>&1 || exit $?
set -eu
umask 077
ulimit -c 0
/usr/bin/env -i PATH=/usr/bin:/bin HOME=/home/thsxw LANG=C.UTF-8 CUDA_VISIBLE_DEVICES='' NVIDIA_VISIBLE_DEVICES=void CUDA_CACHE_DISABLE=1 XDG_CACHE_HOME=/dev/null OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 BLIS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OPENBLAS_MAIN_FREE=1 GOTOBLAS_MAIN_FREE=1 /usr/bin/taskset -c 16-21 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -IB -X utf8 - <<'ND_FOREGROUND_12' &
"""
def need(v):
    if not v:raise ValueError('hold')
def h(b):return sha256(b).hexdigest()
def unique(items):
    d=dict(items)
    need(len(items)==len(d))
    return d
def parse(b):return json.loads(b,object_pairs_hook=unique)
def get(p,pin=None):
    need(p.resolve(strict=True)==p and p.is_file() and p.stat().st_nlink==1)
    raw=p.read_bytes()
    need(pin is None or h(raw)==pin)
    return raw
def original():
    names=parse(get(HERE/'image12.json',MAP))
    raw={k:get(T/name,pin) for k,(name,pin) in names.items()}
    pins={k:pin for k,(_,pin) in names.items()}
    return get(HERE/'foreground12.py',MAIN),raw,pins
def decode(blobs):
    need(set(blobs)==set(SECTIONS))
    fields={}
    for k,v in SECTIONS.items():
        part=parse(blobs[k])
        need(type(part) is dict and set(part)==v and not set(part)&set(fields))
        fields.update(part)
    return fields
def index(i):
    need(i==dict(cell='NDPNet',purpose='control-supervise',attempt=PREFIX[1],domain=PREFIX[2],sequence=1)
         and type(i['sequence']) is int)
def header(fields):
    index(fields['index'])
    need(type(fields['epoch']) is str and fields['epoch'] and fields['listed']['epoch']==fields['epoch'])
    return fields
def validate_transport(request):
    # Mirror the actual unchanged wrapper before a consumption marker can be created.
    path=T/'cl131_post_seed2_tools/phase_b/ssh_log.py'
    guard=types.ModuleType('reviewed_wrapper')
    guard.__file__=str(path)
    exec(compile(get(path,WRAP),str(path),'exec',dont_inherit=True),vars(guard))
    text=request.decode('utf-8','replace')
    need(HOST in guard.HOSTS and not guard.DENY.search(text))
    for match in guard.RM.findall(text):
        need(all(any(t.startswith(p) for p in guard.ALLOWED_RM) for t in match.split()[1:] if not t.startswith('-')))
    return request
def compose(fields):
    src,raw,pins=original()
    key='side/worker_q3.py'
    need(set(raw)==set(pins) and h(raw[key])==pins[key])
    raw={k:v for k,v in raw.items() if k!=key}
    # Keep Python directly reviewable. The wrapper checks the entire command.
    body=src.decode('utf8')+'\n'+"""try:
    values=unbox(data(%s))
    result=run(values,%s,%s)
    _phase="serialize"
    print(json.dumps(result,allow_nan=False,separators=(',',':')),flush=True)
except BaseException as exc:
    try:
        print(failure08(exc),flush=True)
    finally:
        raise SystemExit(1) from None
"""%(ascii(json.dumps(fields,sort_keys=True,allow_nan=False,separators=(',',':'))),ascii(raw),ascii(pins))
    compile(body,'<foreground>','exec',dont_inherit=True)
    need('\nND_FOREGROUND_12\n' not in body and '\r' not in body)
    request=(HEAD+body+'ND_FOREGROUND_12\nchild=$!\nif wait "$child"; then exit 0; else exit "$?"; fi\n').encode('ascii')
    return validate_transport(request)
def bridge():
    p=HERE/'join12.py'
    m=types.ModuleType('nd_custody')
    m.__file__=str(p)
    exec(compile(get(p,JOIN),str(p),'exec',dont_inherit=True),vars(m))
    return m
def render(blobs,mapped,proof,registered,*,resource):
    # Original issuer must authenticate each section before assembly.
    j=bridge()
    j.bind12(*resource)
    a=header(decode(blobs))
    return compose(j.complete(a,mapped,proof,registered))
def pair(md,ack):
    lines=ack.decode('utf-8-sig').splitlines()
    need(lines[0].startswith('commit_gate v6 on ') and lines[-1]=='RESULT: PASS'
         and lines[1]=='draft sha256 after fill: '+h(md))
PUBLIC_REFS=('C8236','C8235','C8237','C8238','C8234')
PRIVATE_REFS=('C31','C32','C33','C34','C35','C36')
def cited_fields(text,key,refs):
    lines=[s for s in text if s.lstrip().startswith(key)]
    need(len(lines)==1 and lines[0].startswith(key+' | '))
    suffix=' '+''.join('['+k+']' for k in refs)
    need(lines[0].endswith(suffix))
    row=lines[0][:-len(suffix)].split(' | ')
    need(len(row)>=len(refs) and row[0]==key)
    for tag,digest in zip(refs,row[-len(refs):]):
        need(re.fullmatch('[0-9a-f]{64}',digest))
        claims=[s for s in text if s.split('|',1)[0].strip()==tag]
        need(len(claims)==1)
        claim=[v.strip() for v in claims[0].split('|')]
        need(len(claim)==4 and claim[1] in ('sha','exec') and claim[2] and claim[3]==digest)
    return row
def order(md,ack,now,pins):
    pair(md,ack)
    text=md.decode('utf-8-sig').splitlines()
    need([x for x in text if x.startswith('Action:')]==['Action: run'])
    row=cited_fields(text,PREFIX[0],PUBLIC_REFS)
    need(row[:6]==PREFIX and len(row)==8+len(pins) and row[6].isdigit() and row[7].isdigit())
    need(int(row[6])<=now<int(row[7]) and row[8:]==list(pins.values()))
    need(all(re.fullmatch('[0-9a-f]{64}',x) for x in row[8:]))
    return int(row[7])
STAGES=('decode', 'site', 'index', 'modules', 'directory', 'side', 'support', 'kit', 'scope', 'five', 'environment', 'budget', 'base', 'receipt_parent', 'grant', 'row', 'names', 'reference', 'landing', 'parents', 'evidence', 'compare', 'work', 'programs', 'helpers', 'current', 'authorize', 'channels', 'prefix', 'pack', 'outer', 'installation', 'before_view', 'view', 'copy_install', 'verify', 'execution', 'stable', 'before_start', 'supervise', 'exit', 'return', 'serialize', 'unknown')
KINDS=('ValueError', 'RuntimeError', 'TypeError', 'KeyError', 'IndexError', 'AttributeError', 'NameError', 'AssertionError', 'PermissionError', 'FileNotFoundError', 'FileExistsError', 'OSError', 'TimeoutError', 'MemoryError', 'ImportError', 'ModuleNotFoundError', 'OverflowError', 'ZeroDivisionError', 'SystemExit', 'KeyboardInterrupt', 'Other')
def read_failure(b):
    line=b.decode('ascii')
    marker,stage,kind=line.removesuffix('\n').split(' ')
    need(marker=='ND12_FAIL' and stage in STAGES and kind in KINDS and line==f'ND12_FAIL {stage} {kind}\n')
    return 'ND12_FAIL '+stage+' '+kind
def verify(raw,parts,code):
    need(type(code) is int and code==0 and parts['request.txt']==raw.replace(b'\n',b'\r\n'))
    m=parse(parts['meta.json'])
    need([parse(v) for v in parts['index.jsonl'].splitlines()]==[m])
    need(m['n']==1 and type(m['n']) is int and m['host']==HOST and m['start'] and m['end']
         and m['request_sha256']==h(raw) and type(m['rc']) is int and m['rc'] in (0,1)
         and m['stdout_sha256']==h(parts['stdout.txt']) and m['stderr_sha256']==h(parts['stderr.txt'])
         and not parts['stderr.txt'])
    if m['rc']==1:return read_failure(parts['stdout.txt'])
    out=parse(parts['stdout.txt'])
    need(set(out)=={'index','report'})
    index(out['index'])
    r=out['report']
    need(set(r)=={'terminal','worker_exit','stages','sample_misses','failed_stages','unmeasured'}
         and r['terminal']=='ok' and type(r['worker_exit']) is int and r['worker_exit']==0
         and r['sample_misses']==0 and r['failed_stages']==r['unmeasured']==[] and len(r['stages'])==19)
def main():
    op,name,sha,receipt,path,code,auth=json.load(sys.stdin)
    top=Path(path).parent
    request=top/'request.sh'
    root=top/'ssh_log'
    need(root.resolve(strict=True)==root and get(Path(path))==b'NDPNet|control-supervise|P12_ND_29Q12|P12_ND_29Q_AUDIT12|1')
    need(len(auth)==2 and all(re.fullmatch('[0-9a-f]{64}',s) for s in auth))
    access=get(top/'ACCESS_ISSUE.md',auth[0])
    pair(access,get(top/'CLAIMS_ACCESS_ISSUE.txt',auth[1]))
    links=cited_fields(access.decode('utf-8-sig').splitlines(),'ND12_PRIVATE',PRIVATE_REFS)
    need(links[:2]==['ND12_PRIVATE',sha] and len(links)==7 and all(re.fullmatch('[0-9a-f]{64}',v) for v in links[2:]))
    private=dict(zip(('holder','review','desk','command','registry'),links[2:]))
    need(re.fullmatch(r'[A-Za-z0-9_-]+[.]md',name))
    if op=='before':
        need(not list(root.iterdir()) and not request.exists())
        md=get(ROOT/name,sha)
        ack=get(ROOT/('CLAIMS_'+Path(name).stem+'.txt'),receipt)
        pins=dict(entry=h(get(HERE/'dispatch12.ps1')),binder=h(get(Path(__file__))),main=MAIN,inventory=MAP,join=JOIN)
        order(md,ack,int(time.time()),pins)
        pair(get(top/'ACCESS_Q.md'),get(top/'CLAIMS_ACCESS_Q.txt'))
        pair(get(top/'ACCESS_Q8.md'),get(top/'CLAIMS_ACCESS_Q8.txt'))
        need(get(top/'ssh_log.py',WRAP))
        blobs={k:get(top/(k+'.json'),private[k]) for k in SECTIONS}
        registry=parse(get(top/'registry.json',private['registry']))
        j=bridge()
        registered=j.decode(registry['reservation'])
        rel,pin,number=registry['resource']
        need(type(rel) is str and not Path(rel).is_absolute() and '..' not in Path(rel).parts)
        matches=[r.split(' | ') for r in md.decode('utf-8-sig').splitlines() if r.endswith(' | '+pin)]
        need(any(len(r)==4 and r[1]=='sha' and r[2].startswith('T5'+chr(92)) and T/r[2][3:]==T/rel for r in matches))
        raw=render(blobs,parse(get(top/'mapped_29q06.json')),get(top/'two_original_29q06.json'),registered,resource=(T/rel,pin,number))
        need(h(raw)==private['command'])
        fields=decode(blobs)
        now=time.time_ns()
        need(fields['valid_from_ns']<=now<fields['valid_until_ns'] and fields['quote']['admitted_ns']<=now)
        need(get(top/'registry.json',private['registry']))
        need(registry['index']==fields['index'] and registry['epoch']==fields['epoch']
             and registry['generation']==fields['quote']['generation'] and registry['command']==h(raw))
        until=min(order(md,ack,int(time.time()),pins),fields['valid_until_ns']//10**9,
                  fields['quote']['row']['$tuple'][4]//10**9)
        need(int(time.time())<until)
        with request.open('xb') as f:need(f.write(raw)==len(raw))
        need(get(request)==raw)
        print(str(until)+' '+private['command'])
    else:
        need(op=='after')
        call=root/('0001_'+HOST)
        idx=root/'index.jsonl'
        need(set(root.iterdir())=={idx,call} and call.resolve(strict=True)==call)
        names={'request.txt','stdout.txt','stderr.txt','meta.json'}
        need(set(call.iterdir())=={call/n for n in names})
        parts={n:get(call/n) for n in names}
        parts['index.jsonl']=get(idx)
        failure=verify(get(request,private['command']),parts,code)
        print(failure or 'ND_FOREGROUND_RETURNED')
if __name__=='__main__':
    try:main()
    except BaseException:sys.exit(1)
