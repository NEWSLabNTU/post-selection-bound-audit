# Administrative signatures and source lines only. No program is imported.
from pathlib import Path
import hashlib,sys,json
def sha(b):return hashlib.sha256(b).hexdigest()
def check(k,a,b):
    print(k,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
def own():return sha(Path(__file__).read_bytes())
check('before',own(),sys.argv[1])
pins={"3076":["cl1332_mtr_nuplan_118\\pc_b01_scope_1228\\scope02\\REPORT_B01_SCOPE_02.md","936b5a0db9244843970ca23f538025a00708f5cddefe53200373fa370faaf08e"],"3077":["cl1332_mtr_nuplan_118\\pc_b01_scope_1228\\scope02\\CLAIMS_REPORT_B01_SCOPE_02.txt","c234e11355160449af81f20caaca0cfe9390956ee4995eac9a42667fdee65ea3"],"3079":["cl_mainline_coord_resume_20261226\\takeover\\records\\owner_oldfour28.json","9b64fad55d3b78f57c985f11c4c62bcf8244a422444e26fe84ea91c1ace876cb"],"3080":["cl_mainline_coord_resume_20261226\\takeover\\records\\owner_twohold28.json","30d0dbf900e0f47b3f2fefd47029fb0fc0ed38f0aeb62e4da7af2c901a8d2db4"],"3081":["cl_mainline_coord_resume_20261226\\takeover\\records\\owner_wfsummary28.json","765f2a1ecf5b89f8205ea831f60e6abdd94a7730c1b02e1bf9a25dbf27287292"],"3082":["cl_mainline_coord_resume_20261226\\takeover\\records\\owner_devhq28.json","27720475f9cb23b59ac567240a274667db236a368c236dcfed8c95be8b09215e"],"3083":["cl_mainline_coord_resume_20261226\\takeover\\records\\owner_08_B01_P01_28.json","50b8d2bf94bd5314688fbff9758a6117454bb7475ee8b726add5dd2504846412"],"3086":["cl_mainline_coord_resume_20261226\\takeover\\PREP_APPROVED_08_DIAGNOSTIC_20261228.md","74a1992d392d89beb27233d2e367ab4c5f4d812b6fb9669e0a36dabd0137b97b"],"3087":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_PREP_APPROVED_08_DIAGNOSTIC_20261228.txt","50a338989fdc187cf0a2fd47a7ba816bafa916c550205a096cef31abdcb1836f"],"3088":["cl_mainline_coord_resume_20261226\\takeover\\OLD_FOUR_ONCE_AND_WAYFORMER_SUMMARY_20261228.md","31ebce6867bc4f73ef89571a3591c3727e8ed34294de83bbb947fb6f3b436dfd"],"3089":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_OLD_FOUR_ONCE_AND_WAYFORMER_SUMMARY_20261228.txt","1fc6862dd1b6852c0cb9561023542144d5ceb00f218df8aa804e5e5f9c9cb5c4"],"3103":["cl_mainline_coord_resume_20261226\\takeover\\MT241_PLANTED_DIRECTORY_DIAG_PC_20261228.md","23473ef06904ccb67def52f1ee30da4af10534acce1a62307b4aba97adf88e82"],"3104":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_MT241_PLANTED_DIRECTORY_DIAG_PC_20261228.txt","9f8a7dc4b57bc56af3a7686be4e8b844e8a27728a1fc012101c65348c8b48389"],"3113":["cl1329_keyan11\\b2_1226\\evidence_link_pc_1228\\LINKS_AB_NDP_PC_20261228.md","8987b645a2be6b9e53f352d3ceaf21db1504398d755c3480376839613bae81cb"],"3114":["cl1329_keyan11\\b2_1226\\evidence_link_pc_1228\\CLAIMS_LINKS_AB_NDP_PC_20261228.txt","61e492de51aeadeecbea75258818ae243e08be933dda911d15d1d4fb1a24d5e7"],"3115":["cl1331_wf_nuplan_142\\evidence_link_pc_1228\\REPORT_WF_EVIDENCE_LINKS_PC_20261228.md","2a7b3b1c042d227d0a290ae5e4bcbaa28583711b815db058baa93d422ac968ad"],"3116":["cl1331_wf_nuplan_142\\evidence_link_pc_1228\\CLAIMS_REPORT_WF_EVIDENCE_LINKS_PC_20261228.txt","247c5e947547a9846c2a08fdd0ca7e43175500b55936517b598e5f8705d0e6de"],"3120":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_front_continue_pc_1228\\CUSTODY_STOP_CITED_28.md","cdf9e621e6f5b01b9a57a3ef39e60dcad6d4892d4cfddcf48a3b04d84dbd9acd"],"3121":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_front_continue_pc_1228\\CLAIMS_CUSTODY_STOP_CITED_28.txt","3168f55686746d73ab46e3cac631b45ce8b4bedb4eb35c6dca26b1a31f34086b"],"3136":["cl_mainline_coord_resume_20261226\\takeover\\ORDER_118_ENV_B01_ONLY_20261228_r4.md","0eec5a5d5bfec9db481c2691dc2de43c054091281ebc7b2d3705f79249fceb35"],"3137":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_ORDER_118_ENV_B01_ONLY_20261228_r4.txt","f9a2047e3d88756596500fff80b99e38ebebc779a52c03fd3dbc4f9b18a2401a"],"3142":["cl1329_keyan11\\b2_1226\\evidence_link_pc_1228\\REVIEW_T1_ONCE_PC_20261228.md","262245a5762dea2d2bc66bd650ed50c85ede4b26e8cb98529ba139183da56df6"],"3143":["cl1329_keyan11\\b2_1226\\evidence_link_pc_1228\\CLAIMS_REVIEW_T1_ONCE_PC_20261228.txt","6df13b892918ba3f9ea8bb5d617ef3e4dae2a1e2742cdedeaea478649cbcd633"],"3144":["cl1329_keyan11\\b2_1226\\evidence_link_pc_1228\\REVIEW_AB_ONCE_PC_20261228.md","9e8e0143e41ec690e4e9d4a8627268d1f54446448da72c3ae6d1d6a1063d54cf"],"3145":["cl1329_keyan11\\b2_1226\\evidence_link_pc_1228\\CLAIMS_REVIEW_AB_ONCE_PC_20261228.txt","e63651feeb2ebddbb0f30ef654f5a29008801e61b765e72065c481f331b3bf91"],"3146":["cl1331_wf_nuplan_142\\dev_summary5_pc_1228\\REPORT_WF_DEV_EXISTING_SUMMARY5_PC_20261228.md","bcbc8d8d6ac57811f800dbb98fc698be21eb247d55d384d027224ebe9a7a757f"],"3147":["cl1331_wf_nuplan_142\\dev_summary5_pc_1228\\CLAIMS_REPORT_WF_DEV_EXISTING_SUMMARY5_PC_20261228.txt","c254cfff7f532e7a8c63e3eee843cbe5512c036d190b9cbd254b96e19939fe08"],"3152":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\evidence_link_pc_1228\\records\\test_ack28_r2.post","5c96a6cdff7ddb5589e5aa30beea89661c450fc4880a3d33066ea9c4161ae31e"],"3153":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\evidence_link_pc_1228\\test_ack28_r2.py","59a70ae06ecac5532ae6f46284edcaf75c31e3ac12c3d4fbd85d18af0a110bad"],"3158":["cl_mainline_coord_resume_20261226\\takeover\\DENSE_FIXTURE_LAYER_REVIEW_r2_20261228.md","db2e14deb654016d13c8a1a3502c78982810233499f6dbe3f751cab5459e05aa"],"3159":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DENSE_FIXTURE_LAYER_REVIEW_r2_20261228.txt","ccd902a988f7a77f9da82c2940dcd51235d314bd3fa4888713a6089997887525"],"3163":["cl829_mtr_formal_training_entry\\exec\\eval_4090_118_20261212\\records\\dev08_diag_118_env28.txt","a5bdf115bce50f35556d882a0d84f83011690467e108b66b8b4df6ab9f0eca52"],"3164":["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\b01_diagnostic_1228\\REQ_D01.sh","7682ac18b161099c4db37c0db6b0f192f57d3559031219b80efc1aec183bbb6c"],"3165":["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\b01_diagnostic_1228\\REQ_G01.sh","2f9894d1bcea52bf00ca82c18e79f435fa1300f4fb37a31b1ee3a7f6ca5affa7"],"3166":["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\b01_diagnostic_1228\\PLAN_CHECK28.txt","40db528a4ce8f0b6b2f66707580d5158b7f630ccfeada3f08a4a7297307260cf"],"3168":["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\b01_diagnostic_1228\\records\\check28.txt","6f69bf28d7dcc664a361e07e7218e700b0b9cebdb84b9b09e683d06dd7f3535e"],"3180":["cl_mainline_coord_resume_20261226\\takeover\\ORDER_118_D01_G01_PARALLEL_20261228_r3.md","bcb66fdc917bcb298362ba9b10553614c3dd6a77d6d6d5602ceb56271856d4af"],"3181":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_ORDER_118_D01_G01_PARALLEL_20261228_r3.txt","3fe6dc14d91c89ca2da05dea3039a0bb8caf2edd3eea2ad95c40a4d38ce40730"],"3182":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_pre06\\site241\\b02_start.part","ea8108270ed21137f6f2182f0866715218e72f87e82876240f0de59ef1c9e17b"],"3183":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_pre06\\site241\\c01_fetch.sh","08dc5446955bb5aae48c8ead6c9c475417317f07e1a720c2bcfbca9999af2d7f"],"3187":["cl1328_wf_origin\\evidence_link_pc_1228\\once28\\admin_once.sh","600d584fde48b2378b70ff16a5f892e81bebf3a963129b0ad21a7376866f3622"],"3188":["cl_mainline_coord_resume_20261226\\takeover\\CUSTODY_AND_ROOT_CONTINUE_20261228.md","20903b89976057f91d6c5cc86db8cf6fef8232454b449584f9aa8c998645445b"],"3189":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_CUSTODY_AND_ROOT_CONTINUE_20261228.txt","8662f4611b4c3bcaf02066d7928cbd2234a63e5f5022b16bdc1587f1179557ce"],"3191":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\evidence_link_pc_1228\\layers_a5_01\\records\\outer_only.post","80335465bfa54fe19a3eaa463895a379ae3eb7f10d6e1567baa3d1af92c539a8"],"3194":["cl1328_wf_origin\\evidence_link_pc_1228\\once28\\records\\admin_test.txt","ccc4b5984652989e14eb6b439de61cb92e7e87ae8c029f9898a7c6a48a18997f"],"3196":["cl829_mtr_formal_training_entry\\exec\\eval_4090_118_20261212\\records\\dev08_cause28_D01.txt","fa1335e06d9412205a04beabea3a03bcf94a31ae4c253700144f31931913f484"],"3197":["cl829_mtr_formal_training_entry\\exec\\eval_4090_118_20261212\\records\\dev08_cause28_G01.txt","8b6d5e1d429ab468fb2c8fd718a8112548c5ef79c4d8652d67453ae4ca37394d"],"3198":["cl_mainline_coord_resume_20261226\\takeover\\NEW_ENV_BINDING_AND_SCAN_28_20261228.md","d1bd51e75ce30de224eee445ecf25a967c430f6616ecfb8d9d04ad5097be0667"],"3199":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_NEW_ENV_BINDING_AND_SCAN_28_20261228.txt","aa98289aed5cbe03825ed79a3d0dd0f4965081cabead42b0f4d20c5eb1b07fc4"],"3201":["cl_mainline_coord_resume_20261226\\takeover\\AB436_HANDOVER_ADMIN_ONLY_20261228.md","eaa2c37286673adfafe487af54b3fc264b8dff633f99a5ae76ee77cdd5ba6977"],"3202":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_AB436_HANDOVER_ADMIN_ONLY_20261228.txt","8268640b872d4982b343f24241dbda703d89a645f974a80b21dc03d6b2b162a1"],"3203":["cl_mainline_coord_resume_20261226\\takeover\\records\\worked28.json","96c3ec676b3ec76aca353fb101e89f19eff2937d0a8eb4aa6e3280a62bb970e1"]}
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

