# Administrative signatures and source lines only. No program is imported.
from pathlib import Path
import hashlib,sys,json
def sha(b):return hashlib.sha256(b).hexdigest()
def check(k,a,b):
    print(k,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
def own():return sha(Path(__file__).read_bytes())
check('before',own(),sys.argv[1])
pins={"2088":["cl_mainline_coord_resume_20261226\\takeover\\records\\release241wf27.json","56cedcd38bbed57b04f3d2f0f16fbd6ac8718489e7b2f1e14129b9282a28eb91"],"2150":["cl_mainline_coord_resume_20261226\\takeover\\records\\audit_wf241_card_reply_27.py","768a74387bf5c7e642002e3ca49f2ccc93e2f75ea8384dc404fb0fe830f10f52"],"2151":["cl_mainline_coord_resume_20261226\\takeover\\records\\audit_wf241_card_reply_27.txt","74b41d92fb1a275d1191e919b3c333b01b5fff0167f40af0cb6a1021861c2a85"],"2152":["cl992_wayformer_womd_training_package\\s3_exec\\p6_p7_cl1020\\card27_pc_20261227\\records\\receipt_check.txt","8c3d15465a97d7c903d9aec7e1e1ce63a6370ea77a307ae75ca9dbd863c3c7a8"],"2153":["cl992_wayformer_womd_training_package\\s3_exec\\p6_p7_cl1020\\card27_pc_20261227\\HANDOFF_CARD27_WF241.md","c6cc73c95ae1095f364e984ffa3bcbffc9d9ee8a089399ae1ad1ad8951d98309"],"2154":["cl992_wayformer_womd_training_package\\s3_exec\\p6_p7_cl1020\\card27_pc_20261227\\CLAIMS_HANDOFF_CARD27_WF241.txt","7c0ccf3eb440f0ac563ccb4f8810c1ebedd2a54621b5564793e06bedff72dd67"],"2162":["cl_mainline_coord_resume_20261226\\takeover\\records\\audit_card243_pre_27.py","0d8256d34c0c2311ef9b9d731124a91ac9fc7dbaedd25c16c53223ad23264090"],"2163":["cl_mainline_coord_resume_20261226\\takeover\\records\\audit_card243_pre_27.txt","c99290ffcafe3763695ee6872e6b0813a3843484f91b5e5ed26102e00a12dd7a"],"2173":["cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\card27_byte27_origin_20261227\\RECEIPT_243_ORIGIN27_r2.md","95f490c04424787fc28f23a2592035d191017c04b3f3a1c483650c71701924a2"],"2174":["cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\card27_byte27_origin_20261227\\CLAIMS_RECEIPT_243_ORIGIN27_r2.txt","a2640f4a929c463eae54d86d6ab36ff7512c9a4d6f38f06a9fa9971f6a9a61e1"],"2175":["cl_mainline_coord_resume_20261226\\takeover\\records\\card243slot27.json","f6c6477f3879f14c59a767a70f8088212100eae44b3619c6094e8e2ed99d5ea1"],"2180":["cl_mainline_coord_resume_20261226\\takeover\\records\\audit_ndp243_result_27.py","008e728bd39e12e8bddb29a5c1c4fc1ac61cebddb82c1fe76c4a9c079db307be"],"2181":["cl_mainline_coord_resume_20261226\\takeover\\records\\audit_ndp243_result_27.txt","9d2549e58102add75449265adf3545ccb0b29dcba4f5a3fb19d022ece628b334"],"2182":["cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\card27_byte27_origin_20261227\\RECEIPT_CARD27_243_12752.md","ee25aedc6fd59b624df656a313054de570e166429376917398da80ebde57fabc"],"2183":["cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\card27_byte27_origin_20261227\\CLAIMS_RECEIPT_CARD27_243_12752.txt","80449f2fa74ea12e4229f6d5da7e39a78f1a808bcaadb9a37e093479facb72f3"],"2184":["cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\card27_byte27_origin_20261227\\records\\audit12752.txt","53a34f49c348ce8e8bd1e968c6eab2cc9322512a09a1d3ddf2bd9d7607495b7b"],"2185":["cl_mainline_coord_resume_20261226\\takeover\\RESOLVE_CARD27_243_LOCAL_RESULT_20261227.md","60979b84b5b4af98861e8e12dde86a49ecd0e40efe56880f17c23a383ae1129a"],"2186":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RESOLVE_CARD27_243_LOCAL_RESULT_20261227.txt","9ff802255cc134dab8d251b8d52a2f8a14b11e510bd3f0d9057acc9e6eb458f3"],"2187":["cl_mainline_coord_resume_20261226\\takeover\\records\\sent_RESOLVE_CARD27_243_LOCAL_RESULT_20261227.json","43d1a2d234daaa8bbce574304e2a0493bb578c5af18cf0cc59540e240b066391"],"2188":["cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\card27_byte27_origin_20261227\\RECEIPT_CARD27_243_12752_r2.md","78b30196d4b317b1bde91651ca50258e25d3f98ad4b0bbeeb16c1ab690800cc9"],"2189":["cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\card27_byte27_origin_20261227\\CLAIMS_RECEIPT_CARD27_243_12752_r2.txt","20d4dba15f50b53f131cd41dc6e4bdc14c0af90955a842c2b89bcaae652008d3"],"2190":["cl_mainline_coord_resume_20261226\\takeover\\records\\permission27.json","c6df700721c26714239144c15b4b2bb371d6dca7a3c15feb7a8f881011addeda"],"2191":["cl_mainline_coord_resume_20261226\\takeover\\records\\owner_vram27.json","347c01cb5b278549abc4bcb532bde2b871c06510007b59b7269a71d7e97d10bd"],"2192":["cl_mainline_coord_resume_20261226\\takeover\\RESOURCE_RULE_VRAM_20261227.md","e87c9f384685e6c5726134c8d26045d51f2b19fb915a09e065db61658762c620"],"2193":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RESOURCE_RULE_VRAM_20261227.txt","7b14c36ca3dd3a808afb270eceb017f18a38d692d038d0c731b75096c66f512e"],"2194":["cl_mainline_coord_resume_20261226\\takeover\\records\\vrule_notice27.json","7303c2a4f8b3b0bacdfb8d1481fdbf17d95cd7f2ab70aa19ddc1846526798112"],"2195":["cl_mainline_coord_resume_20261226\\takeover\\records\\vrule_received27.json","9403ae0d745574eed3b4f33d646ddb6001fb80ad4555cb70ad996b64f2e9973d"],"2200":["cl_mainline_coord_resume_20261226\\takeover\\records\\dense_owner_reply27.json","ba0a57cc0de01cfe4fbd688c08300b1556751cc178c1e6a0ad2eae8b68e8a28e"],"2201":["cl_mainline_coord_resume_20261226\\takeover\\ORDER_CARD27_DENSE118_CUSTODY_20261227.md","29993e0cd5fabcf4f11d48423f6f16b58e5082018602c9873256bf18dbd21c2a"],"2202":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_ORDER_CARD27_DENSE118_CUSTODY_20261227.txt","9c52380f3a97c43081bca63d6ba398d25a61500a3491f213e87d91342032f66f"],"2203":["cl_mainline_coord_resume_20261226\\takeover\\records\\sent_ORDER_CARD27_DENSE118_CUSTODY_20261227.json","e97f9ec289a4ae5a1f687f82b0cebc1acf94fa2ae4caefa8c23f35978aed6098"]}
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

import re,collections
for k in [2153,2173,2185,2188,2192,2201]:
    rc(k)
    claims=[q.split(' | ') for q in lines(k) if re.match(r'^[A-Z]\d+ \| ',q)]
    num=int(re.search(r'claims: (\d+)',lines(k+1)[2]).group(1))
    check('report claims '+str(k),len(claims),num)
    check('unique claim IDs',len(set(q[0] for q in claims)),num)
    print('types',dict(collections.Counter(q[1] for q in claims)))
    check('no refused or mismatched row',any(' | MISMATCH' in a or a.startswith('REFUSE') for a in lines(k+1)),False)
check('after',own(),sys.argv[1])
print('RESULT: PASS')
