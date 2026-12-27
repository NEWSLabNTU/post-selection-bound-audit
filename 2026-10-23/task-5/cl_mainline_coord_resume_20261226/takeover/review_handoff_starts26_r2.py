"""Read-only coordinator check of submitted administrative material. No station calls."""
import ast,hashlib,json,re
from datetime import datetime
from pathlib import Path
pins={"C03":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\run1_1226_pc\\shards.sh","fbbf78e4df21334efeb6adfe65211a2f5aa4e584b2258ba46b16b7edc9f9c74c"],"C39":["cl131_post_seed2_tools\\phase_b\\ssh_log\\12691_10.4.42.241\\stdout.txt","f5ea4c0c0a99e6b4870f48433c43ec9a78afb503fee48b16927f9b2343d924df"],"C59":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\pc_prep_1226_b\\admin241.sh","b95a92b251e1dd83cb2602b0281c77a6b6cf0602819f41184e83c39a0b66bc99"],"C67":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\run1_1226_pc\\carrier26_r2.py","f74b2efbf96230118428301fca1eaf446010cded0e5dfe3259ddeef95587f228"],"C68":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\run1_1226_pc\\single06.sh","efba13291fa9da6932f22bb09f0eedcf745f92e67d3ede98dcddbf044f2d899d"],"C75":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\run1_1226_pc\\active06.sh","476da6f311e6566e371d672ca3bc438ddde071814454becb6c4a4e5d7eb51b50"],"C92":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\run1_1226_pc\\RELEASE.json","c03926121d22c94164fa4a17975b1982fde2dbefec9bd0f6593d9dd0c54f30c9"],"C16":["cl_mainline_owner_mtr_womd_20261226\\OWNER_RULING_MTR_WOMD_20261226_1421.md","c5caedf78d3e2904652a3628f27b8c6345491725d2b07675220ef6374dc6b1f3"],"C45":["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_MTR_WOMD_SINGLE06_20261226_r2.md","fbed8c453aa7704d7d8204250d61e199d454aa90b2d14fbcafd1e60e0a632f76"],"C46":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_MTR_WOMD_SINGLE06_20261226_r2.txt","6d13337edbff15b9c8a6bbc0b1a19bd658226883413f19a45dd87b14e62133f2"],"C47":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\run1_1226_pc\\records\\s06log_readback.py","692aa20a4e72838408bde6f93fd119f47072659890d9169228b777f633cb4342"],"C48":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\run1_1226_pc\\records\\s06log_readback.txt","009df9cb2026f0d0f9c935ab046ff801cb0e3a9b76a0f6d956c68343a29878f7"],"C50":["cl131_post_seed2_tools\\phase_b\\ssh_log\\12705_10.4.42.241\\meta.json","c312398e75f70d19b48eec6b4c9f15da6a064e07071f793361a4085116565851"],"C51":["cl131_post_seed2_tools\\phase_b\\ssh_log\\12705_10.4.42.241\\stdout.txt","339459a204ed98eb04d48cfa7c168fcc5cf6d9fec03995cebfef337cb3e73ada"],"C52":["cl131_post_seed2_tools\\phase_b\\ssh_log\\12706_10.4.42.241\\meta.json","25961a93f281af490cb5edfadde7cd2714e9e6fbbf1bdc2b4618b34fa5f6c1bd"],"C53":["cl131_post_seed2_tools\\phase_b\\ssh_log\\12706_10.4.42.241\\stdout.txt","d3d5cc2dfa31a3afbafedcc4b81f558b020838ba94fc32dcca4eb887d610728f"],"C54":["cl131_post_seed2_tools\\phase_b\\ssh_log\\12707_10.4.42.241\\meta.json","9a27482f1fa18e04bb78cd6dc0ce853b7e5d8f3473e8c4bac270c7d0ce4e0a10"],"C55":["cl131_post_seed2_tools\\phase_b\\ssh_log\\12707_10.4.42.241\\stdout.txt","fd85fecb520105fbb38f3a9169f6b44da2e5de9dac77981912a519a52cb4ec9c"],"C56":["cl131_post_seed2_tools\\phase_b\\ssh_log\\12708_10.4.42.241\\meta.json","65d7528265461d9aac641f930dbd8fac8f4d78e62f9852004a8005a18d053bd0"],"C57":["cl131_post_seed2_tools\\phase_b\\ssh_log\\12708_10.4.42.241\\stdout.txt","34c1e7313ddd1aed093ae48376b794dfe285717b2a2e3316c1aaf4e84f73f4c0"],"P01":["cl1332_mtr_nuplan_118\\return08_20261226_pc01\\HANDOFF_MTR_NUPLAN08_CAUSE_20261226.md","b664ec60cf682320722fd49fee68020255d9ec41034d0c0b510085bb7c1eb004"],"P02":["cl1332_mtr_nuplan_118\\return08_20261226_pc01\\CLAIMS_HANDOFF_MTR_NUPLAN08_CAUSE_20261226.txt","2f90adb567304bfaafd210348ea8be3ed4a495eedde445e1a6eb449cc2e4898e"],"P03":["cl1329_keyan11\\b2_1226\\pc_b3_speed_handoff_1226_01\\handoff_zero01.py","72201b2d53687a0f83f9e1f2b2d18e179c0d4d8131ba95c404a742eeb656dc7c"],"P04":["cl1329_keyan11\\b2_1226\\pc_b3_speed_handoff_1226_01\\records\\handoff_zero01.txt","1aa20f672998559815a1055b2d44758f8715d8cf036bbe9861f284746018b205"],"P05":["cl1329_keyan11\\b2_1226\\pc_b3_speed_handoff_1226_01\\handoff_map01.py","5c209f7a113585c2606129eeb0a01d0113e392f03a116d27deecf12e819601b3"],"P06":["cl1329_keyan11\\b2_1226\\pc_b3_speed_handoff_1226_01\\records\\handoff_map01.txt","df38c23bcefb80683f90026e6cf2f353bfbda799899801b1c5e442496cbb8cee"],"P07":["cl_mainline_threeway_20261226\\JUDGEMENT_CODEX_TRANSFER_SCALES_20261226.md","1965b59bbbd5c16a27c8a8ee4b96896e3f3786af9b00877c21b9c062884f278f"],"P08":["cl_mainline_threeway_20261226\\JUDGEMENT_CODEX_TRANSFER_AND_SIGNAL_20261226.md","f711bb574d2b102bb47cdcdf3430b850da7c5d06d8b5de0630353606306fc529"],"N01":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_NUPLAN_RETURN_20261226.txt","cc4eef50ff09c5ea19ab612325580eeef4bc047988aee7518cd32df4517a48ca"],"N02":["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_NUPLAN_RETURN_20261226.md","52355b782980b20b9d2a27c150b5396b95d9095969d54483c7db7cd7f1ef44d8"],"N03":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RECEIPT_NUPLAN08_WF_AND_SCIENCE_20261226.txt","6bfaf29f99f5af1082c6ee0e14acf135feda89bc1c964a1421161f66076a8326"],"N04":["cl_mainline_coord_resume_20261226\\takeover\\RECEIPT_NUPLAN08_WF_AND_SCIENCE_20261226.md","b5b365fa7265dea9275d8cce2b12d7f1a9a755d81b7622c3752d3113c5922c10"],"N05":["cl1332_mtr_nuplan_118\\return26_codex02\\REPORT_NUPLAN_RETURN_20261226_r2.md","d11804cdf6e8acf37b8c8c1e9d212e35a0d7181a50dfe59e4dd96788f3a50902"],"N06":["cl1346_mtr_nuplan08_release_20261225\\RELEASE_MTR_NUPLAN08_PRODUCTION_20261225.md","eb1247cbccad9b486565b18201a64902b3771ace05ee50a2b32c7a95c5cbd616"],"N07":["cl1332_mtr_nuplan_118\\exec\\score_gates\\watch_after08.sh","c8eb6b14494f1c9ea9e8040d682a81df2e11d46c884c7689af2539cc21218f73"],"N08":["cl1332_mtr_nuplan_118\\exec\\score_gates\\remote\\look_after08.sh","990e1095b3395748accaea282134a53c386d444a7ab5fd72cb34a5fd268652ff"],"N09":["cl829_mtr_formal_training_entry\\exec\\eval_4090_118_20261212\\records\\score_gates_lookc_after08_w26145203.txt","ad7cf4b38dadf62b2d74b8c397894a5d6492022a3b614ae5a6a6b64922a34801"],"N10":["cl829_mtr_formal_training_entry\\exec\\eval_4090_118_20261212\\records\\score_gates_lookc_after08_w26151217.txt","5ab02a066f02b1e741b2efc14c37bb9146a3757dca55d254fd433f41353dbbcc"],"N11":["cl829_mtr_formal_training_entry\\exec\\eval_4090_118_20261212\\records\\score_gates_lookc_after08_w26153231.txt","69750d3e55ae6c05f4ac7fb92e0cd60ba06d11186978d4af240a4ccfe67d4e61"],"N12":["cl829_mtr_formal_training_entry\\exec\\eval_4090_118_20261212\\records\\score_gates_lookc_after08_w26155245.txt","bb2953581b718723144f690a649f26567080338d3e3cb7cd8bab5e54757b271a"],"N13":["cl829_mtr_formal_training_entry\\exec\\eval_4090_118_20261212\\records\\score_gates_lookc_after08_w26161258.txt","74c39e2ef65ee86ae40968a3ca53f6fa54fad2d0724599d9604a01db000db90f"],"N14":["cl829_mtr_formal_training_entry\\exec\\eval_4090_118_20261212\\records\\score_gates_lookc_after08_w26163319.txt","26f8caf8d3281c915c6d3160e94032c4f75bfabcaaf61b32494b095f80eb4547"],"N15":["cl829_mtr_formal_training_entry\\exec\\eval_4090_118_20261212\\records\\score_gates_lookc_after08_w26165332.txt","4d9057cf7790b6a05eb4e00d783b614a8c35eb47c4c36aa14ee6935d1d3312cb"],"N16":["cl829_mtr_formal_training_entry\\exec\\eval_4090_118_20261212\\records\\score_gates_lookc_after08_w26171346.txt","77ce92bb4f0f45372928fc1195cac1ab4d16af6948201e6e65399bac6a7f5ee7"],"N17":["cl829_mtr_formal_training_entry\\exec\\eval_4090_118_20261212\\records\\score_gates_lookc_after08_w26173400.txt","c9efb648afb0bd921861e0371da572a1dc2b0a1dee0143c475783a6620f7c477"],"N18":["cl829_mtr_formal_training_entry\\exec\\eval_4090_118_20261212\\records\\score_gates_lookc_after08_w26175415.txt","e9b771b44152517b47587be296683e26dbd2b99f682c3ec7bcd2e490284a79bf"],"N19":["cl829_mtr_formal_training_entry\\exec\\eval_4090_118_20261212\\records\\score_gates_lookc_after08_w26181429.txt","86adf21744b50bb0b5c553575c3ceb0354803e38c1df12e1085b121680669836"],"N20":["cl829_mtr_formal_training_entry\\exec\\eval_4090_118_20261212\\records\\score_gates_lookc_after08_w26183443.txt","2720038c674a367eac0f8ddab14dfd66170df4ddd7e1602d0d93255faaca4969"],"N21":["cl829_mtr_formal_training_entry\\exec\\eval_4090_118_20261212\\records\\score_gates_lookc_after08_w26185457.txt","fc2ab107791cb6a2a3928a69172d9b952d12fdc5b4033966c5430cca29479f21"],"N22":["cl829_mtr_formal_training_entry\\exec\\eval_4090_118_20261212\\records\\score_gates_lookc_after08_w26191510.txt","0f321a9d9ba5f11782e6891fcd61a1df8bff23542ff5cd153d3d08aec6c169a4"],"N23":["cl829_mtr_formal_training_entry\\exec\\eval_4090_118_20261212\\records\\score_gates_lookc_after08_w26193524.txt","6a73519d0ae4bf18948ae5f3f9fd1ef785b2aea1a1294938ae353ca793b1b42b"],"N24":["cl829_mtr_formal_training_entry\\exec\\eval_4090_118_20261212\\records\\score_gates_lookc_after08_w26195538.txt","a52bc5e1cd5eb725c579c96a153b702c729f10177dd3298ef6858bd830902821"],"N25":["cl829_mtr_formal_training_entry\\exec\\eval_4090_118_20261212\\records\\score_gates_lookc_after08_w26201552.txt","ecf2cb99d1f25af71baac068765cc1f6e67acf37cc5c11b6fa998b3e3d0ede19"],"N26":["cl1332_mtr_nuplan_118\\return08_20261226_pc01\\collect08.py","c2ff3f3ec6e0377dadf4e9a9ba8667e1b8e24a0291d34adefd89ee115b8c9009"],"N27":["cl1332_mtr_nuplan_118\\return08_20261226_pc01\\SCOPE08.md","f54f82b34ff7f02fc1996f8341b1e42a8c199fd86392bf96da2f4801dca7aa46"],"N28":["cl1332_mtr_nuplan_118\\return08_20261226_pc01\\records\\collect01.txt","888b5f010ce12550d1b00d9add93cabb33a3d242b337179f64a79aa08a09e68f"],"N29":["cl1332_mtr_nuplan_118\\return08_20261226_pc01\\scan08.py","1a35b957b10ad2f596f5ed1aa7a909fc33a8c979f84530fb8462761b1d4d4e36"],"N30":["cl1332_mtr_nuplan_118\\return08_20261226_pc01\\records\\scan01.txt","55d75bc727f3740f720530ecb328c02dde95092983a829a73e13e42b8907d69d"]}
def ck(label,obs,exp):
    print(label,'observed',obs,'expected',exp,flush=True)
    if obs!=exp: raise ValueError(label)
