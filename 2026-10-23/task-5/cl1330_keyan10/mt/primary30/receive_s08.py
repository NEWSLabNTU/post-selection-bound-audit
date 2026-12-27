"""Verify the S08 administrative stream on the desktop. No access to any research source."""
from pathlib import Path
import hashlib, json, re, sys
P=Path(__file__).resolve().parent
M=P.parents[2]/'cl829_mtr_formal_training_entry/exec/cl1330_mt'
D=M/'order139s08'
PACKAGE='706acea7bb8b78dfe5e88e65be14470fce2a6d13d3127281bfd794832e4a9f55'
GRANT='0e92d90f7a2215ca66b902b6562234f439d1234f94325b22f750324f08e4c5eb'
def need(ok):
    if not ok:raise ValueError('S08 administrative record')
def h(b):return hashlib.sha256(b).hexdigest()
def read(path,pin):
    b=path.read_bytes()
    need(h(b)==pin)
    return b
def stream(tag,command_bytes,receipt,status):
    def f(ext):return M/'link08prod'/('order139s08_'+tag+'.'+ext)
    start,end,rc=json.loads(read(f('status'),status))
    need(start<=end and rc==0 and not f('err').read_bytes())
    need(f('cmd').read_bytes()==b'bash --noprofile --norc -s')
    need(f('input.sha256').read_bytes()==h(command_bytes).encode())
    return read(f('out'),receipt)
def verify(tag,receipt,status):
    need(re.fullmatch('[a-z0-9_]+',tag))
    g=read(P/'grant_s08.json',GRANT)
    grant=json.loads(g)
    need(grant['attempt']=='ORDER139S08' and grant['seed']=='08' and grant['package']==PACKAGE)
    read(P/'DELEGATED_139_08.txt',grant['delegated'])
    listing=read(D/'FILES',PACKAGE).decode().splitlines()
    pins={n:s for s,n in (line.split('  ') for line in listing)}
    need(len(listing)==len(pins)==24)
    issue=read(D/'dispatch139.sh','61f9236c6a90a3134ec5744ae2ad39668986f71ff226d3dd527767e3494cc796')
    log=stream('issue',issue,'f3fb3085a488b549da9803c9ba1517b3cb30848739a4a3fcd885bedd59436d4a',
               '9048151edb39ab706f19e59f9a8025e804e60c5864ee64f6b96f93ad404e0ff3').decode().splitlines()
    need(log[-5:-3]==[PACKAGE+'  FILES',GRANT+'  grant.json'] and log[-2]=='SUBMITTED')
    command=(f"set -eu\ndate -Is\n/usr/bin/python3 -IBS - 08 {PACKAGE} {GRANT} <<'END'\n".encode()
             +read(D/'collect.py',pins['collect.py'])+b"\nEND\ndate -Is\n")
    buf=stream('collect08_'+tag,command,receipt,status)
    # Adapt only the original parser's grant discriminator. The grant itself and every linked digest stay unchanged.
    source=read(P/'order_return.py','940fe799a2123d842283c1b213ebdaa90d85fed1e2dd2d1e50f3985640cbf00f')
    old=b"joint=g['seed']=='07_then_08'"
    need(source.count(old)==1)
    code=source.replace(old,b"joint=g['seed']==s=='08' and g['attempt']=='ORDER139S08'")
    module={'__file__':str(P/'order_return.py'),'__name__':'s08_admin'}
    exec(compile(code,module['__file__'],'exec'),module)
    result=module['receive'](buf,receipt,g,GRANT,'08')
    if result['chain_exit']=='0':need(result['exit']=='0' and result['pair'])
    for line in buf.decode().splitlines():
        if ' START ' not in line:continue
        role,_,_,payload=line.split(' ',3)
        p=json.loads(payload)['proof']
        need(p['net']==p['available']-p['reserved']>=16*2**30 and p['credit']==0 and p['cpu']['ready'])
        need(p['free']>=12288+p['growth'] and p['bytes']>=8*2**30 and p['inodes']>=12000)
        if p['c_phase']=='active':
            need(role=='formal' and p['reserved']==24*2**30 and p['last_free_mib']>=12288+max(p['growth'],12288-p['last_c_mib']))
            need(3150786-p['c_commit']['charged_to']>=540000)
        else:
            need(p['c_phase']=='returned' and p['reserved']==0 and re.fullmatch('[a-f0-9]{64}',p['return_digest']))
    return result
if __name__=='__main__':
    print(json.dumps(verify(*sys.argv[1:]),sort_keys=True,allow_nan=False))
