# Administrative signatures and source lines only. No program is imported.
from pathlib import Path
import hashlib,sys,json
def sha(b):return hashlib.sha256(b).hexdigest()
def check(k,a,b):
    print(k,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
def own():return sha(Path(__file__).read_bytes())
check('before',own(),sys.argv[1])
pins={"1925":["cl131_post_seed2_tools\\phase_b\\ssh_log.py","a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"],"2085":["cl131_post_seed2_tools\\phase_b\\ssh_log\\12751_10.4.42.241\\meta.json","0f445b37703c3b7bb00f1eddc18588206d9d5012154c13e294e843f82618c14f"],"2088":["cl_mainline_coord_resume_20261226\\takeover\\records\\release241wf27.json","56cedcd38bbed57b04f3d2f0f16fbd6ac8718489e7b2f1e14129b9282a28eb91"],"2094":["cl_mainline_coord_resume_20261226\\takeover\\CARD27_AND_BYTE27_NDP_ORIGIN_20261227.md","040c0d82fb8ef188f88445a824d10eb99f2c8002a26bc54e8d0c1ff7d0278acb"],"2095":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_CARD27_AND_BYTE27_NDP_ORIGIN_20261227.txt","5554f9540b1dec88c52c3f7478f0f372fe771166d258c904319cd41c1fd1d45a"],"2096":["cl_mainline_coord_resume_20261226\\takeover\\records\\sent_CARD27_AND_BYTE27_NDP_ORIGIN_20261227.json","6b18adce5d120ed0e8bf3bcd71502236ada20c5b6984ef4ca9dc0ab7ebc0a6f5"],"2150":["cl_mainline_coord_resume_20261226\\takeover\\records\\audit_wf241_card_reply_27.py","768a74387bf5c7e642002e3ca49f2ccc93e2f75ea8384dc404fb0fe830f10f52"],"2151":["cl_mainline_coord_resume_20261226\\takeover\\records\\audit_wf241_card_reply_27.txt","74b41d92fb1a275d1191e919b3c333b01b5fff0167f40af0cb6a1021861c2a85"],"2152":["cl992_wayformer_womd_training_package\\s3_exec\\p6_p7_cl1020\\card27_pc_20261227\\records\\receipt_check.txt","8c3d15465a97d7c903d9aec7e1e1ce63a6370ea77a307ae75ca9dbd863c3c7a8"],"2160":["cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\card27_byte27_origin_20261227\\CARD27_243.request.txt","e65a6b410b1440cb96a8c3ccf15588754633a4ea12c707e405e96b036e30419a"],"2161":["cl_mainline_coord_resume_20261226\\takeover\\records\\ndp243_request27.json","8b6aacb41ff95698afe6cfeb9cc9a670270ff82178ee2ebc474bfc3fdf07ebf4"],"2162":["cl_mainline_coord_resume_20261226\\takeover\\records\\audit_card243_pre_27.py","0d8256d34c0c2311ef9b9d731124a91ac9fc7dbaedd25c16c53223ad23264090"],"2163":["cl_mainline_coord_resume_20261226\\takeover\\records\\audit_card243_pre_27.txt","c99290ffcafe3763695ee6872e6b0813a3843484f91b5e5ed26102e00a12dd7a"],"2164":["cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\card27_byte27_origin_20261227\\RECEIPT_243_ORIGIN27.md","e611921f9aade97414c3d9ec3b9bb49cfef46dffed08225bb62e669249472e0d"],"2165":["cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\card27_byte27_origin_20261227\\CLAIMS_RECEIPT_243_ORIGIN27.txt","0c4556ac83ab88d76b8b45638b6c559eeef272e2fb614d6849d6cb31007244d8"],"2166":["cl_mainline_coord_resume_20261226\\takeover\\records\\ndp243_stop27.json","10629aa3d4d5cad384a6e488f9a9d1d9bd25af42a500a13a1c07eec6f8a70051"],"2167":["cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\cl1118_inputs\\space.sh","68542a72d6fea3a20551516d237126c3f6ad379fc5408afeebf61679f6fa9501"],"2168":["cl1169_dispatch_ndpnet_derived_export_243_and_transfer_241\\DISPATCH_CL1169_NDPNET_DERIVED_EXPORT_243_AND_TRANSFER_241.md","e76ee0ef34319a2151859083b39ed13c2a7d52ba3522d8c399a4290d711949d2"],"2169":["cl1118_dispatch_womd_label_free_inputs_three_lines\\DISPATCH_CL1118_WOMD_LABEL_FREE_INPUTS_THREE_LINES_r2.md","b7b730e84564154f2bc9a4916c22772a2ae7e7cb2ef788cb4800ebc1b8163f5a"],"2170":["cl_mainline_coord_resume_20261226\\takeover\\ORDER_CARD27_243_NDP_20261227.md","7521fc1e11b070922f6acfb8cecfe58c1eb2e0c2825a102b9ed1f433f9f5ee3d"],"2171":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_ORDER_CARD27_243_NDP_20261227.txt","ca66f36aa6480f463134a2aec38d99bd0fa8628d33797ad836bfbbcf998de144"],"2172":["cl_mainline_coord_resume_20261226\\takeover\\records\\sent_ORDER_CARD27_243_NDP_20261227.json","e2ab624586a02d28458891c6b3270d73a1e97cff25e66f3d5f39d816ece56f83"],"2173":["cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\card27_byte27_origin_20261227\\RECEIPT_243_ORIGIN27_r2.md","95f490c04424787fc28f23a2592035d191017c04b3f3a1c483650c71701924a2"],"2174":["cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\card27_byte27_origin_20261227\\CLAIMS_RECEIPT_243_ORIGIN27_r2.txt","a2640f4a929c463eae54d86d6ab36ff7512c9a4d6f38f06a9fa9971f6a9a61e1"],"2175":["cl_mainline_coord_resume_20261226\\takeover\\records\\card243slot27.json","f6c6477f3879f14c59a767a70f8088212100eae44b3619c6094e8e2ed99d5ea1"],"2176":["cl131_post_seed2_tools\\phase_b\\ssh_log\\12752_10.4.42.243\\request.txt","8f8af1dd7f0315524dece306661ba5d4bec0e6528e659895bfd4c58b7aa3b26b"],"2177":["cl131_post_seed2_tools\\phase_b\\ssh_log\\12752_10.4.42.243\\meta.json","a98338b41057cf6b646c5a31f2b67fb2cf9b11e18ae7cb5de8003f1d9fe452ba"],"2178":["cl131_post_seed2_tools\\phase_b\\ssh_log\\12752_10.4.42.243\\stdout.txt","d20f599a894cf39598fb2c629de6848929028bd7cd12fe72e15b502408a5871e"],"2179":["cl131_post_seed2_tools\\phase_b\\ssh_log\\12752_10.4.42.243\\stderr.txt","e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"],"2190":["cl_mainline_coord_resume_20261226\\takeover\\records\\permission27.json","c6df700721c26714239144c15b4b2bb371d6dca7a3c15feb7a8f881011addeda"]}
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

