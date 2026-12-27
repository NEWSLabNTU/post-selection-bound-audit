"""Offline administrative validation of S07 receipts only, including the one NSS exception."""
from pathlib import Path
import hashlib,json,re,sys
P=Path(__file__).resolve().parent
M=P.parents[2]/'cl829_mtr_formal_training_entry/exec/cl1330_mt'
D=M/'order139s07'
PACKAGE='a870969ad2033aa715b7e4b8d2035ffbc340bd6c072553270508158f01f73079'
GRANT='e362462baf8b0dcf587fc82f9284af3528e41c3315a3c1ce9184ed1c5d914928'
def need(ok):
    if not ok:raise ValueError('S07 administrative record')
def h(b):return hashlib.sha256(b).hexdigest()
def read(path,pin):
    b=path.read_bytes()
    need(h(b)==pin)
    return b
def stream(tag,cmd,out,status):
    def f(ext):return M/'link08prod'/('order139s07_'+tag+'.'+ext)
    t0,t1,rc=json.loads(read(f('status'),status))
    need(t0<=t1 and rc==0 and not f('err').read_bytes())
    need(f('cmd').read_bytes()==b'bash --noprofile --norc -s' and f('input.sha256').read_bytes()==h(cmd).encode())
    return read(f('out'),out)
def verify(tag,out,status):
    need(re.fullmatch('[a-z0-9_]+',tag))
    raw=read(P/'grant_s07.json',GRANT)
    g=json.loads(raw)
    need(g['attempt']=='ORDER139S07' and g['seed']=='07' and g['package']==PACKAGE and g['during_c'] is True)
    read(P/'REQUEST_S07.md',g['recovery_request'])
    read(P/'DELEGATED_139_07.txt',g['recovery_owner'])
    files={n:d for d,n in (r.split('  ') for r in read(D/'FILES',PACKAGE).decode().splitlines())}
    need(len(files)==25)
    cmd=read(D/'dispatch139s07.sh','876ae81b81856670381726f119ff928348edc13f0c48eebaba9d1b744434d864')
    log=stream('issue',cmd,'392f31b07c89d3f7c4d8c3180924f116d57c28fae80cb96f01dd8ce95c9c0734',
               'd6bee770b22210e124fb6f426cc09dfcfdbb11cebdb0642a2e95cda2755c0a2a').decode().splitlines()
    need(log[-5:-1]==[PACKAGE+'  FILES',GRANT+'  grant.json',
         '0921216538700e098ccec7f06386b5393ad743e8b4a645d01ed1ee51cd046185  job.sh','SUBMITTED'])
    fetch=(f"set -eu\ndate -Is\n/usr/bin/python3 -IBS - 07 {PACKAGE} {GRANT} <<'END'\n".encode()
           +read(D/'collect.py',files['collect.py'])+b"\nEND\ndate -Is\n")
    blob=stream('collect07_'+tag,fetch,out,status)
    # Share the exact order parser for exits and administrative hashes. Add a separate NSS record per closure.
    src=read(P/'order_return.py','940fe799a2123d842283c1b213ebdaa90d85fed1e2dd2d1e50f3985640cbf00f')
    key=b"joint=g['seed']=='07_then_08'"
    need(src.count(key)==1)
    src=src.replace(key,b"joint=g['seed']==s=='07' and g['attempt']=='ORDER139S07'")
    scope={'__file__':str(P/'order_return.py'),'__name__':'s07_admin'}
    exec(compile(src,scope['__file__'],'exec'),scope)
    nss={};closed=set();rows=[]
    for line in blob.splitlines(keepends=True):
        if line.startswith((b'formal ',b'certificate ')):
            r,kind,a,b=line.decode().split(' ',3)
            if kind=='NSS':
                need(r not in nss and a in ('mapped_validated','unmapped_source_validated') and re.fullmatch('[a-f0-9]{64}',b.strip()))
                nss[r]=(a,b.strip())
                continue
            z=json.loads(b)
            if kind=='CLOSED':
                need(nss[r][1]==z['nss'])
                closed.add(r)
            elif kind=='START':
                v=z['proof']
                need(v['net']==v['available']-v['reserved']>=16*2**30 and v['credit']==0 and v['cpu']['ready'])
                need(v['free']>=12288+v['growth'] and v['bytes']>=8*2**30 and v['inodes']>=12000)
                if v['c_phase']=='active':
                    need(v['s08']=='between' and v['reserved']==24*2**30 and v['bytes']>=16*2**30 and v['inodes']>=24000)
                    need(v['last_free_mib']>=12288+max(v['growth'],12288-v['last_c_mib']))
                    c=v['c_commit']
                    limits=[(750,447736),(1500,862783),(2250,1278746),(3000,1676084),(3750,2080472),(4500,2453054),(5250,2831483),(5858,3150786)]
                    need(c['actions']<c['charged_to']==next(n for w,n in limits if c['windows']<w))
                    need(3150786-c['charged_to']>=(540000 if r=='formal' else 1800000))
                else:
                    need(v['c_phase']=='returned' and v['s08']=='released' and v['reserved']==0 and re.fullmatch('[a-f0-9]{64}',v['return_digest']))
        rows.append(line)
    need(set(nss)==closed)
    payload=b''.join(rows)
    result=scope['receive'](payload,h(payload),raw,GRANT,'07')
    if result['chain_exit']=='0':need(result['exit']=='0' and result['pair'])
    if result.get('last_wait',{} ) and result['last_wait']['c_phase']=='waiting_s08':
        result['last_wait'].pop('gpu_plan_mib',None)
    result.update(receipt=out,nss=nss)
    return result
if __name__=='__main__':
    print(json.dumps(verify(*sys.argv[1:]),sort_keys=True,allow_nan=False))
