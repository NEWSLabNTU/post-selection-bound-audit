"""PC only, existing authorization and administrative evidence. No candidate execution or H5."""
from pathlib import Path
import ast,hashlib,json,re
T=Path(__file__).resolve().parents[2]
FILES=json.loads(r'''{"C01":["cl1332_mtr_nuplan_118\\exec\\WALK_MTR_NUPLAN_DEV_SCORING_0607_20261225_r2.md","bdfd614325522acca5300bdc8be1ea93abcac7d07d0c540bebce20d20dbf740e"],"C02":["cl1332_mtr_nuplan_118\\exec\\EVIDENCE_MTR_NUPLAN_DEV_SCORING_0607_20261225_r2.md","10ea32c60c2455005ba1a52440c0550e9c0d087d931376eaa0dce82253a16bc2"],"C03":["cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\access_io.py","bfd80d4318b20d7963af8cea7f77dbc6747eccb0b92d6c28d9acaef7a9039ecb"],"C04":["cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\scoring_entries.py","c9097faceb75cfebbaafc4cf5f75bb026c6459cebf3738ad62ed26d899e5dcc3"],"C05":["cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\registered_scores.py","74459d6e5716784bdb3c448908eecfb132f72e04295888a5fe9cebfccee887f9"],"C06":["cl829_mtr_formal_training_entry\\exec\\mtr_scoring_20261212\\bundle_s06_r2\\DIFF_vs_wayformer_s07.diff","8bf15f4ecf210beba3d4b7e2b6b5a5b3bfc586534eec2c9a9ce9a51c2ccbd9f9"],"C07":["cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\preconditions.py","f16d687fd0378a01af7ecd1a05c3771ae61d24a577c00804f694209c058f0d60"],"C08":["cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\wfledger\\scoring.py","0b5cd29df584a2491e69c55aa114da418c5a4c683398e1fcacc778013f9fd07e"],"C09":["cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\wfledger\\storage.py","3cc9ddaa5fa62276485ecfc46a34a9a0ccd09a6d286f7eeaa362cfa7a91e2c65"],"C10":["cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\order_gate.py","1af2c709543e5be5ecece7b2150b4760c333a2f9ef3eee6ab8f5937a6dad21ed"],"C11":["cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\packing_gate.py","9119af799c85100e1df7f6c95dbbefdf98fdfa5f6047986f6a6c51cceda10b45"],"C12":["cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\mtr_binding.py","e0e3b3c5b0de9e2d69e91504cee377ddc81750a9dee47be38aaa5f7b43698bde"],"C13":["cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s07\\candidate_01\\mtr_binding.py","b247c9cab43f82cf9f32fa46cac8cec6c65f0a25280011fd16cb203fb20719dd"],"C14":["cl_mainline_mtr_nuplan_dev_20261225\\CORRECTION_01_ORDER_READING_20261225.md","8d638fd8caa3b9e0d82a22c4df07c8d2c14e9381752f48ad2e568aeca5354bce"],"C15":["cl1332_mtr_nuplan_118\\exec\\REPORT_MTR_NUPLAN_DEV_PREP_20261225.md","29b6448e70a2f15e63d5b03917f9922bb6342a7e0ead32ac74fb9d10ea43b1b3"],"C16":["cl_mainline_mtr_nuplan_sign_20261226\\SIGNATURE_TWO_SENTENCES_MTR_NUPLAN_0607_20261226.md","3b88f802f785bb6cf7144222ccbca9efd1f50b5551a7c5f5f4372e3eb6650775"],"C17":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_TAKEOVER_RECEIPTS_20261226_r2.txt","6e07d5dfcf603d6401219cc152f09b1867fea35a5ac7beb2c0c4e326fde10e89"],"C18":["cl858_handoff_wayformer_review_4\\nuplan_142_short\\posttraining_consult\\executor_prep\\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md","291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d"],"C19":["cl_mainline_mtr_nuplan_dev_20261225\\JUDGEMENT_MTR_NUPLAN_FOUR_ITEMS_20261225.md","a3f7a695a34d7e2170cdf2e3c840de60fd312fef8a38ccffd5ee7ebd82a7cb8d"],"C20":["cl_mainline_coord_resume_20261226\\takeover\\TAKEOVER_RECEIPTS_20261226_r2.md","195cba5bc8156b06031c919c6c0c3743a4de504845328d147b53318ffa4f0246"],"C21":["cl1332_mtr_nuplan_118\\exec\\site241\\out\\d13_sign_real_01.txt","dc7473502408d9db74224d4d3f809a5b08343ee7a4e87f98c8d0fc425f9014ad"],"C22":["cl131_post_seed2_tools\\phase_b\\ssh_log\\12665_10.4.42.241\\meta.json","ca1b0c5f1bbc10faa90efaea3faff3e022d48bf0b705c3718fec130a39474cb8"],"C23":["cl131_post_seed2_tools\\phase_b\\ssh_log\\12665_10.4.42.241\\stdout.txt","f6e9232ab32d3b8451670c554b239b630a17d18338b97e61a2bd35c832074728"],"C24":["cl131_post_seed2_tools\\phase_b\\ssh_log\\12665_10.4.42.241\\stderr.txt","e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"],"C25":["cl131_post_seed2_tools\\phase_b\\ssh_log\\12665_10.4.42.241\\request.txt","3d93b8ee1ad7a5fa5c6d3e062064aca83b78703e29f5bc26fb9676075841d121"],"C26":["cl1332_mtr_nuplan_118\\exec\\site241\\remote\\d13_sign_real.sh","0cd8cefedce1c9765436c7dbfdfae28fd2e1fb28e89b7d062bbd25c82eaab940"],"C27":["cl_mainline_operations_20261222\\REVIEW_RELEASE_07.tsv","36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"],"C28":["cl1332_mtr_nuplan_118\\exec\\dispositions\\sign\\make_real_send.py","1f70dc3ce87b5b2d2d794fd307ccb3afc3a2992757769adc10b2cd33536988c9"],"C29":["cl1332_mtr_nuplan_118\\exec\\dispositions\\sign\\PRE_RUN_SHA_sign_real.txt","91f367bdfba895ef2e8a37a1b1fbc1bba88f0010cd504c7886545d66ee4e892f"],"C30":["cl1332_mtr_nuplan_118\\exec\\dispositions\\sign\\ACCEPTANCE_PLAN_SIGN_REAL.md","de13e464e68985d304cbbc7d63686baa1053e9065098ee9932094e0f49afeeb9"],"C31":["cl1332_mtr_nuplan_118\\exec\\dispositions\\sign\\fill_signatures.py","4b7fa869250958343acc70f6176a6745ecea713a4752555b8eb7a6bd1e136327"],"C32":["cl1332_mtr_nuplan_118\\exec\\dispositions\\sign\\check_signed.py","241fd8bd2b08ce1d443f0ebf0435f134417591f92f4ba5e349e8063d84c2fc28"],"C33":["cl1347_coordinator_20261226\\OWNER_SIGN_TWO_SENTENCES_FSTAT_7B_1045_20261226.txt","57a982ece3f33a85be36f7c7532f423aec3cd1cfec83b4e8c19d8593d8a5deed"],"C34":["cl_mainline_coord_resume_20261226\\takeover\\check_receipts_r2.py","8940a66901ae02893ba7ce79bbf25bf008d992012a53095dbb9dadaefcc35876"],"C35":["cl_mainline_coord_resume_20261226\\takeover\\check_02.txt","efb3371b3c32b5cce92bfecd746c92cc45392bda752a1e15e731b2d7d35c8626"],"C36":["cl_mainline_mtr_nuplan_dev_20261226\\GATE_WALK_EVIDENCE_R2_MTR_NUPLAN_DEV_20261226.md","c7a508bfb2102d0b1266a498b307ffac081aedd20feb4b35eb1c7eea1e80bfc8"],"C37":["cl_mainline_mtr_nuplan_dev_20261226\\CLAIMS_GATE_WALK_EVIDENCE_R2_MTR_NUPLAN_DEV_20261226.txt","5d281853bf7c2570a96423dc22287b3dab3b3278586e5faf5307dae330497292"],"C38":["cl1347_coordinator_20261226\\HANDOVER_TO_CODEX_COORDINATOR_20261226.md","07a108e8a30ffd4f92bd0712907a2e15696e4ec3fa5498996655a41254edeaa1"],"C40":["cl_mainline_coord_resume_20261226\\takeover\\OWNER_1308_20261226.txt","e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"],"C41":["cl_mainline_coord_resume_20261226\\takeover\\ORDER_MTR_WOMD_241_KEEPWATCH_20261226_r2.md","a705f79b8a28ad722a3e4d210e2b910d6dfcc3f299e5900d3efec9d81eee584e"],"C42":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_ORDER_MTR_WOMD_241_KEEPWATCH_20261226_r2.txt","840592394a8690191bfc57ca00d1bdb2af0e89524a3bb654445f4e37e461a07f"],"C43":["cl_mainline_owner_mtr_womd_20261226\\OWNER_RULING_MTR_WOMD_20261226_1421.md","c5caedf78d3e2904652a3628f27b8c6345491725d2b07675220ef6374dc6b1f3"],"C44":["cl829_mtr_formal_training_entry\\exec\\eval_4090_118_20261212\\records\\score_gates_lookc_after08_w26151217.txt","5ab02a066f02b1e741b2efc14c37bb9146a3757dca55d254fd433f41353dbbcc"]}''')
def h(b):return hashlib.sha256(b).hexdigest()
def ck(k,a,b):
    print(k,'observed',a,'expected',b,flush=True)
    if a!=b: raise SystemExit(2)
