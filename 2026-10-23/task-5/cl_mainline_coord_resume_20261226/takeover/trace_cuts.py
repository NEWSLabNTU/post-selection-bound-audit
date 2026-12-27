"""PC-only trace of the historical WF-MAIN-CL1313 run. No import of experimental code."""
import hashlib, io, json, re, zipfile, base64
from pathlib import Path
p=Path(__file__).resolve().parents[2]
pins=json.loads(r'''{"C01":["cl1328_keyan10\\wf\\cpu28\\wf24\\WF21_tree.zip","eb3acc7df12c3aecb36641156a791922e5615cbbaa0489c70e029b717cd60871"],"C02":["cl1328_keyan10\\wf\\cpu28\\wf24\\WF21_static.json","e6cca625793a10950f5b59f6fc5f538a59d3fbdec756b6b63d1332fda10be988"],"C03":["cl1328_keyan10\\wf\\cpu28\\wf24\\WF21.json","1dfd48f660043d1cb5282581df3054f836c4e4704557e1c7980eb44e6e128fe1"],"C04":["cl1328_keyan10\\wf\\cpu28\\MANIFEST.json","e16248750c11894729d1b994c28d33740bd8d8d74cf184a303a2435f2379687c"],"C05":["cl1328_keyan10\\wf\\freeze28.json","f1d86178f6a5e55453ea12062045b8b45f5c64450c135240dbebe22f7d544fc6"],"C06":["cl1328_keyan10\\wf\\authorized28.json","a96ebbe86fcb47b92b7fdd44c0fd2bd594406c08380d6c710ea9691ee4cc7ec8"],"C07":["cl1328_keyan10\\wf\\dispatch28.sh","0b60257a609730e9dde2bc145c2d800f0efe1b493349248b08a401117cd31380"],"C08":["cl1328_wf_origin\\grant28.py","78860cbb12665c2dd04b5a98c8534b1432338d62aa5200083d927d10b957b9cb"],"C09":["cl131_post_seed2_tools\\phase_b\\ssh_log\\9767_10.4.42.241\\stdout.txt","d3772f9d5d6c22f9bcc75040c6ae2d90072ac4d9b99a98e73c3aad619acec095"],"C10":["cl131_post_seed2_tools\\phase_b\\ssh_log\\9767_10.4.42.241\\meta.json","2c59804bd83900d9e4c674ddeea8b077e6777772dc8002bcdfb65ceea6321323"],"C11":["cl131_post_seed2_tools\\phase_b\\ssh_log\\9771_10.4.42.241\\stdout.txt","1d13935b8355580e48745dfd517b0292fabfeba75257fec27187488714d4f657"],"C12":["cl131_post_seed2_tools\\phase_b\\ssh_log\\9771_10.4.42.241\\meta.json","5e24cadac18554ec135f2018573d98a443c01525aaae59e00b0162553e68270f"],"C13":["cl131_post_seed2_tools\\phase_b\\ssh_log\\9772_10.4.42.241\\stdout.txt","ba67b668e3242a43bb13163fcd6734eb73351a5f154d6fcf7abf71e9cb37b8b9"],"C14":["cl131_post_seed2_tools\\phase_b\\ssh_log\\9772_10.4.42.241\\meta.json","4ef20b9fd7c2bbc0a0e88fa7683820e2439e21e239e94936826a5b2df7ec1087"],"C15":["cl1329_keyan11\\b2_1226\\look_v0_12_call01.txt","22bb794bb470934ba08250a5ee76c0c692e23b1b66d75a52f7c4d8d5fdf91c79"],"C16":["cl1329_keyan11\\b2_1226\\look_v0_13_call01.txt","8520378edde077f580c7924d72ddf978d634bc5fc67a8f99a12248c0ae5cc532"],"C17":["cl1328_keyan10\\REQUEST_WF_CL1328_r2.md","cefdc5b876a7d0e1daca7089464af500e3bf4a945f0ee63fcf120bfa12c2edad"],"C18":["cl1328_keyan10\\CLAIMS_REQUEST_WF_CL1328_r2.txt","a84992b27df1f415804d6fa6050fabcb1d8ca5da7f4c1c0c1fe8a814c9e5e258"],"C19":["cl1329_keyan11\\b2_1226\\deliv3\\B3_ITEM4B_SPEED_LAYERS_R2_20261226.md","bab991fbcba31506e1ba3ada5942f2febafef41912391e424af169c231d60470"],"C20":["cl_mainline_round_20261226\\NOTE_TO_COORDINATOR_B2_BATCH2_GATE_TWO_ANSWERS_AND_DESIGN_R4_20261226.md","c3340fe4bf25f79d2b14db608d09002985baaedb3818c63515e77eea04877295"],"C21":["cl_mainline_coord_resume_20261226\\takeover\\TAKEOVER_RECEIPTS_20261226_r2.md","195cba5bc8156b06031c919c6c0c3743a4de504845328d147b53318ffa4f0246"],"C22":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_TAKEOVER_RECEIPTS_20261226_r2.txt","6e07d5dfcf603d6401219cc152f09b1867fea35a5ac7beb2c0c4e326fde10e89"],"C23":["cl1328_keyan10\\work\\freeze28.py","cfb42531e9fb20c312ff6b3cd5d98a9df8f7be04786fc00706770b9968bba469"],"C24":["cl1328_keyan10\\work\\issue28.py","acea6fff36cf0c15aa750300626394fd490a7618618c8cf6aac5118f395988ee"],"C25":["cl1328_keyan10\\wf\\timestamp28.json","077e91a743cc631f2e1b8888faf6d3a7846589ecae6b2ef7b4ee19b52f682435"],"C26":["cl1329_keyan11\\b2_1226\\look_v0_11_call01.txt","c1f4c8502630f8648db3d5cf506eb81ed68f7b46c9101e575ef4fb7a00345025"],"C27":["cl_mainline_operations_20261222\\REVIEW_RELEASE_07.tsv","36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"]}''')
def sha(b):
    return hashlib.sha256(b).hexdigest()