for i in [3076,3086,3088,3103,3113,3115,3120,3136,3142,3144,3146,3158,3180,3188,3198,3201]: rc(i)
answers=["同意，限缺项各一次","暂不实算","同意，仅补这些现成汇总","暂不补","只准查已有汇总","同意，限原样本无标签查因","暂不签，维持原停点"]
dec=[json.loads(buf[i]) for i in [3079,3080,3081]]+json.loads(buf[3082])+json.loads(buf[3083])
check('count',len(dec),7)
for i,item in enumerate(dec):
    v=item['source']
    check('owner'+str(i+1),json.loads(v['questionItemId']),['request_user_input_async','call_83e469e06fab4890832e814c3c7c8b3f',i])
    check('choice',v['answer'],answers[i])
z=json.loads(buf[3203]); sent={}
for r in z['orders']:
    check('target',r['sent']['threadId'],r['target'])
    sent[r['id']]=r['sent']['turnId']
    for i in [r['i'],r['i']+1]:
        check('dispatch:'+str(i),pins[str(i)][1] in r['prompt'],True)
check('original conversations',len(sent),7)
for name,item in z['replies'].items():
    check('reply:'+name,item['turn'],sent[name])
    check('received message',bool(item['message'] and item['text']),True)
mark(3182,20,'$PWD/run');mark(3182,21,'$PWD/run');mark(3183,3,'run/planted/root/admin')
mark(3187,56,"if mode=='SUMMARY'");mark(3187,234,"MODE='IDENTITY'")
check('DENSE fixture only',sum(l.startswith('REJECTED ') for l in lines(3191)),7)
check('DENSE rejected versions persist',lines(3152)[0],'script_plan_same=True rc=1')
check('WF local',lines(3194)[-1],'PASS synthetic only 37')
check('survey',lines(3163)[-2],'SSH_EXIT 0')
for i,req,stage in [(3196,3164,'D01'),(3197,3165,'G01')]:
    t=lines(i)
    check(stage+' bound',t[2],'SCRIPT_SHA256 '+pins[str(req)][1])
    err=json.loads(next(l for l in t if l.startswith('ENGINEERING_STOP ')).split(' ',1)[1])
    check('stop',[err['stage'],err['kind'],err['at']],[stage,'AttributeError',20])
    check('no start reported',any(l.startswith(('BEGIN','RESOURCES','PROCESS_EXIT')) for l in t),False)
    check('exit',t[-2],'SSH_EXIT 1')
    mark(req,8,'from importlib import metadata');mark(req,24,'metadata.version');mark(req,174,'def metadata(stage):')
check('parallel sends',max(lines(i)[0].split()[1] for i in [3196,3197])<min(lines(i)[-1].split()[1] for i in [3196,3197]),True)
check('after',own(),sys.argv[1])
print('RESULT: PASS')
