"""PC-only readback of the submitted live request. No import or execution of the bound payload."""
from pathlib import Path
import hashlib, ast, json,sys
pins={"13":["cl_mainline_coord_resume_20261226\\takeover\\OWNER_1308_20261226.txt","e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"],"19":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\common41.py","afab1e9e5a995001cfb6a81224ee7d52bb3c773e1ad1a5ce4e766ef8522b6c38"],"21":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\mtr_parent29.py","d3b6f1c37ef4b74a9b8a5236f5b22a8d4c991f140a220a1c1ed90861738bd2e4"],"27":["cl_mainline_operations_20261222\\REVIEW_RELEASE_07.tsv","36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"],"301":["cl131_post_seed2_tools\\phase_b\\ssh_log\\12741_10.4.42.241\\stdout.txt","8d448727bf4ea631f062a849c7bcddd85fefe8c81baf83f9b0d2fb188c2df4b7"],"335":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\fit29\\dual.py","0f6c503067c2e9e82c1621e43816efcfaa1ca060cd946bc8a8b0ca697304a66e"],"505":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\postjoint_pc_1227\\post27.py","527b28de253313a97affcde67e4e8575cd7d6acb9db1a188dca83164409b27af"],"1210":["cl131_post_seed2_tools\\phase_b\\ssh_log\\12746_10.4.42.241\\meta.json","42f9e408f21f82ec2a34db6d4177a4a0c4c4e157b88f2f5598d233f645eeba99"],"1225":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\main_held_pc_1227\\records\\receipt_restore241.txt","0940bfa6c43a00576d6f33de71f32591e3a603ecc77ad0b141a8812ed8c9b3fe"],"1252":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\fit29\\joint.py","88ae5337070ce4e95147db974fd5c5c947de61fc07ac90ff0e9bb9be89f83d14"],"1423":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\same_scope_r2_pc_1227\\first27.py","120435523ed9eee2d7087b3ffc4fc154968afc3a5e0573e4ad14f164a3ed0996"],"1509":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\main_held_pc_1227\\receive_after_timeout.py","e9216a77a8872ebbbc7f246c76c9cccf9215c3d7eb8402ff37460201531b4e89"],"1510":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\main_held_pc_1227\\request_held.sh","72db2c0a1841568656e1d54bc586426f6b8d0b075d47789311ed919d04d56bb3"],"1513":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\run1_1226_pc\\RELEASE.json","c03926121d22c94164fa4a17975b1982fde2dbefec9bd0f6593d9dd0c54f30c9"],"1514":["cl131_post_seed2_tools\\phase_b\\ssh_log.py","a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"],"1516":["cl_mainline_coord_resume_20261226\\takeover\\OWNER_SC_GIVEWAY_20261227.json","e819eeac0483b5a391a7606d438ba03cf63e25de1fd1e9908d55267ddba4fcf8"],"1522":["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_SC_GIVEWAY_241_PC_20261227_r3.md","7f54cebf3f29518129dc5858bf6470afe6c4fe7c18240ffbfe0051152b10ac64"],"1523":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_SC_GIVEWAY_241_PC_20261227_r3.txt","d0004ec0b2e52cf6a803eca21801371c53f8fea4480c984c09bc913df38c9f32"],"1538":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\accepted_admin.py","fd0596c14af5c859d0b1add04f222df6a8b68f2c83d9c0cc094c0c5db48fe42c"],"1539":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\accepted_pc.py","64df4de2c7cdc5190e0b9c0d1666fad1dd037dd7e2fe928522f985e96c26d811"],"1540":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\pinned_math.py","13818484865d6755cd698ceb30d3d316a54875e345fd7e53127d59120c92fa24"],"1541":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\visit_first.py","6806c32c5e4716c841a0f3b74959ab0f0d40dc2e1676bee1459952257e515402"],"1542":["cl_mainline_coord_resume_20261226\\takeover\\RECEIPT_MTR_ONE_VISIT_BASIS_20261227.md","f7e6b48d48f297f5c6cf0fad8f0353696e02ef8a0144c73d251446ddf08bf5ef"],"1543":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RECEIPT_MTR_ONE_VISIT_BASIS_20261227.txt","c20985f4bb1f9427f5604bbbb63ede28a30274c490abf240012df41863c93676"],"1544":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\visit_admin.py","db99419c68457be76f8102546ed64fca240da3bb9b87985e46ab60ce6bd3edc2"],"1545":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\FIRST_VISIT_REVIEW_27.md","236d770828386e4a9570307d970d563dd23851f395b0bd5eaf80037abff57297"],"1546":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\CLAIMS_FIRST_VISIT_REVIEW_27.txt","17d13bf5a5814cfadac8f058e5909e27362140662973cd2c5765c3fb78e18dd7"],"1547":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\source_cg.py","5c2e3e3900cab40e9347c0ec10cab0693a4312063465bbd57977a32fa0eb577b"],"1548":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\authority_visit.txt","b7648e929e91d1232a427b572d8f8c786a64e4488a37d8358fbac0d03c1cee51"],"1549":["cl_mainline_coord_resume_20261226\\takeover\\records\\sc_one27_donor_schedule.json","51c693b90e46ff585f9e217e0d669c6290557d2ecaf37b896aa096310c623720"],"1550":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\supervise.py","af3161caa81ddfad81235c1787fa3cea763f594417873f2655eff73ec03df88e"],"1551":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\visit_tail.py","129e5e0926837f970860fca8bfba20cdfdffc89327d7cc47f7e86ea802ec1005"],"1552":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\borrowed.py","f5a841fe13d28e95205290b58dc42cd006c045bdfc1f30ac7ed35b91b7dc991b"],"1553":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\assemble_visit.py","2c6c694683653efc1c96ac36c0a6a9696363be967331270e093451a6538d0575"],"1554":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\one_visit.sh","1d7501bbdf8a6174caf4fab98becd8ce9fe6d6472d8eb1d0289b10674665fa10"],"1555":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\contract.json","071010cd7b3d97d00609d508e7bd5c7616f4d10e1bb11ec5ac4ea4dacbdacca8"],"13004":["cl1329_keyan11\\b2_1226\\b2_item4_03.py","890ca0de8955b2f679be0e73af37fb8b379e0245fa5fe2cd6623893cf788bc30"],"13043":["cl1329_keyan11\\deep_1225\\deep_02.py","72d391a8c26648bb85158ccc1751d09b123055fd6637fc17a91eb476516cf5e2"]}
def sha(b):return hashlib.sha256(b).hexdigest()
def check(k,a,b):
    print(k,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
def own():return sha(Path(__file__).read_bytes())
check('before',own(),sys.argv[1])
src={}
for k,(f,h) in pins.items():
    v=Path(f).read_bytes()
    check(k,sha(v),h)
    src[int(k)]=v.decode('utf-8-sig')
def chk_claims(n,N):
    ls=src[n+1].strip().splitlines()
    check('receipt:'+str(n),ls[1].split()[-1],pins[str(n)][1])
    check('result:'+str(n),ls[-2:],['flags: 0','RESULT: PASS'])
    lines=[r.split(' | ') for r in src[n].splitlines() if r.startswith('C') and (' | sha | ' in r or ' | exec | ' in r)]
    check('refs:'+str(n),len(lines),N)
    for k,kind,path,val in lines:
        if not(path.startswith('T5\\') and '..' not in Path(path[3:]).parts):raise ValueError(k)
        check(k,sha(Path(path[3:]).read_bytes()),val)
chk_claims(1545,44)
def bh(v):return sha(v.encode('utf-8'))
def assignment(obj,key):
    nodes=[x for x in obj.body if type(x)==ast.Assign and getattr(x.targets[0],'id',None)==key]
    check('unique:'+key,len(nodes),1)
    return ast.literal_eval(nodes[0].value)
decl=json.loads(src[1555])
for key,num in [('release',1513),('script',1514),('request',1554),('receiver_base',1539),('reference',301)]:
    check('contract:'+key,decl[key],pins[str(num)][1])
req=src[1554].splitlines(keepends=True)
check('first command',req[0].strip(),'nvidia-smi --help >/dev/null 2>&1 || exit 70')
check('approved interpreter',req[3].strip(),"exec "+json.loads(src[1513])['interpreter']['path']+" -IB - <<'SC_VISIT_27'")
check('end',req[-1].strip(),'SC_VISIT_27')
check('LF only','\r' not in src[1554],True)
program=ast.parse(''.join(req[4:-1]))
check('contract in request',assignment(program,'CONTRACT'),decl['contract'])
check('admin-closure',bh(ast.literal_eval(program.body[2].value.args[0])),bh(src[1538]))
check('reused admin',bh(''.join(src[1510].splitlines(True)[4:154])),bh(src[1538]))
r=src[1509].splitlines(True)
check('reused ACL',bh(''.join(r[5:36]+r[50:136])),bh(src[1539]))
check('base+supervisor',src[1544]+'\n'+src[1550]+'\n' in src[1554],True)
stages=assignment(program,'PROGRAMS')
check('stages',sorted(stages),['first','tail'])
for name,idxs in [('first',(1540,1547,1541)),('tail',(1540,1547,1541,1552,1551))]:
    check(name+' inside',bh(stages[name]),decl['programs'][name])
    check(name+' vs files',bh(stages[name]),bh('\n'.join(src[k] for k in idxs)))
def get_nodes(text,embedded):
    obj=ast.parse(text)
    seq=obj.body[:]
    if embedded:
        for node in ast.walk(obj):
            if type(node)==ast.Call and getattr(node.func,'id',None)=='exec' and isinstance(node.args[0],ast.Constant):
                seq.extend(ast.parse(node.args[0].value).body)
    for x in seq:
        key=None
        if isinstance(x,(ast.FunctionDef,ast.ClassDef)):key=x.name
        if isinstance(x,ast.Assign):key=getattr(x.targets[0],'id',None)
        if key:yield key,bh(ast.dump(x))
for target,specs in [(1540,[(1252,'need band'),(505,'Stop digest pin array bit matrix_proof unique latest decode need'),
    (13043,'CHUNK_ROWS draw_means strict_band ding'),(19,'registered'),(21,'GRADED'),(335,'COLUMNS'),(13004,'TEN'),(1423,'check read_w2 anchor')]),
    (1552,[(505,'mean_seed reduction ratio result agree exact paired_point donor')])]:
    included=list(get_nodes(src[target],True))
    for n,keys in specs:
        originals=dict(get_nodes(src[n],False))
        for k in keys.split():
            check(str(n)+'.'+k, included.count((k,originals[k])),1)
for sn in ['PIN_MAIN','PIN_HELD','PIN_RECEIVED']:
    check(sn+' receipt',assignment(ast.parse(src[1544]),sn) in src[1225],True)
check('after',own(),sys.argv[1])
print('RESULT: PASS')
