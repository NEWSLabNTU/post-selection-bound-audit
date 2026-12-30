# Administrative signatures and source lines only. No program is imported.
from pathlib import Path
import hashlib,sys,json
def sha(b):return hashlib.sha256(b).hexdigest()
def check(k,a,b):
    print(k,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
def own():return sha(Path(__file__).read_bytes())
check('before',own(),sys.argv[1])
pins={"13":["cl_mainline_coord_resume_20261226\\takeover\\OWNER_1308_20261226.txt","e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"],"27":["cl_mainline_operations_20261222\\REVIEW_RELEASE_07.tsv","36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"],"1800":["cl635_skills_release_active\\DISPATCH_CHECK_DISCIPLINE_v4.md","32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"],"2191":["cl_mainline_coord_resume_20261226\\takeover\\records\\owner_vram27.json","347c01cb5b278549abc4bcb532bde2b871c06510007b59b7269a71d7e97d10bd"],"2192":["cl_mainline_coord_resume_20261226\\takeover\\RESOURCE_RULE_VRAM_20261227.md","e87c9f384685e6c5726134c8d26045d51f2b19fb915a09e065db61658762c620"],"2193":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RESOURCE_RULE_VRAM_20261227.txt","7b14c36ca3dd3a808afb270eceb017f18a38d692d038d0c731b75096c66f512e"],"2400":["cl_mainline_second_use_20261226\\NOTE_TO_COORDINATOR_MTR_NUPLAN_TWO_CHECKS_20261227.md","329dceab3340a7a3b285ff2b3b125e73f320325ab9f5b7e4308f23b8b7b47595"],"2401":["cl_mainline_second_use_20261226\\CLAIMS_NOTE_TO_COORDINATOR_MTR_NUPLAN_TWO_CHECKS_20261227.txt","89bc7d5c3f6f40458413b6b58d0ba1ebb0957a3f22bb7b50dbe715bbe92e3d96"],"2402":["cl_mainline_coord_resume_20261226\\takeover\\records\\owner_two118_27.json","eb5e4193b3e2fcdad1c4c26efe71e26eb3e5f79c293198e47906a192386b2bc1"],"2403":["cl1332_mtr_nuplan_118\\exec\\REPORT_MTR_NUPLAN08_LEDGERS_118_20261226_r2.md","2c0e4bda4698c4ddd7edc39032ace166f3711eb41dfd667d0bd4668489a7a0e7"],"2404":["cl1332_mtr_nuplan_118\\exec\\PAGE_MTR_NUPLAN08_PRODUCTION_INPUTS_20261225.md","32cc40eafc56e1730499f85e952154b02aed57f2464b72d15c81a9530b8bd5e4"],"2405":["cl1332_mtr_nuplan_118\\exec\\WALK_MTR_NUPLAN_HELDOUT_20261225_r2.md","7adefbf80f80fe0c14a836c785dda13177f34f435b7189b5ac3ed7bde4008ac4"],"2408":["cl1332_mtr_nuplan_118\\exec\\CLAIMS_REPORT_MTR_NUPLAN08_LEDGERS_118_20261226_r2.txt","b81863d2a71a084084035e2b2abe292c39f9a06c11a76607d68ef7c33a1bb9b8"],"2409":["cl1332_mtr_nuplan_118\\exec\\CLAIMS_PAGE_MTR_NUPLAN08_PRODUCTION_INPUTS_20261225.txt","ae724b3b11944c469bf0303c8b1fa46de95a80c96787ddbf07fcc97abe62c44f"],"2410":["cl1332_mtr_nuplan_118\\exec\\CLAIMS_WALK_MTR_NUPLAN_HELDOUT_20261225_r2.txt","bb352833d69a952c213787c58ffd1ad17a4306e35fb7f444b1c31a1ab82a01db"],"2411":["cl_mainline_coord_resume_20261226\\takeover\\RECEIPT_NUPLAN08_AFTER_EXIT_20261226.md","f65e511acc61c1e51560b20a76213f0257dd8170866ad54317f0f2a0da79daca"],"2412":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RECEIPT_NUPLAN08_AFTER_EXIT_20261226.txt","1e9f7be0e0b3e4a948aa3d60df57e7274be601f3522a7afc537fc70b5ea1ab9f"],"2413":["cl1332_mtr_nuplan_118\\exec\\REPORT_MTR_NUPLAN07_LEDGERS_118_20261224_r2.md","5072027865c0d9db633a54d9e28a41c7666e60ac113148dc33ebc798af8cbd14"],"2414":["cl1332_mtr_nuplan_118\\exec\\CLAIMS_REPORT_MTR_NUPLAN07_LEDGERS_118_20261224_r2.txt","538970b31abe55dd58ab5c8461a279bc3e2f68ec9ccd59e43abfe3ecf80f47b7"]}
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

for i,j in [(2192,2193),(2400,2401),(2403,2408),(2404,2409),(2405,2410),(2411,2412),(2413,2414)]:
    s=lines(j)
    check('receipt:'+str(i),s[1].split()[-1],pins[str(i)][1])
    check('result:'+str(i),s[-2:],['flags: 0','RESULT: PASS'])
d=json.loads(buf[2402]);check('thread',d['thread'],'01a2920b-47dc-7981-b42b-9c08a501e3d5')
check('owner message',d['item']['id'],'01a2b818-8e7c-7430-bfe5-5fe91f2487fb')
check('role',d['item']['type'],'userMessage')
q=json.loads(d['item']['content'][0]['text'].splitlines()[1])[0]
check('question',q['question'],'我建议两项都排。118 便条第 5 行把这次新用卡留给你决定，跨会话转发也须本人同意。是否由我代转统筹，安排 MTR nuPlan 07 固定样本双卡对照和 08 剩余无标签核对？已排不重复，不批正式留出、评分或接标签。')
check('answer',q['answer'],'同意，代转两项无标签工作')
mark(13,4,'MTR nuPlan');mark(2192,7,'允许共卡')
mark(2403,95,'T1、T2、T4');mark(2403,96,'打乱周围车的槽位次序');mark(2403,97,'装批比较回执')
mark(2403,104,'07 的两张卡对照还没做');mark(2404,26,'正式、证书各 18,832 个动作');mark(2405,176,'07 还没有');mark(2411,7,'11 片和两项总退出收齐')
check('after',own(),sys.argv[1])
print('RESULT: PASS')
