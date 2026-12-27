"""Static PC arithmetic. No operational imports or live state."""
from pathlib import Path
import re,hashlib,json
def sha(b):return hashlib.sha256(b).hexdigest()
def eq(name,got,expected):
    print(name,'observed',got,'expected',expected,flush=True)
    if got!=expected:raise ValueError(name)
src=[["cl_mainline_next_after1315_20261217/NEXT_KEYAN10_AFTER_CL1315_r3.md","4beef19cd963e7143df066746afe76fb41d43602fda7c0d788a8b0c252592148"],
["cl_mainline_next_after1315_20261217/CLAIMS_NEXT_KEYAN10_AFTER_CL1315_r3.txt","1c330bcb808e59985fbd5569a56d2a18898e23c01be8c277ac1499663a9ba55b"],
["cl_mainline_next_after1315_20261217/OBS_AFTER_CL1315.txt","6729e40947207a725101f328f13537bb01fa1eafc94bd368ddf5474befaafb73"],
["cl_mainline_review_1315_20261217/REVIEW_CL1315.md","1d519b7b9f38295cb1a7e5c7d98fdda7cf7819ff3a2b08d7b74e6a6ac556936a"],
["cl1314_wfo/entry/run.py","2eaaa4be5a9297ace8673b8af71a9c81970dac4e630591d0349d578ad3b06310"],
["cl1313_hp_origin/operator_inputs.py","f6c2dcc1f3bb6fdcac564b5caaeafefbd7b0a4d6e362445282d53f9f3dba05e7"],
["cl1315_hp_origin/phase_handoff.py","14fcb7efbe1b24baa66a1056cefb7715080e2d62a9a6a88ed864271e56e95bba"],
["cl1315_keyan10/work/rvhp.txt","6c312f190ae4a8699c6d3dd7ae7d9a795addd4efbcc0d73d7727f7cf356314d1"],
["cl1315_hp_origin/STATUS_PHASE_CL1315.md",""],
["cl1315_hp_origin/records/audit.txt","c10a6c4249a00cbc15390104a8aab26a4c6cdbac1ca7ffaa33c69c02497fe9ac"],
["cl131_post_seed2_tools/phase_b/ssh_log/9657_10.4.42.241/stdout.txt","4900df61c08077acdbf50de472da91cbc904de6223c1f36756b626e617c5a992"],
["cl1315_keyan10/work/combo.txt","a0f5e8c7a5f088a945c67e86c7e727a0d418875aa12042e7e42dda9816677c69"],
["cl1315_keyan10/SUMMARY_CL1315_r2.md","01fd1fb5ae40ac2e47bac9f49d2f05233b2a7af2149c2133cf58a3dd8ddaf8bc"],
["cl1315_keyan10/records/audit15.txt","1ac6a9896c292954acbfc891b1bc9f125ce737d9b6463dfab782a8c2f5b64d90"],
["cl1314_hp_origin/partial.txt",""],
["cl1313_hp_origin/sizing.txt",""],
["cl1312_hp_origin/origin_outer.py","1a6270d14d3122b6fbb0e80b829c035e2276c677d7f743f4cfd1600989015f58"],
["cl1312_hp_origin/resources.py","f555579f2bebca19a40d01c666db9f8b50a39d51741ad81dc9e763613edfbb5f"],
["cl1306_keyan10/auto/MEMORY.tsv","75e7b7d1628b2cf2a385e29ea223ac488495558b724c1c55dd0c9ade01fd95f1"],
["cl1304_keyan10_execution/auto/CAPACITY.tsv","83e2520ba7b24fb786529774ac56112d8de22da1918e3b630188f21c2dba67e5"],
["cl1312_hp_origin/files.json","8c465af1acc0f6eb5c144d9060c3780e5eb1f0a95dec39d1664f0f0bb4c36e3a"],
["cl1307_hp_fd_r2/patches/hp07_fd.py","da43f2e62904d57f36c7a55158b4997ff266e0a704ec6be625e0c022ef123597"],
["cl1307_hp_fd/patches/cl1307_keyan10/hp/workers.py","57d7619e1175d746f5cfe49dc2328bc3b5f30547c85448c67ada724f0b18daaa"],
["cl1307_hp_heldout/parent_r2.py","0e5acd48718825750f4cbfaefa283f4bcd3baec50f0d9669c65c7f8e9d07adf3"],
["cl1307_keyan10/hp/dispatch.py","2e4b0504886ddc1d3c6eb7c711d2becce6261f019d3a6957f0dd782cfe699748"],
["cl1312_hp_origin/changes/cl1307_keyan10/hp/controller.py","a376f784ea3acdbfdd305a2ee80597575d1538e24b2686adc9d1e93c4c01f88b"],
["cl1312_hp_origin/changes/cl1307_hp_heldout/sources.py","035b57895f5768abd4065b10a5131aaa546e980a857e836646fa4b8412435c04"],
["cl1307_hp_combo/origin_r5.py","02e53659a509ebd05b7b59733b3b9793c204cf810ce3bd70e0229ac3844cf97a"],
["cl1307_hp_combo/combo.py","02987c6fbfd0793ff9790dcb74962af85e7d5c4adbb2afd651b53b2ec519b734"],
["cl1306_keyan10/auto/core/runner.py","ce60e73feee289b3b897364112d44d19632638781c128da44299f93e57776483"],
["cl1306_keyan10/auto/core/transport.py","cebe670acc79207b28861f44d8377cc407ff9a52bea999b66cffff773e43a892"],
["cl1307_keyan10/hp/receipt.py","009f48410afb9b83c255eb3401a4807daacb784a46e9bd172086268205ec7ba7"],
["cl1307_keyan10/hp/ledger.py","f18e0108b5091d21c1d06528753e6c7fbb55eadfdd80761dfcfb40afd083e9c4"],
["cl1307_hp_heldout/weights.py","49d7cf3c6fb4a93d96f04eb89bb96d93739a3f461dcf9f923fd5bbe3e1a671ea"],
["cl1307_hp_heldout/pins.py","22263adbf6d1b3b804270622a45c074d8e39cecac4003c862caf62e724f2b626"],
["cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md","32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"],
["cl1203_keyan9_scheduling_and_receipts/research-core.md","2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2"],
["cl1203_keyan9_scheduling_and_receipts/research-analysis.md","c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f"],
["cl1316_hp_origin/preservation.txt","8cffe075ed0274b42235fcb11bd2f548ea50bd13271ad2cf2df6f71dde7ef8fb"],
["cl1316_hp_origin/records/first_result.jsonl","bb4f0a77526eb8570210b116cab8f440a84850d2c5c45367aac32f674ea00b5b"],
["cl1316_hp_origin/records/first_call.jsonl","cb5f349c6fb27c97fd2b34a43c2d432cbeecb3530b9ceddc555dcd5134ed7801"],
["cl1316_keyan10/records/start16.txt",""],
["cl1307_keyan10/REQUEST_HP_CL1307.md","12b2aa7368106f428f6deb1367eaeacb29d41784d2c0818cdc0e1a95d51f8672"]]
raw={}
for i,(path,target) in enumerate(src,1):
    b=Path(path).read_bytes()
    if target:eq('C%02d'%i,sha(b),target)
    else:print('recorded premise C%02d'%i,sha(b))
    raw[i]=b.decode('utf-8-sig')
