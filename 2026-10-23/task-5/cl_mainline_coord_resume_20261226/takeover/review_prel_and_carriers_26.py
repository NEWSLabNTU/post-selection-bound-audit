"""Static review of local scripts. No subprocess, imports of candidates, server calls or input reads."""
from pathlib import Path
import ast, json, hashlib
t=Path(__file__).resolve().parents[2]
refs={"3":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\run1_1226_pc\\shards.sh","fbbf78e4df21334efeb6adfe65211a2f5aa4e584b2258ba46b16b7edc9f9c74c"],"4":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\run1_1226_pc\\compare_shards.py","8ae97d0377c3302071df9125674d1591d954711ce07b378c046d5114280cb3a6"],"5":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\run1_1226_pc\\check.sh","d4156eb7ced0e730e43e4a3be00efc32658b6150d75872986e6ea17f97c0784c"],"6":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\run1_1226_pc\\receipt_check.sh","7c14c0d554f76f470a0d8dce0be74f452313442199a21eee72034341f67463b4"],"7":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\run1_1226_pc\\prelabel.sh","073c7add0d7f42ab794fdb96438d614458c53e2eb39034a5674e92f3bfc2496b"],"9":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\run1_1226_pc\\started.sh","ff8f20cdf105aac36e83923c373735842c9d4fa7b4260f1f6c07d26ffa344930"],"10":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\run1_1226_pc\\receipt_prelabel.sh","55c43e0bb787d72488dc295b20a6d9282048d4af77497db2981916853cfe7c47"],"11":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\run1_1226_pc\\look0.sh","aaaae4aab781844ac75ac191d31ca22f9fa2df0c9c19e6df3b4b6895c7028049"],"12":["cl131_post_seed2_tools\\phase_b\\ssh_log.py","a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"],"14":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\run1_1226_pc\\look540.sh","cca534bc02ba327e586475541b387c9d857443c1be0666fc1ed5b073ace676bd"],"15":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\run1_1226_pc\\look_all540.sh","5abd4fbeabe68a3e02abdd0f4f2ebd5725af7bf62b1bf32e9a4f1da544ff948c"],"29":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\watch\\look41.py","3f10cc3920c6a44b0ecee43ec3f4d73b1045ae4f52e31da0a6a37efb4c48d4f1"],"30":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\watch\\answer41.py","c64d02a4929464b79d094e636ee1d9d5628f8527c9aaca35a7e92687d6796ce6"],"31":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\parent41.py","95356fcb8fbe3397730eed710829b9d09b74dc39af7e775e68992b959274ccc1"],"32":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\release41.py","a96a48572ff818ffbcdb1c61b65ebc0faa6ba147412514777fa5982dd9a09787"],"33":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\seed41.py","19a0a0d1b144eb0c2cb31f83a6b011029002f0159a5775314099b05f061eab76"],"34":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\prelabel41.py","b1aab53ca9d5c12e1512463212bf65e781c3bc1149f0281795a6ae643ef8f096"],"40":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\joint41.py","0a705f6a22d74c7cf7bf56fe97aba5009c8d9e78c4613c2a88bd2474f6c1df92"],"59":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\pc_prep_1226_b\\admin241.sh","b95a92b251e1dd83cb2602b0281c77a6b6cf0602819f41184e83c39a0b66bc99"],"65":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\measure41.py","9d6cdfeff5df230b3380304bd2815e3de295148190ae4c50acb780f4103fce3f"],"67":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\run1_1226_pc\\carrier26.py","5f21ab54b64a2fff8bf0eb0aeb428c7daff8eb8f6a7f87fcc5dcd3eda54055f0"],"68":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\run1_1226_pc\\single06.sh","efba13291fa9da6932f22bb09f0eedcf745f92e67d3ede98dcddbf044f2d899d"],"69":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\run1_1226_pc\\after06.sh","940a41ae501e946f9ee73a8c7383b84b7bb50049717ae952451b4d94e15e6f16"],"92":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\run1_1226_pc\\RELEASE.json","c03926121d22c94164fa4a17975b1982fde2dbefec9bd0f6593d9dd0c54f30c9"]}
def ck(k,a,b):
    print(k,'observed',a,'expected',b,flush=True)
    if a!=b:raise SystemExit(2)
