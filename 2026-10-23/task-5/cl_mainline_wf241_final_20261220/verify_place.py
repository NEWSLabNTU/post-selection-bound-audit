"""Validate the installation payload as inert bytes. Never call a placement or an operator program."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from verify_local import *
def check():
    path=w/'place.sh'
    header=ref(w/'INSTALL.json','1be66b615d15d75301546977afed8650eb387f0cd80955e95e77ed96e5b00b4d')
    stage=ref(w/'stage.py','948fed276dfb3f6b5d54b59a87eb5432b20fff9b046559a24993fe84df85d13e')
    sh=ref(path,'f519d39c5a1a39ea09619202a81aa6af0200213fa7353998ee5e926b1b5b35cf')
    cfg=json.loads(header)
    sign=json.loads((s/'sign.json').read_bytes())
    mark=b'WF_PLAIN_DEPLOY'
    match(sh.count(mark),2)
    prefix,_,tail=sh.partition(b" <<'WF_PLAIN_DEPLOY'\n")
    match(tail.endswith(mark+b'\n'),True)
    buf=tail[:-(1+len(mark))]
    match(prefix,b"set -eu\numask 077\n"+sign['python'][0].encode()+b" -IBS -c '"+stage.replace(b"'",b"'\"'\"'")+b"' "+h(buf).encode())
    match(buf.startswith(header),True)
    buf=buf[len(header):]
    z=zipfile.ZipFile(w/'WF241_B_REVIEW.zip')
    get=lambda name:z.read('draft/'+name+'.review')
    old={r['member']:r['actual_old_sha'] for r in tab(get('RECHECK.tsv').decode('utf-8-sig').encode()) if r['member'] not in ('cl449/realbind.py','launch/blindfit_launch.sh')}
    match(old,cfg['old'])
    su='cl449/supervisor.py'
    source=ref(w.parents[1]/'cl1229b_offline/supervisor.py',old[su]).splitlines(keepends=True)
    patched=[]
    for i,j,n in cfg['patch']:
        patched.append(buf[:n] if n else b''.join(source[i:j]))
        buf=buf[n:]
    match(b''.join(patched),get('code/'+su))
    ok={'code/'+n:h(get('code/'+n)) for n in old}
    raw={}
    for name,size in cfg['plain']:
        if name in raw: raise ValueError()
        raw[name]=buf[:size]
        buf=buf[size:]
    match(buf,b'')
    overrides={('review/' if r['file'] in ('arguments.tsv','outer.py') else '')+r['file']:(s/r['file']).read_bytes() for r in tab((s/'ISSUED_CL1330.tsv').read_bytes())}
    overrides.update({'review/'+n:get(n) for n in ('desktop.py','caller241.py','verify_binding.py','RECHECK.tsv')})
    overrides.update({n:get(n) for n in ('plan.md','launch241.py','code/launch/blindfit_launch.sh')})
    overrides.update({'review/unbound.py':get('code/cl449/realbind.py'),'review/outer.template.py':get('outer.py'),'review/entry.py':(w/'entry_r2.py').read_bytes(),'review/CODE43.projected.sha256':z.read('review/CODE43.projected.sha256')})
    match(raw,overrides)
    ok.update({n:h(v) for n,v in overrides.items()})
    match(ok,cfg['final'])
    code={n[5:]:v for n,v in ok.items() if n.startswith('code/')}
    for k in sign['systems']:match(code,json.loads(raw[k+'.json'])['code'])
    r=(w/'records/room.txt').read_text().splitlines()
    x=json.loads(r[0].split(' ',1)[1])
    match(x['available']+x['credit']-94*2**30,x['net'])
    match(x['required'],16*2**30)
    print('Install data matches issued, reviewed package and site adapter exactly.',len(old),'prior source references, including supervisor with verified patch,',len(raw),'explicit,',len(ok),'total.',len(code),'code.')
    print('Observed at',dt.datetime.fromtimestamp(int(r[0].split()[0])/1e9,dt.timezone(dt.timedelta(hours=8))).isoformat(timespec='milliseconds'),'GPU free MiB',int(r[1].split(',')[2]),'net GiB',x['net']/2**30,'remaining beyond WF', (x['net']-x['required'])/2**30,'snapshot only.')
    print('No placement, access, execution or ticket.')
if __name__=='__main__': check()
