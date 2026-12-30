"""PC facts only. No station access, no receipt directory children, no registration."""
import re,hashlib,os,subprocess,json
from pathlib import Path
d=Path(__file__).resolve().parent
t=Path.cwd()
ap=t/'cl_mainline_coord_resume_20261226/takeover'
stem='READ_WF241_EXISTING_SUMMARY_CONDITIONAL_20261228'
order='84b01d5b141ff3ddd7228d8bf1c467a9b4da8276bcb042d45f74134dfb8535e4'
receipt='d512f438f9d4cade4bdfb6ae82aabdebc451bc40f28f6b506d1a99490ebf25b2'
sha=lambda b:hashlib.sha256(b).hexdigest()
def need(label,x,y):
    print(label,'expected',x,'observed',y,file=f,flush=True)
    if x!=y or type(x)!=type(y):raise SystemExit(2)
def bound(path,h):
    b=path.read_bytes()
    need(path.name+' named byte binding',True,path==path.resolve(strict=True) and sha(b)==h)
    return b
with (d/'records/readiness37.txt').open('x',encoding='utf8',newline='\n') as f:
    text=bound(ap/(stem+'.md'),order).decode()
    ack=bound(ap/('CLAIMS_'+stem+'.txt'),receipt).decode().splitlines()
    need('draft','draft sha256 after fill: '+order,ack[1])
    need('end','RESULT: PASS',ack[-1])
    rows=re.findall(r'^(C\d+) \| (sha|exec) \| T5\\(.+?) \| ([a-f0-9]{64})\s*$',text,re.M)
    need('bindings',21,len(rows))
    need('receipt text only',21,sum(ack.count(f'{k} {m} {t/p} expected {h} | observed {h} | MATCH')==1 for k,m,p,h in rows))
    links={k:(t/p,h) for k,m,p,h in rows}
    need('three exact executables',True,{k:h for k,m,p,h in rows if m=='exec'}=={
       'C1925':'a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2',
       'C3210':'0cf4a85196fafa0435d27a66555fb334903d9c78400192fc679fab6b017c8728',
       'C3213':'914e950288653fcffca53d339e81da14183b7797ece54088eb64e53c4ca08cee'})
    s={k:bound(*links[k]) for k in ('C1925','C3081','C3208','C3210','C3213','C3214','C3218','C3275','C3276','C3278')}
    need('item 3 and only existing columns',True,json.loads(s['C3081'])['source']['answer']=='同意，仅补这些现成汇总')
    need('new mode and exclusion',True,b"MODE='SUMMARY'" in s['C3213'] and b'packet=emit(FixedReader(MODE))' in s['C3213'])
    need('previous exact synthetic, no repetition',True,s['C3214'].splitlines()[-1]==b'PASS synthetic only 68')
    need('previous report receipt',True,s['C3276'].splitlines()[-1]==b'RESULT: PASS')
    need('endpoint',True,all(k in s['C1925'] for k in (b"'thsxw@' + a.host",b"'10.4.42.241'",b"LOG = HERE / 'ssh_log'",b"sys.stdout.write(so.decode",b"sys.stderr.write(se.decode")))
    need('original operator and host',True,b"THREAD='01a27483-73bf-7a93-9cc9-e91ebdeb2a23'" in s['C3213'] and
         b"socket.gethostname()=='newslab-server-241'" in s['C3213'] and os.getenv('CODEX_THREAD_ID')=='01a27483-73bf-7a93-9cc9-e91ebdeb2a23')
    need('original issue28 operator proof from build',True,b'issuer field declarations expected True observed True' in
        bound(d/'records/build_summary.txt','286a9c1066d3d53e23840ab7d155a6fe0c922dadc86c8885e3905a71a4469d52'))
    acl=d/'directory37.ps1'
    pin='04645d14ca320dde4d773148858a9040eb5adff5f9a811da32bce1a5382be2cd'
    bound(acl,pin)
    r=subprocess.run(['pwsh','-NoProfile','-NonInteractive','-File',str(acl)],capture_output=True)
    if r.returncode:print(r.stderr.decode('utf8','replace'),file=f)
    need('metadata helper',0,r.returncode)
    bound(acl,pin)
    a=json.loads(r.stdout)
    print('Expected before any real receipt: original restricted custody. Observed directory metadata, no principals exported:',file=f)
    print(json.dumps(a,sort_keys=True),file=f)
    broad={'authenticated_users','users','everyone','other_unconfirmed'}
    categories={x['who'] for x in a['rule_summary'] if x['effect']=='Allow' and x['who'] in broad and
       ((x['to_file'] and not x['no_propagate'] and x['read_data']) or x['change_data'])}
    print('additional access categories requiring disposition',sorted(categories),file=f)
    print('No number, SSH, content, permission change or deployment.',file=f)
