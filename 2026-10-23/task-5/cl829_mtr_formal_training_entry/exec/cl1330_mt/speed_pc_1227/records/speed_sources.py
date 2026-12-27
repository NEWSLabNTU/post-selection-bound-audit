from pathlib import Path
import sys,hashlib,json,re
src=Path(__file__).resolve()
home=src.parent.parent
root=home.parents[3]
mt=home.parent
rec=home/'records'
rec.mkdir(exist_ok=True)
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])

pins={"C560":["cl_mainline_coord_resume_20261226\\takeover\\OWNER_MTR_SPEED_20261227.json","4b593b62aa08e891fbcc9f23256d1ff482549d2fa9c1c3860dc1056a8a2fd080"],"C401":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\ledger41.py","94bdfa52393123cb3730429c1db79975fe2de49d24c7aecf758e79dd6db6eb24"],"C402":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\fit29\\features.py","3115ff914ab032334c8caa6374520de919efcea9e71f024ccddbad06a88fe82a"],"C403":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\fit29\\cache_build.py","35bc4026e9151c855b86a97bd49a84f49e3b451970db47a9d303ece1b99c3f77"],"C404":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\fit29\\native.py","93b5c2ddd35b2d363dbcea62394cd9aab2981a39097c37e96641926164ef250d"],"C405":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\fit29\\analysis_core.py","5028de3591189d8d30650ae8c21b05dcdca765c7ecb433ebab6e15df200b8f35"],"C406":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\fit29\\cl243_core.py","ffe00148341ee8612e986268d5478116f0e4bbe630a3517702bbe8092921a8f6"],"C408":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\fit29\\features_v1.py","ab19a4a2452f44ae01894b53b8e0ca7aaf5820a5913651553ab1115395ee86e3"],"C336":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\fit29\\cl298_core.py","9fd6ea7099520865658a11ed7e69f6f1ea9faf876ed0be0392ec96b2d83a4468"],"C331":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_pre06\\rehearsal\\read54.py","7873a386b7cf5e2f8fcbcf59def1269f39c9053c9b6e86154a919dc461c800fb"],"C17":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\check_records42.py","8b59a38789fa07f65532e91c7a537ff68cd2463c8a0db3090fa8927ddcdbd510"],"C18":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\staged_r11.py","8ce52de257fc09ee1191e9e0027428cf37aeb908801f73b8d54e111a05ab34b4"],"C19":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\common41.py","afab1e9e5a995001cfb6a81224ee7d52bb3c773e1ad1a5ce4e766ef8522b6c38"],"C505":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\postjoint_pc_1227\\post27.py","527b28de253313a97affcde67e4e8575cd7d6acb9db1a188dca83164409b27af"],"C452":["cl_mainline_coord_resume_20261226\\takeover\\audit_postjoint_source27.py","09db87cdf1fd6e0b95426466bbe5c559cbb43710b7d99d47b1eac94743a4a449"],"C453":["cl_mainline_coord_resume_20261226\\takeover\\records\\audit_postjoint_source27.txt","6c8239187415d8727d0763a379c5d2d01c1fcb9463826aa2df69370eb1507de8"],"C329":["cl_mainline_threeway_20261226\\NOTE_TO_COORDINATOR_PRESPEC_AGREED_AND_STATIONARY_ADDS_20261226.md","e1f830ebff702ae8708097b10e9b4b8b418e616107bd2215b3920bb439d4fc12"],"C15":["cl_mainline_threeway_20261226\\PRESPEC_MTR_WOMD_STATIONARY_SPLIT_20261226_SUPP01_READINGS.md","1a2bc207471e8770ec7ed02fbc65f43831d1e0473660b176b160ca8627ae7d82"],"C16":["cl_mainline_threeway_20261226\\PRESPEC_MTR_WOMD_STATIONARY_SPLIT_20261226.md","ad1a6f1bdce08fda1571989c30d3696b421a069919ba28e2576dded7ec6ccc62"],"C332":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_pre06\\DELIVERY_PRE06_RUN_MTR_WOMD_20261226_r2.md","104ce8a1026d4b2e2bc6ec219f1861d5a8e27580c5439252fb3abc21793e53ec"],"C74":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\WATCH_MTR_WOMD_FIRST_READ_20261225_r4.md","bf9ab52f0fef2209c4a9a4e9c33dc3f8367431f8c88d2a1d430e4d40b146a952"]}
for k,(f,h) in pins.items():
    b=(root/f).read_bytes()
    ck(k+' '+f,sha(b),h)
    if k=='C560':say('owner record',b.decode('utf-8-sig'))
say('bound local texts and source',len(pins))
ck('after',sha(src.read_bytes()),sys.argv[1])