def check(z,name):
    if not z:
        raise ValueError(name)
data={}
for name,(relpath,digest) in pins.items():
    buf=(p/relpath).read_bytes()
    check(sha(buf)==digest,name)
    data[int(name[1:])]=buf
def get(i):
    return json.loads(data[i])
def text(i):
    return data[i].decode("utf-8-sig")
for a,b in [(17,18),(21,22)]:
    check(sha(data[a]) in text(b) and text(b).strip().endswith("RESULT: PASS"),a)
for num,i in [(9767,9),(9771,11),(9772,13)]:
    m=get(i+1)
    check((m['n'],m['host'],m['rc'],m['stdout_sha256'])==(num,"10.4.42.241",0,sha(data[i])),num)
au=get(6)
o=au['order']
f=get(5)
check(o['run']=='WF-MAIN-CL1313-a01' and sha(data[8])==au['builder'],'run')
check(get(12)['request_sha256']==sha(data[7]) and 'DISPATCH_ONLY '+sha(data[6]) in text(11) and get(13)['start']['envelope']==sha(data[6]),'envelope')
for role,src in [('runtime',9),('freeze',5),('timestamp',25)]:
    check(o['proofs'][role]==sha(data[src]) and base64.b64decode(au['inputs'][role])==data[src],role)
check(sha(data[5])==get(25)['freeze'] and f['ns']<get(25)['ns']<=o['from_ns']<=get(13)['start']['at'],'times')
check(o['manifest']==f['manifest']==sha(data[4]) and sha(data[4]) in text(9) and o['prepared'] in text(9),'manifest')
for k,n in [(1,"WF21_tree.zip"),(2,"WF21_static.json"),(3,"WF21.json")]:
    check(sha(data[k])==get(4)['wf24/'+n],n)
code=get(3)['code']
tree=sha((json.dumps(code,sort_keys=True,separators=(',',':'))+'\n').encode())
check(tree==get(2)['code']==o['freeze_terms']['code'] and tree in text(8) and code==f['code'] and get(2)['zip_sha256']==sha(data[1]),'code')
z=zipfile.ZipFile(io.BytesIO(data[1]))
check(sorted(z.namelist())==sorted(code) and len(code)==81,'paths')
for name,d in code.items():check(sha(z.read(name))==d,name)
print("9767 installation, 9771 launch and 9772 start. Same envelope, manifest, frozen code list. 81/81",tree)
# Only the three pre-access administrative JSON records, not shell log headings.
logs=[json.loads(x) for x in text(26).splitlines() if x.startswith('{"all_prelabel_before_access":')]
check(len(logs)==3 and {r['seed'] for r in logs}=={20261006,20261007,20261008},'prelogs')
for r in logs:
    check(r['all_prelabel_before_access'] is True and r['unit']==f"WF-MAIN-CL1313-{r['seed']%100:02d}-a01",'job')
    check(set(r['seals'])=={'20261006','20261007','20261008'} and all(row['cuts']==[19,21] for row in r['seals'].values()),'cuts')
print("All three original prelogs include the same triplet of history cuts, in frames",logs[0]['seals']['20261006']['cuts'])
def cite(n,ix):
    name='wf16/'+n+'.py'
    lines=z.read(name).decode('utf-8-sig').splitlines()
    print(name,code[name])
    for i in ix: print(i,lines[i-1].strip())
cite('physical',[109,110,111,112,115])
cite('adapter',[38,107,111])
cite('readers39/items18_k31',[155,156,157,160])
cite('site',[17,19])
cite('caller',[16,17,21])
cite('operator_main',[77,137,138,140,182,183,185])
cite('supervisor',[71,72,190])
cite('readers39/three',[40])
cite('readers39/main',[40])
cite('readers39/native',[85,86])
cite('readers39/items18_k31',[94,110,123,124])
cite('readers39/cl298_core',[161,162,166,167])
cite('readers39/analysis_core',[53,54,55,65])
cite('readers39/cl243_core',[12,16,19,21,26,50,51,54,55])
cite('readers39/cl240_core',[18,36])
print("PASS")
