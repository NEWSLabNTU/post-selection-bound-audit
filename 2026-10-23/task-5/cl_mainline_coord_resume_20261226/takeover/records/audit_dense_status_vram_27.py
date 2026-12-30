# Administrative signatures and source lines only. No program is imported.
from pathlib import Path
import hashlib,sys,json
def sha(b):return hashlib.sha256(b).hexdigest()
def check(k,a,b):
    print(k,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
def own():return sha(Path(__file__).read_bytes())
check('before',own(),sys.argv[1])
pins={"2190":["cl_mainline_coord_resume_20261226\\takeover\\records\\permission27.json","c6df700721c26714239144c15b4b2bb371d6dca7a3c15feb7a8f881011addeda"],"2191":["cl_mainline_coord_resume_20261226\\takeover\\records\\owner_vram27.json","347c01cb5b278549abc4bcb532bde2b871c06510007b59b7269a71d7e97d10bd"],"2192":["cl_mainline_coord_resume_20261226\\takeover\\RESOURCE_RULE_VRAM_20261227.md","e87c9f384685e6c5726134c8d26045d51f2b19fb915a09e065db61658762c620"],"2193":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RESOURCE_RULE_VRAM_20261227.txt","7b14c36ca3dd3a808afb270eceb017f18a38d692d038d0c731b75096c66f512e"],"2194":["cl_mainline_coord_resume_20261226\\takeover\\records\\vrule_notice27.json","7303c2a4f8b3b0bacdfb8d1481fdbf17d95cd7f2ab70aa19ddc1846526798112"],"2195":["cl_mainline_coord_resume_20261226\\takeover\\records\\vrule_received27.json","9403ae0d745574eed3b4f33d646ddb6001fb80ad4555cb70ad996b64f2e9973d"],"2200":["cl_mainline_coord_resume_20261226\\takeover\\records\\dense_owner_reply27.json","ba0a57cc0de01cfe4fbd688c08300b1556751cc178c1e6a0ad2eae8b68e8a28e"],"2201":["cl_mainline_coord_resume_20261226\\takeover\\ORDER_CARD27_DENSE118_CUSTODY_20261227.md","29993e0cd5fabcf4f11d48423f6f16b58e5082018602c9873256bf18dbd21c2a"],"2202":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_ORDER_CARD27_DENSE118_CUSTODY_20261227.txt","9c52380f3a97c43081bca63d6ba398d25a61500a3491f213e87d91342032f66f"],"2203":["cl_mainline_coord_resume_20261226\\takeover\\records\\sent_ORDER_CARD27_DENSE118_CUSTODY_20261227.json","e97f9ec289a4ae5a1f687f82b0cebc1acf94fa2ae4caefa8c23f35978aed6098"],"2204":["cl_mainline_coord_resume_20261226\\takeover\\records\\dense_origin_issue27.json","c2c303dba5cb08cf956747c0b56401ba7c3910fc4f127f2f3ac1ed9815950332"],"2205":["cl_mainline_coord_resume_20261226\\takeover\\records\\dense_origin_reason27.json","2e1f76aeab5cc7404227ead08a65990db8b919cf47b49ede8614c8f1dbc6be28"],"2206":["cl_mainline_coord_resume_20261226\\takeover\\RESOLVE_CARD27_DENSE118_HEX_20261227.md","9584f8591a7feb419c93df18e1b34ccbcb9c4464a4157272261c9b757a922f48"],"2207":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RESOLVE_CARD27_DENSE118_HEX_20261227.txt","a48c479b6f1452e18aa5436c795ec1b822f37e9b37b1dca55309b9b80bd7b139"],"2208":["cl_mainline_coord_resume_20261226\\takeover\\records\\sent_RESOLVE_CARD27_DENSE118_HEX_20261227.json","500c0271cd5025a726bd0929ae2deace0bbcf678b857e696ebeed9ee1cd7397d"],"2209":["cl_mainline_coord_resume_20261226\\takeover\\records\\dense_pre_version.json","abf6e79bed3cf7f6dd0277f466a7c0fc5568a716951e38eadc2e4146d635c18e"],"2212":["cl_mainline_coord_resume_20261226\\takeover\\RESOLVE_CARD27_DENSE118_PLAN_20261227.md","42b150c481667060862c9956b718b36b6f50795383d1af8455239a88f32fad19"],"2213":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RESOLVE_CARD27_DENSE118_PLAN_20261227.txt","41864958d40249d4607e24a1d57fb7e09a35e7527fd60a0508b0e9d5b1b99459"],"2214":["cl_mainline_coord_resume_20261226\\takeover\\records\\sent_RESOLVE_CARD27_DENSE118_PLAN_20261227.json","de5b738935c279c9061fcdbe76ad2ac74e5a22e3df9c287025c1311d0df11e11"],"2215":["cl_mainline_coord_resume_20261226\\takeover\\records\\dense_exit27.json","e11b658d8cfc0188561d9ebddec267359e9bf710d0a220ae4e51da4b8a0805f7"],"2216":["cl_mainline_coord_resume_20261226\\takeover\\records\\dense_final27.json","25b4404952103bae098cf1106023b3bcb0caad08f9df888e66f115c0aca22874"]}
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

for i in [2192,2201,2206,2212]:rc(i)
q=json.loads(buf[2191])
check('user vram message',q['approval']['id'],'01a2b801-f62f-7a23-87e1-39015187c4cd')
check('vram rule','显存够用就可以启动' in q['approval']['content'][0]['text'],True)
orig={i['role']:json.loads(i['result'][0]['text']) for i in json.loads(buf[2194])['reply']}
check('four notices',sorted(orig),['key','mt241','nu118','wf142'])
acks=json.loads(buf[2195])
check('all four reply exactly once',sorted(x['turn'] for x in acks),sorted(x['turnId'] for x in orig.values()))
check('sharing principle',all('共卡' in x['text'] and '收悉' in x['text'] for x in acks),True)
owner='01a2747b-aabd-7103-94aa-b78314d8e14e'
for k in (2200,2204,2205,2209,2215,2216):check('custodian '+str(k),json.loads(buf[k])['thread'],owner)
a=json.loads(json.loads(buf[2214])['sent'][0]['text'])
for k in (2215,2216):check('reply source '+str(k),json.loads(buf[k])['turn'],a['turnId'])
t=json.loads(buf[2216])['text']
check('three reported present states', [r.split('|')[1].strip() for r in t.splitlines() if '全齐' in r and '| 齐 | 在 |' in r],['06','07','08'])
for x in ('总完成标记在场','均退出 0','时段已交还','原域独核均通过','仅确认存在性','未打开产物','BYTE27 保持未核'):
    check('custodian statement '+x,x in t,True)
check('after',own(),sys.argv[1])
print('RESULT: PASS')
