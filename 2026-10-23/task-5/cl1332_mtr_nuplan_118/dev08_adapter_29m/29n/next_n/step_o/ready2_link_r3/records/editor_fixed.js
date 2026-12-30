store("base",String.raw`from pathlib import Path
import sys, hashlib, json, re, difflib, traceback
W=Path(__file__).resolve().parent
T=W.parents[5]
O=W.parent
R=O/'ready2_link_r2'
A=O/'ready2'
H=T/'cl_mainline_coord_resume_20261226/takeover'
Z=W/'records'
Z.mkdir(exist_ok=True)
def sha(b): return hashlib.sha256(b).hexdigest()
def log(*a): print(*a,file=out,flush=True)
def eq(k,x,y):
    log(k,'observed=',x,'expected=',y)
    if x!=y: raise ValueError(k)
def pin(p,h):
    eq(str(p)+' exists',p.is_file(),True)
    b=p.read_bytes()
    eq(str(p),sha(b),h)
    return b
def pair(p,h,c):
    b=pin(p.with_name('CLAIMS_'+p.stem+'.txt'),c).decode('utf-8-sig').splitlines()
    eq(p.name+' last',b[-1],'RESULT: PASS')
    row=[x for x in b if h in x]
    log('receipt line',row)
    eq(p.name+' recorded SHA',any(h in x for x in row),True)
    return pin(p,h).decode('utf-8-sig')
def put(p,b):
    with p.open('xb') as f: f.write(b)
    eq(str(p),sha(p.read_bytes()),sha(b))
def run():
`)
store("tail",String.raw`
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
`)
store('mk',`async(n,s)=>await eval(load("add"))(n+".py",load('base')+s+load('tail'))`)
store('p0',String.raw`    for tag,p,h,c in [
        ('links',H/'PRIMARY_PREP_LIVE_LINKS_29O.md','71dab0e3cdd06edab71606e4262862c4d4160c4b21691e436d59461e08fde57d','3f67eee2372fb98f68883a1a0f93dbfbdde4d4eb7a7a9d0591bcbea83defd637'),
        ('current',H/'P06_CURRENT_BASE_AND_P12_MEASURE_29O.md','6f4bc209a86de3e845eef8e2eb2f06f8302ed0f7c4dd4803718fb0e86b0eb3ec','0ccc85c664d1dc2d7e015de6fd09761acc96002d77b2e475bb6f784cb190b318'),
        ('r2',R/'PLAN_LINK06.md','ed2a945140adb327c181bf19e612c50206dde4277381484f95abf342cafa1e0f','b8d4d2e599771c1f95b8a99fe4dee6632befb4e56d07ac709e29b52de8b5090f')]:
        src=pair(p,h,c)
        for i,line in enumerate(src.splitlines(),1):
            if line.startswith('§') or line.startswith('§§') or line.startswith(chr(96)*3+'claims'): break
            if len(line)<2200: log(tag,i,line)
    log(pin(T/'cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md','32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd').decode('utf-8-sig'))
    for f,h in [
        ('STOP_LINK06_R2.md','712ab06ff2032434bd455faa91e6937e918caa890e24d8e16b665f8f3dc0501d'),
        ('CLAIMS_STOP_LINK06_R2.txt','de4076516e74cdcf201cdeceafd5015c7b0246d7b6893a0db16d8d9faf780f30'),
        ('records/stop_gate_initial.txt','ccdbce7f0a9dbb1ac3ad9d7876bdf501a8dd3ce869b45e7e2e81828a62c90bbd'),
        ('accept_link06.py','a944b3525b0fdd45bcad280dd6113d188af9a56dcac40f69f096720b7e7eb84c'),
        ('records/accept_link06.txt','73a390121844b3c3fc13f8cc35964f19039d681588378bc5e1ee35b695658f70'),
        ('records/worker_link.diff','e19a9b2a644b8b4b2e53e00f6abed53a326ad40e68388e1c16a6a0679b13422a'),
        ('records/terminal_link.txt','663b0470c7ea173f9747675fe0afd9ad2e2e38bcdd5bcdc97b3139284c791bea'),
        ('records/raw_link_module.txt','ac1e88a1d41552e57bcc0588750ea72f6f828862cab8ee1602cb7f91e7e04801')]:
        b=pin(R/f,h).decode('utf-8-sig').splitlines()
        if f.endswith('.md'): log(*b[:18],sep_='') if False else log('\n'.join(b[:18]))
        if f.startswith('CLAIMS_'): log('\n'.join(b[-8:]))
        if f=='records/accept_link06.txt':log('\n'.join(b[-18:]))
        if f=='records/raw_link_module.txt':log('\n'.join(b[-11:]))
        if f.endswith('.py'):log('\n'.join('%s %s'%(i,l) for i,l in enumerate(b,1) if 185<=i<=225 or i<=54))
`.replace(`log(*b[:18],sep_='') if False else `,""))
await eval(load("mk"))("zero_link_r3",load("p0"))
