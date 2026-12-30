from pathlib import Path
from hashlib import sha256
import sys,traceback,re
D=Path(__file__).resolve().parent
T=D.parents[5].parents[19]
def h(b):return sha256(b).hexdigest()
def get(p):
    assert p.is_file() and p.resolve(strict=True)==p and p.stat().st_nlink==1
    return p.read_bytes()
def save(p,b):
    with p.open('xb') as f:assert f.write(b)==len(b)
    assert get(p)==b
def rel(p):return 'T5\\'+str(p.relative_to(T))
def check(doc,ack):
    lines=get(ack).decode('utf-8-sig').splitlines()
    assert lines[-1]=='RESULT: PASS' and lines[1]=='draft sha256 after fill: '+h(get(doc))
def main():
    import json
    top=Path(json.load(sys.stdin))
    prior,ack=top/'ACCESS_ISSUE.md',top/'CLAIMS_ACCESS_ISSUE.txt'
    check(prior,ack)
    wit=top/'role_binding.guard'
    token=h(get(wit))
    before=get(prior).decode().splitlines()
    assert before.count('C37 | sha | '+rel(wit)+' | '+token)==1
    base='/home/thsxw/P12_ND_29O01'
    work=base+'/P12_ND_29Q10'
    journal=work+'/ndq3-'+token+'.journal'
    assert sum(x.split(' # ')[0]=='WRITE | 241 | '+journal for x in before)==1
    source=D/'o10.sh'
    original=get(source)
    assert h(original)=='08dfe399ef950ada2c92b4a18eb9b24b4cfcc09d79a3a061e0dd7df4b1eece5f'
    assert original.count(b'__BOUND_CHANNEL_SHA__')==1
    exact=top/'observe10.bound.sh'
    raw=original.replace(b'__BOUND_CHANNEL_SHA__',token.encode())
    compile(b'\n'.join(raw.splitlines()[4:-1]),'admin10','exec')
    if sys.argv[1]=='draft':save(exact,raw)
    assert get(exact)==raw
    reader=D/'r10.ps1'
    holder=D.parents[18]/'preflight/hold.ps1'
    assert h(get(reader))=='64c450d86304f5db4db0f100d2ca146e701bc91f0049e5660a90a9609d1823b3'
    assert h(get(holder))=='86af900254369e16782c251ab5a24c9e625129f81040656ff477fe22d5a717ce'
    log=top/'ssh_log'
    wrapper=top/'ssh_log.py'
    assert h(get(wrapper))=='a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2'
    doc,receipt=top/'ACCESS_ADMIN10.md',top/'CLAIMS_ACCESS_ADMIN10.txt'
    rows={}
    claims=[]
    def add(m,p):rows[m+' | pc | '+rel(p)]=1
    for i,p in enumerate((wrapper,reader,exact,source,holder,wit,prior,ack),1):
        claims.append('C%d | %s | %s | %s'%(i,'exec' if i<=5 else 'sha',rel(p),h(get(p))))
        for m in ('READ','CHECK'):add(m,p)
        if i<=5:rows['RUN | '+('241' if i in (3,4) else 'pc')+' | '+rel(p)]=1
    claims.append('C9 | plan | ND10.P1-P3')
    rows['FORBID | pc | T5\\cl131_post_seed2_tools\\phase_b\\ssh_log']=1
    for x in ['/home/thsxw/cl131/','/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/']:
        rows['READ | pc | '+x]=1
        rows['NOWRITE | pc | '+x+' # Local rule only [C1][C9]']=1
    for path in (top,top/'binding',top/'scope.txt',top/'exclusive',top/'P12_ND_29Q10.consumed',log,
        log/'index.jsonl',log/'0001_10.4.42.241',log/'0001_10.4.42.241/meta.json'):
        add('READ',path)
    call=log/'0002_10.4.42.241'
    for path in [doc,receipt,top/'ACCESS_ADMIN10.md.nowfill',top/'gate_admin10.txt',exact,top/'ND10_ADMIN02.consumed',
                 top/'exclusive',log,log/'index.jsonl',call]+[call/n for n in ('request.txt','stdout.txt','stderr.txt','meta.json')]:
        add('WRITE',path)
        add('READ',path)
    for name in ['/','/home','/home/thsxw',base,work,work+'/foreground',journal,
        '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python','/usr/bin/env']+[work+'/foreground/'+k+'.json' for k in ('reserved','began','limits','hold','end')]:
        for m in ('READ','NOWRITE'):
            rows[m+' | 241 | '+name+(' # Bound administrative journal [C6][C9]' if name==journal else ' # Administrative scope [C3][C9]')]=1
    tick=chr(96)*3
    lines=['# Dedicated administrative inspection [C2][C9]','Tier 1 - original private audit [C1][C9]','Action: run',
           '{{NOW}} Taipei. P12_ND_29Q10 P12_ND_29Q_AUDIT10 second call only upon separate signed order [C2][C7][C8][C9].',
           'The signed source binds one administrative channel by its prior witness. Only the exact private copy may run [C3][C4][C6][C7][C9].',
           'No member or marker contents. Return existence, event states the first error category and its fixed source code location only [C2][C3][C5][C9].',
           'SUPERSEDED-OK ssh_log.py Only the dedicated original wrapper may run [C1][C5][C9].',
           tick+'access',*rows,tick,tick+'claims',*claims,tick]
    if sys.argv[1]=='draft':
        save(doc,('\n'.join(lines)+'\n').encode())
    else:
        assert sys.argv[1]=='verify'
        check(doc,receipt)
        got=get(doc).decode().splitlines()
        got[3]=re.sub(r'\d{4}-\d\d-\d\d \d\d:\d\d','{{NOW}}',got[3])
        assert got==lines
    print('private exact request, administrative role, original dedicated access binding matched')
try:main()
except BaseException as e:
    print('STOP',type(e).__name__,[(x.name,x.lineno) for x in traceback.extract_tb(e.__traceback__)])
    sys.exit(1)
