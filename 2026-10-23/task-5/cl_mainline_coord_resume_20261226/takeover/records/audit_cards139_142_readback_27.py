# Administrative signatures and source lines only. No program is imported.
from pathlib import Path
import hashlib,sys,json
def sha(b):return hashlib.sha256(b).hexdigest()
def check(k,a,b):
    print(k,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
def own():return sha(Path(__file__).read_bytes())
check('before',own(),sys.argv[1])
pins={"2016":["cl471_wayformer_training\\remote\\ssh142.py","03269fe1a22f6dc1e8cdea8f7506f6be4ab5ed72ee54b70ab80379023748dc2d"],"2020":["cl1331_wf_nuplan_142\\card27_pc01\\card27_142.sh","df59daa9969319b4edcd2362a6a84790dbbe01b65e9dead2a14e0ad8c6780f96"],"2024":["cl_mainline_coord_resume_20261226\\takeover\\ORDER_CARD27_142_20261227.md","5cd0f92e06a49a6699295db2a042f448b7d5730d657f9b008d36b378df6114c9"],"2025":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_ORDER_CARD27_142_20261227.txt","d72d83a54f9b95148511da83fce50cc1c8bb13587c660a5a2cb5be88914393a9"],"2026":["cl_mainline_coord_resume_20261226\\takeover\\records\\sent_ORDER_CARD27_142_20261227.json","ea9ec35502b5967a2ccb1769e20c17a196d31829dbdcbe281cd49f3480ac4558"],"2032":["cl_mainline_coord_resume_20261226\\takeover\\RESOLVE_CARD27_142_PC_20261227.md","b928e0812128e2ddc287270356d22d91330508c9c7eead5e521998e278ff5960"],"2033":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RESOLVE_CARD27_142_PC_20261227.txt","c704355aeb1e226674937f78858e95c5f0f96057dc52493b05da15f3f1e00eef"],"2034":["cl_mainline_coord_resume_20261226\\takeover\\records\\sent_RESOLVE_CARD27_142_PC_20261227.json","1afef2a78e2d8c785156ea010fa1e4d064e56d8369f69e1fd3f823004592c3c1"],"2035":["cl1331_wf_nuplan_142\\card27_pc01\\records\\scan_fixed.txt","ff82c0efd92635351a567b2bcea605b92c3438c9b4f60017c6e3ca035b710ee0"],"2036":["cl1331_wf_nuplan_142\\card27_pc01\\syntax142.ps1","db92ca906de87d8c7c0286e1f8a90a533b798a6898c537758a0e7c27b7de5133"],"2037":["cl_mainline_coord_resume_20261226\\takeover\\records\\stop142_sharing27.json","f5e15d902b225c8a10a6059c9fc9d43a2d37a98c67898383a442163660935a87"],"2062":["cl1332_mtr_nuplan_118\\card27_118_pc01\\RESULT_CARD27_118_20261227.md","5720879352af18509676019836f101e5d1e817fbed1e83830533d01978cf4eb5"],"2063":["cl1332_mtr_nuplan_118\\card27_118_pc01\\CLAIMS_RESULT_CARD27_118_20261227.txt","0ae34d0f7142c25ba5a2ad0d85432800b22631cd4f9f590c76532638bda121c6"],"2100":["cl_mainline_coord_resume_20261226\\takeover\\RESOLVE_CARD27_PC_142_B_20261227.md","055daaa87b6e4320735ba32b88a01c6659049dd3465a01d6d56c170bc64675a1"],"2101":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RESOLVE_CARD27_PC_142_B_20261227.txt","4c37f49fac3840524480532ab07879d962861ccca9c9351c82f140c906bc7c37"],"2102":["cl_mainline_coord_resume_20261226\\takeover\\records\\sent_RESOLVE_CARD27_PC_142_B_20261227.json","f8e236bb200aaa2d9b87ae9d236f2265660b0ff45e5c132128fbc326be6b0f51"],"2103":["cl471_wayformer_training\\remote\\ssh142_log\\6185_10.2.15.142\\request.txt","f78fa28ad1398106f978f70ff55d79e0341c091ccdbf3d05a1736794b2674ec0"],"2104":["cl471_wayformer_training\\remote\\ssh142_log\\6185_10.2.15.142\\meta.json","c91825b06259082dd1415c95c0b6e805e29909843ee55266a584a41c21f5a1c9"],"2105":["cl471_wayformer_training\\remote\\ssh142_log\\6185_10.2.15.142\\stdout.txt","3ba2d741c837c870918ba4c3435a69bff054d75d6b4a32a868e70d03b4321917"],"2106":["cl471_wayformer_training\\remote\\ssh142_log\\6185_10.2.15.142\\stderr.txt","e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"],"2120":["cl829_mtr_formal_training_entry\\exec\\pc139_scope_1227\\CARD27_139_RO.txt","c1fbfbab44bc722f83e1ad925e03d7068ad7311620d6e67f682b7294b3ba22aa"],"2121":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\link08prod\\contact08.py","7a9307045cef25467733b7dd8b07f3741735ff408766d916fde02290aa2c5b33"],"2124":["cl829_mtr_formal_training_entry\\exec\\pc139_scope_1227\\CARD27_MT139_DESK_1227.md","c4b9b8afcec15bb81a288535be6a525aa0e9e4e4ee7881b17608a248adc061ac"],"2125":["cl829_mtr_formal_training_entry\\exec\\pc139_scope_1227\\CLAIMS_CARD27_MT139_DESK_1227.txt","9b79b818f3a5303c27f1a7b7eccb020e5b77e942de92d1049f29c6be5eef5d94"],"2129":["cl_mainline_coord_resume_20261226\\takeover\\records\\first139_access27.txt","98a229aae5c622696dcf521110e7290ac6e5fb41482819aac7330cd616a757eb"],"2130":["cl_mainline_coord_resume_20261226\\takeover\\ORDER_CARD27_139_20261227.md","db6dc5a4520f69a62919d3422c8e45db25c936bb94b00885450a607fe5e0afa3"],"2131":["cl_mainline_coord_resume_20261226\\takeover\\ORDER_CARD27_139_20261227_r2.md","169523fdc0c6dd7839ee4a8abf1f161b92838ae15a509f028c945e61e759a155"],"2132":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_ORDER_CARD27_139_20261227_r2.txt","43129dc092aaed2ff2236bacb426212b6908d0ea0e20c357786895898a985a0d"],"2133":["cl_mainline_coord_resume_20261226\\takeover\\records\\sent_ORDER_CARD27_139_20261227_r2.json","f6649c9d846337fad345bbdb5306ed1694361d10200fcb5a7a37abc9e206736b"],"2134":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\link08prod\\card27_139_ro_1227.cmd","c1fbfbab44bc722f83e1ad925e03d7068ad7311620d6e67f682b7294b3ba22aa"],"2135":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\link08prod\\card27_139_ro_1227.input.sha256","cd372fb85148700fa88095e3492d3f9f5beb43e555e5ff26d95f5a6adc36f8e6"],"2136":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\link08prod\\card27_139_ro_1227.out","6110e5e8c58046485faeeb61611ca7868d331a7b460400b6e447bbbfd3808e10"],"2137":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\link08prod\\card27_139_ro_1227.err","e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"],"2138":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\link08prod\\card27_139_ro_1227.status","3806892dcfedf06a80dee29d86ff929a230394546aea0377dc0276adb956d0a5"]}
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

