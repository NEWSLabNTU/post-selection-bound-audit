"""PC only. From original administrative receipts. No access to the station, run or ledger."""
from pathlib import Path
import ast,hashlib,json,re,time
pins={"C02":["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_WOMD_241_PRELABEL_20261226.md","8fedaf1fc4ecc02953b558450d08be82ff0f79f88db98b19ca9563a1cf4eb53c"],"C08":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_WOMD_241_PRELABEL_20261226.txt","97af05c1cfe5394d121a771fce7886862f2f34cff996764dbefc02ea7ac5905c"],"C10":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\run1_1226_pc\\receipt_prelabel.sh","55c43e0bb787d72488dc295b20a6d9282048d4af77497db2981916853cfe7c47"],"C11":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\run1_1226_pc\\look0.sh","aaaae4aab781844ac75ac191d31ca22f9fa2df0c9c19e6df3b4b6895c7028049"],"C15":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\run1_1226_pc\\records\\pre_end26.txt","cfe5ca5d5a04b5bfab6f439865e43ee54c3ca1146677c7619ea46c4e78944b02"],"C16":["cl_mainline_owner_mtr_womd_20261226\\OWNER_RULING_MTR_WOMD_20261226_1421.md","c5caedf78d3e2904652a3628f27b8c6345491725d2b07675220ef6374dc6b1f3"],"C17":["cl_mainline_owner_mtr_womd_20261226\\CLAIMS_OWNER_RULING_MTR_WOMD_20261226_1421.txt","c0344f1a7c75782e7ebe519182742b7c30e7a614a480dc0735458c8acbc9391a"],"C39":["cl131_post_seed2_tools\\phase_b\\ssh_log\\12691_10.4.42.241\\stdout.txt","f5ea4c0c0a99e6b4870f48433c43ec9a78afb503fee48b16927f9b2343d924df"],"C40":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\run1_1226_pc\\records\\base12691.txt","32b4847e8fa8c685b707db17d50e34019ada2580c0aef0cc4f761ad1f7f1895a"],"C42":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\run1_1226_pc\\records\\pre_end26.py","565155e9796c02691a8a406f37cf06a7f2b2dee11616fee08af9149d98de95ce"],"C43":["cl_mainline_coord_resume_20261226\\takeover\\records\\audit_prelabel_start_241_26_01.txt","aac9030d18c5e20f426acad3d4b0edd6f9731da1b5baf6e8eb3f4eb65a931977"],"C48":["cl131_post_seed2_tools\\phase_b\\ssh_log\\12703_10.4.42.241\\stdout.txt","abeb509b795e2925743fe733c3e49ae158307fc2a774ddff3d6209ca86c82cfb"],"C50":["cl131_post_seed2_tools\\phase_b\\ssh_log\\12703_10.4.42.241\\meta.json","2db6e8eae2e85054ad549b2f0b95fb08d8979cf953471a02d3883aa7a487b4ad"],"C54":["cl131_post_seed2_tools\\phase_b\\ssh_log\\12704_10.4.42.241\\stdout.txt","e3565883b905506d6248f270764d6839be207de8f78ce52f6ea0014d8097570f"],"C55":["cl131_post_seed2_tools\\phase_b\\ssh_log\\12704_10.4.42.241\\meta.json","de0e218ed56a033d02b2b24d9371d9ff21ed1fe9c7a2c13abb0eaf814d00526c"],"C56":["cl131_post_seed2_tools\\phase_b\\ssh_log\\12704_10.4.42.241\\stderr.txt","e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"],"C63":["cl_mainline_coord_resume_20261226\\takeover\\PLAN_RUN1_WATCH_CONTRACT_20261226_r2.md","f82417f386766cae44d6f8de3196c51ef5f7d69d02249c3dfc12434aebd97f4f"],"C64":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_PLAN_RUN1_WATCH_CONTRACT_20261226_r2.txt","63ac96560e06eaf671ccca61e1ef41f52902e403ca18c3a579821f833a6573ca"],"C67":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\run1_1226_pc\\carrier26_r2.py","f74b2efbf96230118428301fca1eaf446010cded0e5dfe3259ddeef95587f228"],"C68":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\run1_1226_pc\\single06.sh","efba13291fa9da6932f22bb09f0eedcf745f92e67d3ede98dcddbf044f2d899d"],"C74":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\WATCH_MTR_WOMD_FIRST_READ_20261225_r4.md","bf9ab52f0fef2209c4a9a4e9c33dc3f8367431f8c88d2a1d430e4d40b146a952"],"C92":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\run1_1226_pc\\RELEASE.json","c03926121d22c94164fa4a17975b1982fde2dbefec9bd0f6593d9dd0c54f30c9"]}
def eq(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y:raise ValueError(k)
def sha(b):return hashlib.sha256(b).hexdigest()
raw={}
for k,(f,h) in pins.items():
    raw[k]=Path(f).read_bytes()
    eq(k,sha(raw[k]),h)
for a,b in [('C02','C08'),('C16','C17'),('C63','C64')]:
    c=raw[b].decode('utf-8-sig').splitlines()
    eq(a+' claims',(c[1],c[-1]),('draft sha256 after fill: '+pins[a][1],'RESULT: PASS'))
rel=json.loads(raw['C92'])
seeds=[20261006,20261007,20261008]
eq('ruling',(rel['owner_ruling']['sha256'],rel['mode'],rel['seeds']),(pins['C16'][1],'real',seeds))
eq('valid minute',(rel['valid_from_ns'],rel['expires_ns']),(1798266060000000000,1798525260000000000))
eq('still valid at review',rel['valid_from_ns']<=time.time_ns()<rel['expires_ns'],True)
eq('single06',b"STEP='20261006'" in raw['C68'] and pins['C92'][1].encode() in raw['C68'],True)
base=json.loads(raw['C39'].splitlines()[1])
eq('baseline id',base['release'],pins['C92'][1])
eq('baseline support',set(base['by_arm'])=={str(s)+'_'+arm for s in seeds for arm in ('F','C','O','O_CERT')} and all(n==5858 and v>0 for n,v in base['by_arm'].values()),True)
prev=None
for n in range(12697,12705):
    path=Path(r'cl131_post_seed2_tools\phase_b\ssh_log')/(str(n)+'_10.4.42.241')
    m=json.loads((path/'meta.json').read_bytes())
    body=(path/'stdout.txt').read_bytes()
    err=(path/'stderr.txt').read_bytes()
    request=(path/'request.txt').read_bytes().replace(b'\r\n',b'\n')
    k='C11' if n<12704 else 'C10'
    eq(n,(m['n'],m['host'],m['rc'],err,sha(err),sha(body),sha(request),request==raw[k]),(n,'10.4.42.241',0,b'',m['stderr_sha256'],m['stdout_sha256'],pins[k][1],True))
    eq('order '+str(n),m['start']<=m['end'] and (not prev or prev<=m['start']),True)
    print(m['start'],m['end'])
    prev=m['end']
end=raw['C48'].decode()
for s in seeds:
    eq(str(s)+' rc',len(re.findall(r'^step prelabel_'+str(s)+r'_01 ended \S+ rc 0 ',end,re.M)),1)
eq('exit state','the parent: not there' in end and 'no step is running' in end,True)
summary=ast.literal_eval(raw['C54'].decode().split('comparison maxima only ')[1].strip())
eq('three receipts',sorted(summary),seeds)
for s,(digest,(fit,feat,passed)) in summary.items():
    eq(str(s)+' digest',bool(re.fullmatch('[0-9a-f]{64}',digest)) and digest.encode() in raw['C15'],True)
    print(s,'fit/feature observed',fit,feat,'expected <=',1e-9,1e-12)
    eq(str(s)+' both within limits',(0<=fit<=1e-9,0<=feat<=1e-12,passed),(True,True,True))
print('Only administrative evidence. The remote bound reader checks raw receipts. No 06 launch.')
