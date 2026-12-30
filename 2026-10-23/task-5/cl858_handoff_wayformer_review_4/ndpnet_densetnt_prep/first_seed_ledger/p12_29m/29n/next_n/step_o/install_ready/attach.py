"""Generate the access appendix in its owner's held domain. No network or command issue."""
from pathlib import Path
from hashlib import sha256
import json,sys
D=Path(__file__).resolve().parent
T=D.parents[7]
P=D.parent/'preflight'
K=T/'cl_mainline_coord_resume_20261226/takeover'
def rel(p):return 'T5\\'+str(p.relative_to(T))
def generate(wrapper,log):
    top=wrapper.parent
    req=top/'install55.sh'
    items=[(wrapper,'a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2'),
       (req,'994f1fe57b47214547c6b7d4183639c86f91e584e7b87fa698b6dd752c8ff374'),
       (P/'hold.ps1','86af900254369e16782c251ab5a24c9e625129f81040656ff477fe22d5a717ce'),
       (D/'dispatch_live.ps1','f6a3d5aef511e93700cbd474faf366b5e5c9b7c18519579e899ebfcaaaf8fb6a'),
       (D/'issuer_order.py','4721322059968da857da33aa989940f9ef45cb58da6da494169b1bfde76e7c8d'),
       (D/'local_bound.py','786ec4a82874e1c4f0b8a6618be071fd97531c98881578343de109059a55f30c'),
       (D/'contact.py','be6c22a1a813633368110aae8987004f4faffaf0ebfe89b06143355b1332ecf9'),
       (P/'software.zip','5c7f00be25149fde47ace85ac0267ed803e605296e7f3a5bc6718f1684d8e36f'),
       (P/'SOFTWARE.tsv','8fd6955efcbfcf06b48fab843cfd7e573ed0fe2263f9e378ed80937e6eec2790'),
       (P/'software.py','cf3cf1619907ab587661d555ebf78f4cf19caec0dd6967811415e30b8ae7bc82'),
       (K/'PACKAGE_CONTACT_29O.md','e04f6b1433b7f389ad0faa68da4f82dd35df73df2b3aa5e1727c6241206b2fca'),
       (K/'P12_AUDIT_29O.md','a50a4ce6db4d5acfd6ac6085fae9cdbdc2e576f13bd6addf68499d784da97c13')]
    claims=[]
    access=[]
    for i,(p,h) in enumerate(items,1):
        if p.resolve()!=p or sha256(p.read_bytes()).hexdigest()!=h:raise ValueError('changed')
        host='241' if i==2 else 'pc'
        claims.append('C%d | %s | %s | %s'%(i,'exec' if i<=7 else 'sha',rel(p),h))
        access.append('CHECK | pc | '+rel(p))
        if i<=7:access.append('RUN | '+host+' | '+rel(p))
    for q in ('/home/thsxw/cl131/','/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/'):
        access.extend(['READ | pc | '+q+' # literal only','NOWRITE | pc | '+q+' # ssh_log.py:12,35-59 constant only [C1]'])
    for q in ('/home','/home/thsxw','/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python','/dev/null'):
        access.extend(['READ | 241 | '+q,'NOWRITE | 241 | '+q+' # install55.sh:1-93 anchor or interpreter, explicit new child only [C2]'])
    access+=['READ | 241 | /home/thsxw/P12_ND_29O01','WRITE | 241 | /home/thsxw/P12_ND_29O01',
             'READ | pc | '+rel(top),'CHECK | pc | '+rel(top/'binding'),'CHECK | pc | '+rel(top/'exclusive'),
             'READ | pc | '+rel(log),'WRITE | pc | '+rel(log),'WRITE | pc | '+rel(top/'ND29O-SW01.consumed'),
             'WRITE | pc | '+rel(top/'ACCESS_ND.md'),'WRITE | pc | '+rel(top/'CLAIMS_ACCESS_ND.txt'),
             'WRITE | pc | '+rel(top/'gate-output.txt'),'WRITE | pc | '+rel(top/'draft.pin'),
             'READ | pc | '+rel(K)+' # only independently named order and receipt',
             'FORBID | pc | T5\\cl131_post_seed2_tools\\phase_b\\ssh_log']
    fence=chr(96)*3
    doc=['# ND29O-SW01 private access annex [C11][C12]','Tier 1 - request review only [C11]','Action: none',
         '{{NOW}} Taipei. No deployment authority. Only a later independently delivered order with a matching adjacent v6 receipt and a live interval can release the one use [C4][C5][C11].',
         'Original held domain, alias ND29O-local, next local instance number 1. The lock and chain span local validation, external approval check, exclusive marker, invocation and full postcheck. No second attempt after a marker or a nonempty log [C1][C3][C4][C5][C6][C7][C12].',
         'Only the protected wrapper process waits for the SSH command and retains the request, both streams, timing, hashes, exit and index. No business supervisor, input, runtime control or private worker modules. The script starts with device help and checks host, user, interpreter, limits and CPU settings. Exclusive new software tree and full readback only [C1][C2][C8][C9][C10].',
         'SUPERSEDED-OK ssh_log.py Same bytes as C3895. The two remove-check literals are not access grants. No other wrapper or shared log [C1][C12].',
         fence+'text','python -I -B -X utf8 "'+str(wrapper)+'" 10.4.42.241 --script "'+str(req)+'" --timeout 180',fence,
         fence+'access',*access,fence,fence+'claims',*claims,fence]
    b=('\n'.join(doc)+'\n').encode('utf8')
    with (top/'ACCESS_ND.md').open('xb') as f:f.write(b)
    with (top/'draft.pin').open('xb') as f:f.write(sha256(b).hexdigest().encode())
if __name__=='__main__':
    try:generate(*map(Path,json.load(sys.stdin)))
    except BaseException:sys.exit(1)
