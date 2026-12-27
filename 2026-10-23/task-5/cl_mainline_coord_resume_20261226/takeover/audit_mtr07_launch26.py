"""Administrative PC evidence only, 07 launch. Does not open label files, protected records or a station."""
from datetime import datetime as DT
from pathlib import Path
from hashlib import sha256
import json, re
pins={
 "C03": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\run1_1226_pc\\shards.sh",
  "fbbf78e4df21334efeb6adfe65211a2f5aa4e584b2258ba46b16b7edc9f9c74c"
 ],
 "C04": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\run1_1226_pc\\compare_shards.py",
  "8ae97d0377c3302071df9125674d1591d954711ce07b378c046d5114280cb3a6"
 ],
 "C12": [
  "cl131_post_seed2_tools\\phase_b\\ssh_log.py",
  "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
 ],
 "C39": [
  "cl131_post_seed2_tools\\phase_b\\ssh_log\\12691_10.4.42.241\\stdout.txt",
  "f5ea4c0c0a99e6b4870f48433c43ec9a78afb503fee48b16927f9b2343d924df"
 ],
 "C59": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\pc_prep_1226_b\\admin241.sh",
  "b95a92b251e1dd83cb2602b0281c77a6b6cf0602819f41184e83c39a0b66bc99"
 ],
 "C67": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\run1_1226_pc\\carrier26_r2.py",
  "f74b2efbf96230118428301fca1eaf446010cded0e5dfe3259ddeef95587f228"
 ],
 "C69": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\run1_1226_pc\\after06.sh",
  "940a41ae501e946f9ee73a8c7383b84b7bb50049717ae952451b4d94e15e6f16"
 ],
 "C92": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\run1_1226_pc\\RELEASE.json",
  "c03926121d22c94164fa4a17975b1982fde2dbefec9bd0f6593d9dd0c54f30c9"
 ],
 "C112": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\run1_1226_pc\\active07.sh",
  "4040209770bec8c5d2b6a8dcfa1baa5b2726d35b2984580761383b236c878163"
 ],
 "C120": [
  "cl131_post_seed2_tools\\phase_b\\ssh_log\\12706_10.4.42.241\\stdout.txt",
  "d3d5cc2dfa31a3afbafedcc4b81f558b020838ba94fc32dcca4eb887d610728f"
 ],
 "C130": [
  "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_MTR_WOMD_AFTER06_20261226.md",
  "106d0ae25416dd3a3ce7a769106cc55a855f3882c206e983d05ace30594112ff"
 ],
 "C131": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_MTR_WOMD_AFTER06_20261226.txt",
  "687bd470af65b1a5e9dd049fde1ac444151ca2f6daa6e341c87fb4828fa517a9"
 ],
 "C132": [
  "cl_mainline_coord_resume_20261226\\takeover\\RECEIPT_MTR_WOMD_DONOR_SUPP02_20261226.md",
  "b396f77a1e747ff8ef125e117463330f8709a9e5e8d9cd7edb02fafa835a6a6d"
 ],
 "C133": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RECEIPT_MTR_WOMD_DONOR_SUPP02_20261226.txt",
  "1518795cf47d34f98aada56ec77b27dffc449292bb7d2df5c01956178c242f1a"
 ],
 "C140": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\run1_1226_pc\\records\\a06bind.txt",
  "3f56df8f2d3ad4e5a24090d5708e6a832ebf747b8a0537c5577461d88aea381a"
 ],
 "C141": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\run1_1226_pc\\records\\a06ready.txt",
  "ebfe27d540df7f5658834621b9dca35f252ef274b43bd9a84a4c5ac6b04326ce"
 ],
 "C142": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\run1_1226_pc\\records\\a06guard.txt",
  "6d2288a4d8e075bf51c5f53f216bef8751884b8bb1c77df92d4af90ec0dcbfe5"
 ],
 "C143": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\run1_1226_pc\\records\\compare12718.txt",
  "dabee082e0547983f6ab1b2b59e9a99d9ae585f5c4ce4b9726da474fcb91b227"
 ],
 "C144": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\run1_1226_pc\\records\\wire_shards.sh_0003.txt",
  "7ecbb73db099527633b06d4c720f7a25bc4ced9f38cd1f7d3685b943eb6f97ca"
 ],
 "C145": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\run1_1226_pc\\records\\wire_after06.sh_once.txt",
  "4b53011078f44edf11b45f981c809d87cec7e37cb1cd307198d861b5e1c1aea6"
 ],
 "C146": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\run1_1226_pc\\records\\wire_active07.sh_0001.txt",
  "e40b8bdb83bf7209530a3d90fc2e7332f18e9a17d9419e869544c5ac810c83b4"
 ],
 "C150": [
  "cl131_post_seed2_tools\\phase_b\\ssh_log\\12717_10.4.42.241\\meta.json",
  "891c92bf81347b4deaf4215a2ee7bdf5065a23017b4e3ab8ea8c9f22472ab970"
 ],
 "C151": [
  "cl131_post_seed2_tools\\phase_b\\ssh_log\\12717_10.4.42.241\\stdout.txt",
  "efcc2e1d1dcd0778424b2f03fc5a0f6131d5e39cdd8674cf92a1716239c93481"
 ],
 "C152": [
  "cl131_post_seed2_tools\\phase_b\\ssh_log\\12718_10.4.42.241\\meta.json",
  "b8bb5fbff9dcea38ccd3ed46f9722d02b6c451ce2d572ca7e2e0b2aec768934f"
 ],
 "C153": [
  "cl131_post_seed2_tools\\phase_b\\ssh_log\\12718_10.4.42.241\\stdout.txt",
  "204d1ebf02f99cd78760c766f162dace1c1cb9bbbe071acca4cc520d7464bc96"
 ],
 "C154": [
  "cl131_post_seed2_tools\\phase_b\\ssh_log\\12719_10.4.42.241\\meta.json",
  "c0e2c40dc2377ba321f47c759ed8f66347f1ea416a99056e11f98ff755397234"
 ],
 "C155": [
  "cl131_post_seed2_tools\\phase_b\\ssh_log\\12719_10.4.42.241\\stdout.txt",
  "5ae7b726f50e6526dccfbbb97245888c1cb812b20625b1dc5e87798fdfebe2a7"
 ],
 "C156": [
  "cl131_post_seed2_tools\\phase_b\\ssh_log\\12720_10.4.42.241\\meta.json",
  "45fb1898c426d1285e2731e0a38ec3f13f35515d4a25437211ad9f02b1fc9346"
 ],
 "C157": [
  "cl131_post_seed2_tools\\phase_b\\ssh_log\\12720_10.4.42.241\\stdout.txt",
  "be92963486c60e445ba8bb6eae2bd0020760650b466db2256c424881cfc2b54c"
 ]
}
def eq(tag,x,y):
    print(tag,'actual',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
b={}
for k,(p,h) in pins.items():
    b[k]=Path(p).read_bytes()
    eq(k+' '+p,sha256(b[k]).hexdigest(),h)
for n in (130,132):
    rows=b['C'+str(n+1)].decode().splitlines()
    eq(str(n)+' receipt',(rows[1],rows[-1]),('draft sha256 after fill: '+pins['C'+str(n)][1],'RESULT: PASS'))
last=None
for i,k in enumerate(['C59','C03','C69','C112']):
    m='C'+str(150+i*2)
    dest=Path(pins[m][0]).parent
    j=json.loads(b[m])
    eq('host/n/rc/request',(j['host'],j['n'],j['rc'],j['request_sha256']),('10.4.42.241',12717+i,0,pins[k][1]))
    eq('request normalized',(dest/'request.txt').read_bytes().replace(b'\r\n',b'\n')==b[k].replace(b'\r\n',b'\n'),True)
    eq('out',j['stdout_sha256'],pins['C'+str(151+i*2)][1])
    eq('err and tag',((dest/'stderr.txt').read_bytes(),j['stderr_sha256']),(b'',sha256(b'').hexdigest()))
    a,z=[DT.fromisoformat(j[x]) for x in ('start','end')]
    eq('order '+str(a)+' to '+str(z),a<=z and (last is None or a>=last),True)
    last=z
s=b['C151'].decode()
eq('no duplicate','same_uid_run_count 0 expected 0' in s,True)
for path in ['/home','/mnt/evo']:
    x=int(re.search('volume '+path+r' .*?available_bytes (\d+)',s)[1])
    eq(path+' '+str(x)+' >=20 GB',x>=20000000000,True)
free=list(map(int,re.findall(r"MemAvailable:': (\d+)",s)))
eq('two samples >=24 GB '+str(free),len(free)==2 and min(free)>=24000000000,True)
eq('paging',"swap_delta_pages {'pswpin': 0, 'pswpout': 0}" in s,True)
refs=[json.loads(b[k].splitlines()[1]) for k in ['C39','C120','C153']]
eq('shard identity',all(x['release']==pins['C92'][1] and x['kind']=='stat_only_v1' for x in refs),True)
eq('ordered refs',refs[0]['at_ns']<refs[1]['at_ns']<refs[2]['at_ns'],True)
for x in refs: eq('member keys',sorted(x['by_arm']),sorted(str(a)+'_'+u for a in range(20261006,20261009) for u in ('F','C','O','O_CERT')))
for name,pair in refs[0]['by_arm'].items():
    eq(name,[r['by_arm'][name] for r in refs],[[5858,pair[1]]]*3)
eq('guard','run mentions observed [160, 161] expected [160, 161]' in b['C142'].decode(),True)
eq('order',b['C155'].decode().splitlines()[-1],'tmux submitted only; require parent.txt evidence all '+pins['C92'][1])
x=b['C157'].decode().splitlines()[-1]
eq('active',x,'20261007 2026-12-26T22:11:56+0800 parent 2264655 (87656809, [9, 10, 12, 13, 14, 19, 20, 23]) child 2264710 (87656967, [9, 10, 12, 13, 14, 19, 20, 23])')
print('PASS pins',len(pins),'and four admin receipts. Launch only.')