def sha(b):return hashlib.sha256(b).hexdigest()
def stamp(t):return datetime.fromisoformat(t.replace('+0800','+08:00'))
raw={}
for k,(p,h) in pins.items():
    raw[k]=Path(p).read_bytes()
    ck(k,sha(raw[k]),h)
for report,receipt in [('C45','C46'),('P01','P02')]:
    ck(report+' receipt',(b'draft sha256 after fill: '+pins[report][1].encode() in raw[receipt],raw[receipt].strip().splitlines()[-1]),(True,b'RESULT: PASS'))
prev=None
out=[]
starts=[]
for i,k in enumerate(['C59','C03','C68','C75']):
    a=12705+i
    meta='C'+str(50+2*i)
    ms=json.loads(raw[meta])
    p=Path(pins[meta][0]).parent
    text=raw['C'+str(51+2*i)]
    err=(p/'stderr.txt').read_bytes()
    req=(p/'request.txt').read_bytes().replace(b'\r\n',b'\n')
    ck(a,(ms['n'],ms['host'],ms['rc'],ms['request_sha256'],sha(req),req==raw[k],err,sha(err),sha(text)),(a,'10.4.42.241',0,pins[k][1],pins[k][1],True,b'',ms['stderr_sha256'],ms['stdout_sha256']))
    first,last=map(stamp,[ms['start'],ms['end']])
    ck(str(a)+' order', (not prev or prev<=first) and first<=last,True)
    prev=last
    starts.append((first,last))
    print(a,first,last)
    out.append(text.decode())
