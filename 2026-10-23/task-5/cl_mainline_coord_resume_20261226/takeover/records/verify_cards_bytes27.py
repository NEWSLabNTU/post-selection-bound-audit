# Administrative signatures and source lines only. No program is imported.
from pathlib import Path
import hashlib,sys,json
def sha(b):return hashlib.sha256(b).hexdigest()
def check(k,a,b):
    print(k,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
def own():return sha(Path(__file__).read_bytes())
check('before',own(),sys.argv[1])
pins={"13":["cl_mainline_coord_resume_20261226\\takeover\\OWNER_1308_20261226.txt","e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"],"27":["cl_mainline_operations_20261222\\REVIEW_RELEASE_07.tsv","36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"],"1800":["cl635_skills_release_active\\DISPATCH_CHECK_DISCIPLINE_v4.md","32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"],"1925":["cl131_post_seed2_tools\\phase_b\\ssh_log.py","a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"],"1936":["cl_mainline_coord_resume_20261226\\takeover\\W4ID241_DENSE_ORIGINAL_CUSTODY_PC_20261227.md","f6367bcf92e477f84e88f068ca933e1ce6bf084b1aef1be9a5c5264f52ce5ebe"],"1937":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_W4ID241_DENSE_ORIGINAL_CUSTODY_PC_20261227.txt","3575fbdc843f689f51b9c3452d562061beb61b4819d08e00e5d6ec0662c8089b"],"1996":["cl_mainline_coord_resume_20261226\\takeover\\RECEIPT_WOMD_FIRST_ID_241_20261227.md","b4344e450048d7c8b57ed836ce0a34e6b49f3d53d32abcd71d7380703b752b9d"],"1997":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RECEIPT_WOMD_FIRST_ID_241_20261227.txt","e58dce4f8d49ae319df0169972d3ada822c34bd7c8165582992b8a211e64bcac"],"2000":["cl_mainline_second_use_20261226\\NOTE_TO_COORDINATOR_CARDS_AND_AUXILIARY_20261227.md","a6d50594ede8e7d8341a821b55bf0420d3d4dd116ff2ffa73db2af07d1195bed"],"2001":["cl_mainline_second_use_20261226\\CLAIMS_NOTE_TO_COORDINATOR_CARDS_AND_AUXILIARY_20261227.txt","76d43cf2aa400f1393f121a87c34245e4f3479a935af3ef64fcbc400051ed819"],"2002":["cl_mainline_coord_resume_20261226\\takeover\\records\\owner_cards_bytes27.json","cf03f1734c296e9f5b86554185a0319675f26ae47e2fd8540b90dcf6bef6614f"],"2003":["cl_mainline_coord_resume_20261226\\takeover\\FOUR_ROLES_20261226_2030.md","5b9ba0f91ea9ee891d52cb8e6b730a9d8fbcf0e9332acff142e4dc23bd15ce4b"],"2004":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_FOUR_ROLES_20261226_2030.txt","0b7ea5efcc006415490dc0f1c6dc57a99c7259a5841e385d1f4fb1fbd025f42d"],"2005":["cl1173_gate_wf_womd_s07_later_chain_complete\\GATE_CL1173_WF_WOMD_S07_LATER_CHAIN_COMPLETE.md","44eec1fbd37b3e187402280510aeb299ccd8d64b6197de318bd316e7cf80597d"],"2006":["cl1306_keyan10\\SUMMARY_CL1306.md","a634a7b58800ddf030aa95dd8694c655c1ad5e017b5747e4b7f087181bc64b99"],"2007":["cl1315_keyan10\\SUMMARY_CL1315_r2.md","01fd1fb5ae40ac2e47bac9f49d2f05233b2a7af2149c2133cf58a3dd8ddaf8bc"],"2008":["cl_mainline_coord_resume_20261226\\takeover\\records\\roles_cards_bytes27.json","e3964813a481df24701e8ca3f45484fc7c8cbdf6fadb11514821d1bac56f0f55"]}
buf={}
for i,(f,h) in pins.items():
    b=Path(f).read_bytes()
    check(i,sha(b),h)
    buf[int(i)]=b
def lines(k):
    return buf[k].decode('utf-8-sig').strip().splitlines()
def rc(k):
    s=lines(k+1)
    check('receipt:'+str(k),s[1].split()[-1],pins[str(k)][1])
    check('result:'+str(k),s[-2:],['flags: 0','RESULT: PASS'])
def mark(i,l,term):
    check(str(i)+':'+str(l)+' '+term,term in buf[i].decode('utf-8-sig').splitlines()[l-1],True)
for n in (1936,1996,2000,2003):rc(n)
import re
u=json.loads(buf[2002])
check("owner",u["userMessage"],"01a2b7ee-d8da-7fc0-bdd6-6243cd6a45dc")
requests=json.loads(u["raw"].strip().splitlines()[1])
check("two separate grants", [r['answer'] for r in requests],["同意，代转这次只读清点","同意，限上述字节核对并代转"])
for k,terms in enumerate([["原岗只读核对卡和磁盘余量","存在性和既有回执","不读标签或封存内容","不启动实验，不占卡"],["各原保管岗在原域","非标签账本、特征、折、供窗表和配置","不解析、不导出内容","不碰标签或混存标签的文件","无历史摘要一律记未核"]]):
    for term in terms:check(term,term in requests[k]["question"],True)
for i,l,x in [(13,4,"资源和验收你代批"),(2000,36,"GPU1"),(2000,41,"封存件在不在"),(2000,50,"修改时间"),(2005,17,"11 段都结束"),(2006,47,"39/39"),(2007,13,"288 片"),(1996,5,"九个固定源码")]:mark(i,l,x)
roles=json.loads(buf[2008])
check("distinct",len(set(r["id"] for r in roles)),6)
for r in roles:check(r['role']+' snapshot only',r["status"],"completed")
check("end",own(),sys.argv[1])
print("RESULT: PASS")