def literal(module,name):
    nodes=[v for v in module.body if type(v)==ast.Assign and any(isinstance(x,ast.Name) and x.id==name for x in v.targets)]
    ck(name+' count',len(nodes),1)
    return ast.literal_eval(nodes[0].value)
source={}
for i,(p,pin) in refs.items():
    b=(t/p).read_bytes()
    ck(p,hashlib.sha256(b).hexdigest(),pin)
    source[int(i)]=b.decode('utf-8-sig')
rel=json.loads(source[92])
ck('mode',rel['mode'],'real')
ck('bound',rel['seeds'],[20261006,20261007,20261008])
ck('roster and actions',rel['counts'][:2],[5858,3150786])
ck('valid from',rel['valid_from_ns'],1798266060000000000)
ck('expires',rel['expires_ns'],1798525260000000000)
for i in (31,32,33,34,40,65):
    p,pin=refs[str(i)]
    ck(Path(p).name,rel['code'][Path(p).name],pin)
carrier=ast.parse(source[67])
pins=literal(carrier,'pins')
ck('wrapper',literal(carrier,'wp'),refs['12'][1])
ck('shell requests',len(pins),11)
steps={5:'check',6:'check',7:'prelabel',10:'prelabel',68:'20261006',69:'all'}
watch={11:['0'],14:['540'],15:['540','all']}
pys={}
for i in (3,5,6,7,9,10,11,14,15,68,69):
    p,pin=refs[str(i)]
    ck('exact inventory '+str(i),pins[Path(p).name],pin)
    lines=source[i].splitlines()
    ck('first',lines[0],'nvidia-smi --help >/dev/null || exit 70')
    ck('shell envelope',lines[1:5],['set -eu','umask 077',"export CUDA_VISIBLE_DEVICES=''","/usr/bin/python3 -IBS - <<'MTR_PY'"])
    ck('end',lines[-1],'MTR_PY')
    body='\n'.join(lines[5:-1])
    compile(body,p,'exec')
    m=ast.parse(body)
    ck('pin '+str(i),literal(m,'PIN'),refs['92'][1])
    if i in steps:ck(str(i)+' step',literal(m,'STEP'),steps[i])
    if i in watch:
        ck(str(i)+' watcher',literal(m,'WATCH'),watch[i])
        ck('watch pin',refs['29'][1] in body,True)
    if i in (5,7,68,69):
        ck('cpuset','taskset -pc 9,10,12,13,14,19,20,23 $$' in body,True)
        ck('no pace','[ -z "${FIRST_READ_PACE+x}" ] || exit 70' in body,True)
        ck('tmux',"'tmux','new-session'" in body,True)
    pys[i]={node.name:ast.dump(node,include_attributes=False) for node in m.body if type(node) is ast.FunctionDef}
for i in (7,10,68,69):ck('check_trace equivalence '+str(i),pys[6]['check_trace']==pys[i]['check_trace'],True)
for i in (68,69):
    for name in ('assess','receipted'):
        ck(name+' equivalence '+str(i),pys[10][name]==pys[i][name],True)
ck('joint formal gate',pys[68]==pys[69],True)
ck('local compare pin',literal(ast.parse(source[4]),'PIN'),refs['92'][1])
ck('fitting and feature upper bounds','fit<=1e-9 and feature<=1e-12' in source[10],True)
ck('same core check', 'cores==[9,10,12,13,14,19,20,23]' in source[9],True)
ck('launch tag',"need(tag=='once','sole request')" in source[67],True)
print('Static review complete. Does not confirm installation, SSH, tmux, or any run.')