ck('no duplicate',out[0].splitlines().count('same_uid_run_count 0 expected 0'),1)
disks={k:int(v) for k,v in re.findall(r'^volume (\S+) .*?available_bytes (\d+)',out[0],re.M)}
mem=list(map(int,re.findall(r"'MemAvailable:': (\d+)",out[0])))
ck('disks '+str(disks),(set(disks),min(disks.values())>=20*10**9),({'/home','/mnt/evo'},True))
ck('mem '+str(mem),(len(mem),min(mem)>=24*10**9),(2,True))
ck('swap delta',"swap_delta_pages {'pswpin': 0, 'pswpout': 0}" in out[0],True)
base,now=[json.loads(b.splitlines()[1]) for b in (raw['C39'],raw['C53'])]
ck('12 separate stat tuples',now['by_arm'],base['by_arm'])
ck('stat identity',(len(now['by_arm']),now['release'],now['kind']),(12,pins['C92'][1],'stat_only_v1'))
proof=raw['C48'].decode()
ck('log operator readback',('row no observed 160 expected 160' in proof,pins['C16'][1] in proof,pins['C92'][1] in proof),(True,True,True))
logtime=stamp(re.search(r'^start (\S+) line hash excluding LF',proof,re.M)[1])
ck('log before submission',starts[1][1]<=logtime<=starts[2][0],True)
ck('one request',out[2].splitlines()[1],'tmux submitted only; require parent.txt evidence 20261006 '+pins['C92'][1])
r=re.fullmatch(r'20261006 (\S+) parent (\d+) (\(.*\)) child (\d+) (\(.*\))',out[3].splitlines()[1])
ck('active frame',r is not None,True)
clock=stamp(r[1]); cpus=[9,10,12,13,14,19,20,23]
ck('actual start '+str(clock),starts[2][0]<=clock<=starts[3][1],True)
ck('distinct pids',int(r[2])!=int(r[4]),True)
for m in (2,4):
    tick,aff=ast.literal_eval(r[m+1])
    ck('pid '+r[m]+' tick '+str(tick),(tick>0,aff),(True,cpus))
exits=set()
for j in range(9,26):
    v=raw['N%02d'%j].decode().splitlines()
    ck('admin 118 '+str(j),v[-2].strip(),'SSH_EXIT 0')
    ck('trailer '+str(j),v[-1].startswith('PC_END '),True)
    exits.update(line for line in v if re.match(r'^\S+ PART_\d+ exit ',line))
for line in sorted(exits):print('job',line)
ck('original returns through w26201552',sorted(x.split(' ',1)[1] for x in exits),['PART_%02d exit 0 waits 0 failures 0'%i for i in range(8)])
ck('next slice',b'2026-12-26T20:13:09+08:00 PART_08 try 0 listed ' in raw['N25'],True)
print('Only confirms start on 241, not truth opening time, product or acceptance. 118 follow-up still pending at cut.')
