from pathlib import Path
from hashlib import sha256
import sys,json,re,ast
def sha(b): return sha256(b).hexdigest()
def check(key,actual,expected):
    print(key, 'observed',actual,'expected',expected,flush=True)
    if type(actual)!=type(expected) or actual!=expected:raise SystemExit(1)
script=Path(__file__)
check("self",sha(script.read_bytes()),sys.argv[1])
pins={
 "5520": [
  "cl_mainline_mtr_nuplan_heldout_20261225/DECISION_MTR_NUPLAN08_AND_HELDOUT_PATH_20261229.md",
  "730d7f168c8367a0fe650b5f34c12372a977ed456329e540aa028df125026dd1"
 ],
 "5521": [
  "cl_mainline_mtr_nuplan_heldout_20261225/CLAIMS_DECISION_MTR_NUPLAN08_AND_HELDOUT_PATH_20261229_2.txt",
  "facc0b1f41a0cec0f92c1759f5fb219c3f7de4744d9aa00e24cdd815cfcfbb69"
 ],
 "5525": [
  "cl_mainline_coord_resume_20261226\\takeover\\OWNER_MTR_08_SIGN_29M.txt",
  "2dc269c712b500dd745d28e218f68949fead82ac8913a4082b24cfae727ba9a3"
 ],
 "5526": [
  "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_MTR_08_HELDOUT_29M.md",
  "7a64e249438b94d73cc20c528bbcd6f5555f37e0e6e7b4388cb59ce1168d12ff"
 ],
 "5527": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_MTR_08_HELDOUT_29M.txt",
  "e790d9afb351eb60b725a18eea5f577d33f17e52fd0fa33a87a292b393529ebe"
 ],
 "5603": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/request_ab_once.sh",
  "00015020b3acb09f0a1227e2a737bbbc389ae704594c07c067e6709e6eb6727d"
 ],
 "5613": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/check_ab_envelope_29m.txt",
  "63fc1619d39a2db4bc9bb9a43b56d38c1dfe10d261ea37248ae35b65801fe5cf"
 ],
 "5622": [
  "cl_mainline_coord_resume_20261226\\takeover\\EXECUTE_AB_AUX_29M_r3.md",
  "690404ba7e54af3d63ca1e6a7b62c07944dab4c2e4e0fe87f59c344fed741232"
 ],
 "5623": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_EXECUTE_AB_AUX_29M_r3.txt",
  "16f27ffedaa39e6a0bf7b3f9127f2b6e333bffb995944c36171272f22a06b713"
 ],
 "5650": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/HANDOFF_NDP_P12_29M.md",
  "99aac36bb0cdda158c9417a7cfb7370dde9159b729ce1037f6b0a26726ca2498"
 ],
 "5651": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/CLAIMS_HANDOFF_NDP_P12_29M.txt",
  "ad3eff1faa6b59c363361512c77392790bcbb11d11deed8ad89486b470ad15c9"
 ],
 "5652": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/records/admin_ab_site.json",
  "9bbf3045022a3d5a6f6d98f2caa8a1338b8577cd4ee828b386b56ae62f8cccf2"
 ],
 "5653": [
  "cl436_womd_reader_implementation/s12/records/aux_29l_envelope/records/claimed_ab_site.json",
  "af0aabde7232692bb07acc85394600255510afe621c4d73a4bca23bd2217ab37"
 ],
 "5654": [
  "cl1332_mtr_nuplan_118/dev08_29m/PLAN_29M.md",
  "f20d7584d41648ec77984587fa88e7a5b4677822f87a246bad47c076483f8866"
 ],
 "5655": [
  "cl1332_mtr_nuplan_118/dev08_29m/CLAIMS_PLAN_29M.txt",
  "4ed6a5fabb078bceed05339ebc444f88855c2a14bab31c8905d6b260968cb5d5"
 ],
 "5656": [
  "cl1332_mtr_nuplan_118/dev08_29m/ORDER_08.in.json",
  "0ef91878945e1eb6cbcd351dfdaf17a9f8b86f9a43f257d258f29e9483448c0c"
 ],
 "5657": [
  "cl1332_mtr_nuplan_118/dev08_29m/PACKING_08.in.json",
  "6c2112db4a62528cf5f65f5e0a16e3f6a1584da7a35bbc93e9b774a64c7041db"
 ],
 "5658": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12814_10.4.42.241/meta.json",
  "05949dbfb1421c382ad3537329356500860d5096a8d4871ae24f0ca411cebe0e"
 ],
 "5659": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12814_10.4.42.241/stdout.txt",
  "0f9cc6184cdea852e9d364b6365fbd644995aa581f7931daa926b4e7dd8fd00f"
 ],
 "5660": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12814_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "5661": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12814_10.4.42.241/request.txt",
  "1a0abfb0377d739cedb03d7772ed03a1acb149e4ce67a2249b19c99ae682344c"
 ],
 "5662": [
  "cl1332_mtr_nuplan_118/dev08_29m/RECORD_DEV08_29M.txt",
  "97e273f838452bd70040e48b7e811f139f2d6d31b585e24365cc78b756aa63ab"
 ],
 "5663": [
  "cl1332_mtr_nuplan_118/dev08_29m/records/build_29m.txt",
  "6dbcfced1ee5149f39018f88dd4ed82774b02d9275859b5116095b9d79b7f133"
 ],
 "5664": [
  "cl1332_mtr_nuplan_118/dev08_29m/records/readback_29m.txt",
  "c3b974ad4736fbe20582bc004b50a6601b7d5f7f132bad24cd02f3713a277efa"
 ]
}
v={}
for k,(file,h) in pins.items():
    data=Path(file).read_bytes()
    check("C"+k,sha(data),h)
    v[int(k)]=data.decode('utf-8-sig').replace('\r\n','\n')