rc(2094)
rc(2173)
rc(2170)
check('wire request',buf[2176].replace(b'\r\n',b'\n')==buf[2160].replace(b'\r\n',b'\n'),True)
m=json.loads(buf[2177])
check("host",m['host'],'10.4.42.243')
check("number",m['n'],12752)
check("request",m['request_sha256'],sha(buf[2160]))
check("stdout",m['stdout_sha256'],sha(buf[2178]))
check("stderr",m['stderr_sha256'],sha(buf[2179]))
print("started",m["start"],"ended",m["end"],"rc",m["rc"],"stderr_bytes",len(buf[2179]))
check("ordered",m['start']<=m['end'],True)

check("243 remote",(m['rc'],len(buf[2179])),(0,0))
check("ordering vs 241",m['start']>json.loads(buf[2085])['end'],True)
s=lines(2178)
check("two storage headers",[t for t in s if 'available bytes' in t],['06+08 disk1: available bytes, available inodes','07 home: available bytes, available inodes'])
check("volume responses",sum(len(t.split())==2 and all(y.isdecimal() for y in t.split()) for t in s),2)
print("243 rows",s)
check('owner admin reply',json.loads(buf[2190])['approval']['id'],'01a2b800-ce42-7660-bc15-4c392fb4e5e4')
check('permission','同意，仅回这两单的行政状态' in buf[2190].decode(),True)
check('retained GPU hold','lines observed 40 expected 41' in buf[2152].decode(),True)
check('after',own(),sys.argv[1])
print('RESULT: PASS')