eq('gate',raw[2].splitlines()[-1],'RESULT: PASS')
eq('binding',raw[2].splitlines()[1].split()[-1],src[0][1])
manifest=json.loads(raw[21])
for i in range(22,36):
    key=src[i-1][0].split('/patches/')[-1].split('/changes/')[-1]
    eq(key,sha(Path(src[i-1][0]).read_bytes()),manifest[key])
lines=raw[3].splitlines()
eq('observed time',lines[59],'2026-12-17T18:21:27+08:00')
dev=lines[60].split(', ')
eq('gpu id and RAM',(dev[0],dev[1] in raw[6],dev[2]),('0',True,'23686 MiB'))
eq('compute',lines[61:63],['1002362, 6476 MiB','1372328, 1960 MiB'])
ram=int(lines[64].split()[-1])
disk=int(lines[73].split()[1])
eq('ram,swap,home',(ram,int(lines[65].split()[1]),disk),(118485495808,0,1319582789632))
print('physical above 2GiB',disk-2**31,'GPU available bytes',int(dev[2].split()[0])*2**20)
adm=raw[11].splitlines()
eq('shell',(adm[1],adm[2],adm[17].split()[-1],sum(x.endswith(' ESRCH') for x in adm)),('newslab-server-241','1000090','1024',4))
eq('prior shell python in operator',adm[8].split()[0] in raw[6],True)
eq('shell cgroup max/high',sum(x.endswith(('memory.max max','memory.high max')) for x in adm),6)
eq('chronology',([json.loads(raw[i])['ordinal'] for i in (41,40)],raw[39].count('continued_')),([3424,3427],9))
w=4817
m=41478758
base=int(next(x for x in raw[19].splitlines() if x.startswith('known')).split()[1])
cap=base+2*m+3*(17007168+(m//7233)*1208)
wf=7068709556+int(raw[14].splitlines()[252].split()[-2])
eq('reservations',(cap,wf),(74987715475,7144328420))
eq('strict residuals',(ram-cap-1,ram-cap-wf-1),(43497780332,36353451912))
eq('strict at equality',ram>cap+wf+36353451913,False)
eq('strict at limit',ram>cap+wf+36353451912,True)
a1=list(map(int,re.findall(r"'a1_size': (\d+)",raw[35])))
size=int(re.search(r'SIZE = (\d+)',raw[29])[1])
proxy=3*size
eq('package proxy',sum(a1)+proxy+993141+3*236889,226057337)
selected=w*(2*5*8+4*(1+2*30*2*8))
sn=w*(2+2*30*2*8+8)
carry=selected+sn
eq('fields,copy,three',(selected,sn,3*carry),(18901908,4672490,70723194))
phases={k:int(n) for k,n in re.findall(r'^phase (\w+) (\d+) remaining',raw[10],re.M)}
eq('phase count',len(phases),15)
eq('highest listed',max(phases.items(),key=lambda kv:kv[1]),('pair1',74599901844))
for i in (1,2,3):
    scenario=i*carry+2*size+sn+w*30*2*8
    delta=max(0,scenario-proxy)
    separate=max(0,scenario-proxy-sn)
    eq('CL253 load'+str(i),delta,[0,18654918,42229316][i-1])
    load=phases['load'+str(i)]
    print('stage',i,'combo scenario',scenario,'separate A1 delta',separate,'ledger',load,
          'combo 2M released',load-2*m+delta,'max with ledger',max(load,load-2*m+delta),
          'retained 2M',load+delta,'strict with WF and retained delta',ram-cap-wf-1-delta)
    if i==3:eq('third separate A1',separate,37556826)
eq('3 replies and pipe allowance',(3*32*(w+1),3*w*(5*5*30*2*8+49+32)),(462528,174582531))
print('CPU scratch scenario beyond selected if all live',3*(m//7233)*(24+480+240+1))
print('one model and load pair',1506694*4,1506694*8,'host batch',2*(8380416+924672))
print('hex payload',3*w*64,'frame integers',3*w*5*30,'index bytes',9446433*48)
root=re.search(r'_ROOT = "([^"]+)"',raw[28])[1]
chain=1+len(root.strip('/').split('/'))+1
weight=1+len(re.search(r"return '(/home/[^']+)' %",raw[27])[1].strip('/').split('/'))
eq('paths, parent, outer, worker',(chain,[2+2*j+2+chain for j in range(3)],weight+3,1+2+1+1+1+1),(9,[13,15,17],10,7))
print('No scheduler or runtime assertion. Partial figures only. HOLD before P.')
print('Visible tool inputs from ordinal 3294 through invocation, hashes and lexical candidates. Final writing and gate excluded.')
p=Path.home()/'.codex/sessions/2026/12/13/rollout-2026-12-13T22-01-02-01a26fb4-fe0d-71a1-9379-297cee1e1da9.jsonl'
with p.open('rb') as stream:
    for line in stream:
        if b'"ordinal":' not in line or b'custom_tool_call' not in line:continue
        r=json.loads(line)
        if r.get('ordinal',0)<3294 or r.get('type')!='response_item' or r['payload'].get('type')!='custom_tool_call':continue
        q=r['payload'].get('input','')
        hits=re.findall(r'(?i)(?<![\w./-])(rm|rmdir|del|move|mv|remove-item|move-item|kill|stop-process|ssh|scp|sudo|git reset|start-process|set-content)\b',q)
        print('tool',r['ordinal'],sha(q.encode()),hits)