def pair(i):
    lines=v[i+1].strip().splitlines()
    check('filled C'+str(i),lines[1],'draft sha256 after fill: '+pins[str(i)][1])
    check('pass C'+str(i),lines[-1],'RESULT: PASS')

for j in [5520,5526,5622,5650,5654]:pair(j)

r=json.loads(v[5658])
check('original request',sha(v[5661].encode()),pins['5603'][1])
check('spent',json.loads(v[5653]),dict(order='AUX29L-AB01',sha=pins['5603'][1]))
check('meta',r,dict(n=12814,host='10.4.42.241',rc=0,request_sha256=pins['5603'][1],start="2026-12-29T12:38:57+08:00",end="2026-12-29T12:39:11+08:00",stdout_sha256=pins["5659"][1],stderr_sha256=pins["5660"][1]))
check('admin',json.loads(v[5652]),dict(n=r['n'],start=r['start'],end=r['end'],host=r['host'],order='AUX29L-AB01',rc=0,request=pins['5603'][1],state='STORED'))
check('stdout',v[5659],'AUX29L-AB01 STORED\n')
check('stderr',v[5660],'')

for i,tag,ln in [(5656,'ORDER',37),(5657,'PACKING',41)]:
    d=json.loads(v[i])
    check(tag+' binding',[d['split'],d['seed'],d['number'],d['line'],d['section'],d['state']],['dev',20261008,'08',ln,3,'PC_ONLY_INCOMPLETE'])
    check(tag+' authority',d['authority'],dict(minimum_usability_gate=None,scoring=None))
    s=d[tag+'_OWNER']['signed']
    for k,j in [('judgement',5520),('record',5662),('words',5525)]:
        check(tag+' '+k,s[k]['sha256'],pins[str(j)][1])
    sentence=v[5520].splitlines()[ln-1][2:]
    check(tag+' verbatim',d[tag+'_RULING']['rationale']==sentence and v[5662].count(sentence)==1,True)
for i in (5663,5664):
    check('accept '+str(i),v[i].strip().splitlines()[-1],'RESULT: PASS')

check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