def text(k):return D[k].decode('utf-8-sig')
D={}
for k,(name,d) in FILES.items():
    D[k]=(T/name).read_bytes()
    ck(k,h(D[k]),d)
for base,adj in [('C36','C37'),('C20','C17')]:
    x=text(adj).splitlines()
    ck(adj+' hash','draft sha256 after fill: '+h(D[base]) in x,True)
    ck(adj+' tail',x[-2:],['flags: 0','RESULT: PASS'])
G=text('C36').splitlines()
checks=[]
for line in G:
    p=line.split(' | ')
    if p[0][:1]!='C' or len(p)<4:continue
    path=T/p[2][3:]
    if p[1]=='sha':
        ck('owner-sent '+p[0],h(path.read_bytes()),p[3])
    else:
        ck(p[0]+' type',p[1],'line')
        val=path.read_text(encoding='utf-8-sig').splitlines()[int(p[3])-1]
        target=p[4].split('"',1)[1].rsplit('"',1)[0]
        ck('owner-sent '+p[0]+' line '+p[3],target in val,True)
    checks.append(p[0])
ck('20 administrative claims',checks,['C%02d'%i for i in range(1,21)])
meta=json.loads(text('C22'))
ck('original',[meta['n'],meta['host'],meta['rc']],[12665,'10.4.42.241',0])
for key,k in [('stdout','C23'),('stderr','C24'),('request','C26')]:ck(key,h(D[k]),meta[key+'_sha256'])
ck('no stderr',len(D['C24']),0)
ck('recorded bytes',D['C25'].replace(b'\r\n',b'\n')==D['C26'].replace(b'\r\n',b'\n'),True)
print('SSH',meta['start'],meta['end'])
out=text('C23').splitlines()
for seed in ['20261006','20261007']:
    for mode in ['fill','check']:
        ck('rc '+mode+' '+seed,sum(s.strip()=='RC '+mode+' '+seed[-2:]+' 0' for s in out),1)
    items=[]
    for key in ['FILE','SIGNED_FILE']:
        matches=[x.split() for x in out if x.startswith(key+' '+seed+' ')]
        ck(key+' count',len(matches),4)
        data={m[3]:m[2] for m in matches}
        ck(key+' names',sorted(data),sorted(a+'_'+b+'_SIGNED.json' for a in ['ORDER','PACKING'] for b in ['OWNER','RULING']))
        items.append(data)
    for name,d in sorted(items[0].items()):
        ck(seed+' '+name,items[1][name],d)
    for what in ['order','packing']:
        ck(seed+' '+what+' true input','PASS '+seed+' R4 the '+what+' gate takes it' in [x.strip() for x in out],True)
        ck(seed+' '+what+' counterexample',sum(x.startswith('PASS '+seed+' must refuse: R4 '+what+' gate, unsigned blank ') for x in out),1)
    ck(seed+' negative cases',sum(x.startswith('PASS '+seed+' must refuse: R') for x in out),12)
    ck(seed+' independent check',sum(x.strip()=='CHECK '+seed+' PASS' for x in out),1)
base=T/FILES['C03'][0]
for k in ('C03','C04','C05','C07','C08','C09','C10','C11'):
    name=FILES[k][0]
    ck('07 vs 06 '+k,h((T/name.replace('bundle_s06','bundle_s07')).read_bytes()),h(D[k]))
for k,seed in [('C12',20261006),('C13',20261007)]:
    fs={n.targets[0].id:n.value.value for n in ast.parse(text(k)).body if isinstance(n,ast.Assign) and isinstance(n.value,ast.Constant)}
    ck('seed',fs['SEED'],seed)
    ck('signed plan',fs['PLAN_SHA'],h(D['C18']))
    ck('formal & checkpoint',all(re.fullmatch('[a-f0-9]{64}',fs[q]) is not None for q in ('FORMAL','CHECKPOINT')),True)
ck('08 predesignated','use the checkpoint at completion of epoch 40 of its predesignated run' in text('C18').splitlines()[74],True)
ck('delta timing','before computing or seeing any formal or certificate policy gain' in text('C18'),True)
print('END. Existing admin records and source only. No new check on 241 or research files, no scoring/label access.')