for k in (2032,2062,2100,2124,2131):rc(k)
rc(2024)
check('wire request',buf[2103].replace(b'\r\n',b'\n')==buf[2020].replace(b'\r\n',b'\n'),True)
m=json.loads(buf[2104])
check("host",m['host'],'10.2.15.142')
check("number",m['n'],6185)
check("request",m['request_sha256'],sha(buf[2020]))
check("stdout",m['stdout_sha256'],sha(buf[2105]))
check("stderr",m['stderr_sha256'],sha(buf[2106]))
print("started",m["start"],"ended",m["end"],"rc",m["rc"],"stderr_bytes",len(buf[2106]))
check("ordered",m['start']<=m['end'],True)

check('remote142',(m['rc'],len(buf[2106])),(0,0))
check('142 format',len(lines(2105)),4)
print('142',lines(2105))
check('139 command',sha(buf[2134]),sha(buf[2120]))
check('139 stdin',buf[2135].decode(),sha(b''))
a,b,ec=json.loads(buf[2138])
print('139 times',a,b)
check('139 ordered',a<=b,True)
check('remote139',(ec,len(buf[2137])),(0,0))
o=lines(2136)
check('139 outputs',len(o),4)
check('139 volumes',[(len(t.split()),all(s.isnumeric() for s in t.split())) for t in o[1:]],[(2,True)]*3)
print('139',o)
check('after',own(),sys.argv[1])
print('RESULT: PASS')
