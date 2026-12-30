from pathlib import Path
from hashlib import sha256
import sys,json,re,ast
def sha(b): return sha256(b).hexdigest()
def check(key,actual,expected):
    print(key, 'observed',actual,'expected',expected,flush=True)
    if type(actual)!=type(expected) or actual!=expected:raise SystemExit(1)
script=Path(__file__)
check("self",sha(script.read_bytes()),sys.argv[1])
pins={"13":["cl_mainline_coord_resume_20261226\\takeover\\OWNER_1308_20261226.txt","e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"],"27":["cl_mainline_operations_20261222\\REVIEW_RELEASE_07.tsv","36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"],"189":["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_COMMON_FOUR_R16_SYNTH_20261228.md","a679403f5a95b31c87cacac6df2f817b55d58bb0f93e7ecf4e0e1a072406e17b"],"190":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_COMMON_FOUR_R16_SYNTH_20261228.txt","6f86d153b9863742abc0a16bd24df571361928c950e37106b2e0189234b25b1f"],"271":["cl_mainline_coord_resume_20261226\\takeover\\records/owner_student28c.json","adab2c06d40894fcbafee094fbebea9d6fa01a2a7df4236568082bbe9446245a"],"272":["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_COMMON_FOUR_R16_STUDENT_OWNER_28C.md","12fcd8130428de0227e75764ced5c0f2fe7cc0698815d3644dad10407ea7174d"],"273":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_COMMON_FOUR_R16_STUDENT_OWNER_28C.txt","b363e19dac743b8636aa6e1ed9826af70551a0a60ea040253d9d56ca1a0e8a51"],"280":["cl1328_wf_origin\\aux_w05_index28\\HANDOFF_W05_INDEX_PC28.md","f2507b5e8c043ce71461ef60fab276c9a6a9dda49529dcd13303514b2df0a49c"],"281":["cl1328_wf_origin\\aux_w05_index28\\CLAIMS_HANDOFF_W05_INDEX_PC28.txt","a34443874fcb2eb48c6a9f411e14e4cbcecea54be722fa2a5c4d82e55c28c75f"],"282":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\aux_w10_index28\\W10_HANDOFF_28.md","c5b3641bcb096c763980a2331135c103f27334ebb718f85b4e45d1bfc87fc0d7"],"283":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\aux_w10_index28\\CLAIMS_W10_HANDOFF_28.txt","19ad718a5e71c53c109493967ddb05d74dba0a77c7411365ea1b763bd2cdde28"],"284":["cl1328_wf_origin\\aux_parent_map28\\HANDOFF_A23_PC41_PARENT_MAP28.md","e72aa7260d61f122e971da94a74c243f13359d4b291d7bb40feb349f59b0f4c4"],"285":["cl1328_wf_origin\\aux_parent_map28\\CLAIMS_HANDOFF_A23_PC41_PARENT_MAP28.txt","6158e2d73ae509ae70828d965a5d3843d9dd4712c66f87db263ed553b8cd2e40"],"292":["cl_mainline_coord_resume_20261226\\takeover\\AUX_PC_RECEIPT_AND_SOURCE_NEXT_28C.md","2173305f373f695e0f54a9685136ed38abace126abee1765c4664a7a9e3d861e"],"293":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_AUX_PC_RECEIPT_AND_SOURCE_NEXT_28C.txt","19c31ecf9b932a93f9d22aa526828b3e520fab196d71b10a20b14f890e1ba7d6"],"500":["cl1329_keyan11\\mechanism_common_r16_synth_1228\\student_28c\\student28c.py","e4814ed48b685c015bcdf598c08e0b24fdaded62c9a659d0cc882d6ac23007ca"],"501":["cl1329_keyan11\\mechanism_common_r16_synth_1228\\student_28c\\sample28c.py","19e13011b500fe07774a45f125cb255634926594034ce9306aad220d5c6f2365"],"502":["cl1329_keyan11\\mechanism_common_r16_synth_1228\\student_28c\\check28c.py","56bb667cf512a0f030900c4a9173f78d75c3dd3907dbb63f2c611e09ebe334b3"],"503":["cl1329_keyan11\\mechanism_common_r16_synth_1228\\student_28c\\run28c.py","3f9317482255ece0fb6b71f9e0860e4c5c5b529425bede9ceed924e30c28f7df"],"504":["cl_mainline_coord_resume_20261226\\takeover\\review_student_28c.py","b575a318ea986fb8ee4be6102d4f2e368385165baf5908df0ecdb71ed429bd2a"],"506":["cl1329_keyan11\\mechanism_common_r16_synth_1228\\student_28c\\PLAN_STUDENT_28C.md","7f532855ce892393ea33690bf8573b48138a4d97a5a01950d92eb56096d7935f"],"507":["cl1329_keyan11\\mechanism_common_r16_synth_1228\\student_28c\\CLAIMS_PLAN_STUDENT_28C.txt","ea91bbb1b4615aa69b03004ae313dcc169b96c6669b713be2c4a8d4bcb1eb91b"],"508":["cl1329_keyan11\\mechanism_common_r16_synth_1228\\student_28c\\records\\sample28c.txt","1fbeede3f3ba5513393f796675f06a0892fb3007483b91627d0c98095b0bcabc"],"509":["cl1329_keyan11\\mechanism_common_r16_synth_1228\\student_28c\\records\\grid28c.txt","ae1642ba31fbce0192884e1a815d2cca3df4161ad14cdd689da3811845a36d61"],"510":["cl1329_keyan11\\mechanism_common_r16_synth_1228\\student_28c\\records\\before28c.txt","74933600cb307186c88a7e2bd2c4da404ebbb7f111aa0f648d914104f1cc56ed"],"511":["cl1329_keyan11\\mechanism_common_r16_synth_1228\\student_28c\\records\\pins28c.json","c406a091567a3de680ad943222b1bbc560a3d131f02b55e920bac7dc253b20ea"],"513":["cl_mainline_coord_resume_20261226\\takeover\\records/receivers_28c.json","1bc3b76eb970d1807d21100779cec8ac85caf2a08988503c79ec9e39c91b8911"]}
v={}
for k,(file,h) in pins.items():
    data=Path(file).read_bytes()
    check("C"+k,sha(data),h)
    v[int(k)]=data.decode('utf-8-sig').replace('\r\n','\n')
def pair(i):
    lines=v[i+1].strip().splitlines()
    check('filled C'+str(i),lines[1],'draft sha256 after fill: '+pins[str(i)][1])
    check('pass C'+str(i),lines[-1],'RESULT: PASS')

from datetime import datetime
for k in (189,272,280,282,284,292,506):pair(k)
for k,job in json.loads(v[513]).items():
    check(k+' active turn',job['turn'],job['turnId'])
    check(k+' original assignment',job['dispatch'],pins['272' if k=='nd' else '292'])
    check(k+' has receipt',len(job['statements'])>0,True)
s=Path(pins['506'][0]).parent
r=s/'records'
fixed=json.loads(v[511])
check('9 fixed',len(fixed),9)
check('fixed manifest reported',pins['511'][1] in v[510],True)
check('retained sample',fixed['records/sample28c.npz'],'8a8cb70effab3fb41072f3a56aee9c5a88a6705d0d204af5f2ca1942c622d657')
need=set(['student28c.py','sample28c.py','check28c.py','run28c.py','PLAN_STUDENT_28C.md','CLAIMS_PLAN_STUDENT_28C.txt','records/sample28c.npz','records/sample28c.txt','records/gate_plan28c.txt'])
check('fixed members',set(fixed),need)
data=(r/'run28c.txt').read_bytes()
lines=data.decode('utf-8-sig').splitlines()
print('run28c sha256',sha(data))
check('preflight 0',v[510].strip().splitlines()[-1],'exit observed 0 expected 0')
check('end',lines[-1],'exit observed 0 expected 0')
check('entry line',lines[0],'pre observed '+pins['503'][1]+' expected '+pins['503'][1])
for p,h in fixed.items():
    check(p,sha((s/p).read_bytes()),h)
    check(p+' pre and post',lines.count('pin '+p+' observed '+h+' expected '+h),2)
def dt(L,tag):
    items=[x[len(tag):].split()[0] for x in L if x.startswith(tag)]
    check(tag+' count',len(items),1)
    return datetime.fromisoformat(items[0])
a=dt(v[510].splitlines(),'FIXED ')
b=dt(lines,'START ')
c=dt(lines,'ENGINEERING END ')
print(a,b,c)
check('time order',a<b<c,True)
check('engineer controls preceded worlds',dt(lines,'ENGINEERING_CASES_DONE ')<dt(lines,'WORLD_DONE binary '),True)
check('world order',[x.split()[1] for x in lines if x.startswith('WORLD_DONE ')],['binary','continuous','positive_scale'])
check('three seeds five folds three fixtures',len([x for x in lines if x.startswith('fold finished ')]),45)
names={'scene_'+u+'.npz' for u in ('binary','continuous','positive_scale')}
for w in ('binary','continuous','positive_scale'):
    for k in ('0','1','2'):
        names.update([w+'_'+k+'.npz','selection_'+w+'_'+k+'.json'])
members=[row.split()[1:] for row in lines if row.startswith(('archive ','trace '))]
check('result members',len(members),21)
check('set',set(m[0] for m in members),names)
for n,h in members:check(n,sha((r/n).read_bytes()),h)
out=(r/'result28c.json').read_bytes()
check('final digest',lines.count('result digest '+sha(out)),1)
check('raw output',lines.count('result '+out.decode('utf8').strip()),1)
check('post',sha(script.read_bytes()),sys.argv[1])
print('PASS full synthetic provenance, no delegated experiment executed here.')
