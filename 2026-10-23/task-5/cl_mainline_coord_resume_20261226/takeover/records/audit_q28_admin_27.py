# Administrative signatures and source lines only. No program is imported.
from pathlib import Path
import hashlib,sys,json
def sha(b):return hashlib.sha256(b).hexdigest()
def check(k,a,b):
    print(k,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
def own():return sha(Path(__file__).read_bytes())
check('before',own(),sys.argv[1])
pins={"1812":["cl1329_keyan11\\b2_1226\\pc_fallback_custody_1227\\HANDOFF_CUSTODY_PC_20261227.md","c64b245ad5f1bc61af86e673df630cb70f268285e68d2ecd02305dd47a119769"],"1813":["cl1329_keyan11\\b2_1226\\pc_fallback_custody_1227\\CLAIMS_HANDOFF_CUSTODY_PC_20261227.txt","f96e137f52463518117e43833dcfba41262bf57c5b570eba4d715921418ff37d"],"1814":["cl1329_keyan11\\b2_1226\\pc_ndp_first_binding_1227\\HANDOFF_NDP_FIRST_BINDING_PC_20261227.md","a3edc87c3987c263240ef1a98ee72253184fdb6ea88b756ebf00d1d543be3d5a"],"1815":["cl1329_keyan11\\b2_1226\\pc_ndp_first_binding_1227\\CLAIMS_HANDOFF_NDP_FIRST_BINDING_PC_20261227.txt","e090d231d3c02ac56d9c771284b45d4b3f29636c490f3f640ac4aecffed17ecc"],"1816":["cl_mainline_coord_resume_20261226\\takeover\\CLOSE_CUSTODY_PC_20261227.md","b42f4407444af6473106ddd39dee520ed2a590001177a92d1b2a49475c3802fc"],"1817":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_CLOSE_CUSTODY_PC_20261227.txt","2ad1e58f082c64b67cfc8de11421c87ae810a62750830d95941b4015104603a5"],"1818":["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_NDP_FIRST_BINDING_PC_20261227.md","20dd18416efa7cd12e81b108c5fd5ad0745f79500e36504f0c84a8dc24fc0560"],"1819":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_NDP_FIRST_BINDING_PC_20261227.txt","467c938f56000bf3a449d9554b5e74ff4fb3ddbd5119a832e4adbd038fa14777"],"2525":["cl_mainline_coord_resume_20261226\\takeover\\RECEIPT_K407_118_20261228_r2.md","0321b1d54e555a3010fc4a1f985521f428089cc4bccea629b8ee0d0a16d5d3fb"],"2526":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RECEIPT_K407_118_20261228_r2.txt","b5039c77befdc6dcaa468156126637b506bcb61fc62adb6adec59bc8925806a9"],"2701":["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_MTR_SPEED_CUSTODIAN_20261227.md","45476a605ba6ea40b04c933d66c50d63fca56c656768f16cc55a780c6a03d20d"],"2702":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_MTR_SPEED_CUSTODIAN_20261227.txt","2a846b383e13b65916ed417eaeb3f74d8a68f5e6babafb44682c49aa1276e9d0"],"2703":["cl_mainline_coord_resume_20261226\\takeover\\RECEIVED_MTR_SCG_12749_20261227.md","63005c08ea731c19e284e5b3704668ef6d976a29ec78dc33d38baa91011591e0"],"2704":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RECEIVED_MTR_SCG_12749_20261227.txt","dbf8844b74d58ecd67f0886c70f2590825b9c0c2f6473327a7125c28183c305c"],"2705":["cl_mainline_coord_resume_20261226\\takeover\\START_INVENTORY_S_CG_20261227.md","966a0dd8a86142ae499977a00f750bc46ffbd931dc789149ebc2f8d36929d5fa"],"2706":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_START_INVENTORY_S_CG_20261227.txt","af75a58615e570aa19115638099d882aca359603be22b2fc6e6f75638b90d14a"],"2707":["cl_mainline_coord_resume_20261226\\takeover\\QUEUE_FALLBACK_SUPP02_20261226.md","97e10e9848e224470c104097d1074736e6dae9c766bf7435ede5942959a9cb72"],"2708":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_QUEUE_FALLBACK_SUPP02_20261226.txt","cba577891fe32b0b89539b48b2f244df36cbe5857292f5ba8572aa17cbc3619b"],"2709":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_custody_pc_1227\\STOP_CUSTODY_FIRST.md","50e29a430c02f0b46dd61364aca64fbd4f5b3e7655964db7d69391005845de3d"],"2710":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_custody_pc_1227\\CLAIMS_STOP_CUSTODY_FIRST.txt","370dd922d62fa07f0262530d3183ba8eaef87687843aa9fd1a7886a5ed7a8a8a"],"2711":["cl_mainline_coord_resume_20261226\\takeover\\STATUS_CUSTODY_ORDERS_20261227.md","1f89681bcddb2245ed457d20acb263d2ae0aa5b97eb8a6dbd3c1f1c3a6172eb0"],"2712":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_STATUS_CUSTODY_ORDERS_20261227.txt","0f5810b966b928e3c68f280955c932e02421d6bb17ab3447297e2dcef9c6db1e"],"2713":["cl_mainline_coord_resume_20261226\\takeover\\RECEIPT_WF_FAULT_AND_WATCH_20261226.md","0f5f9e0c357544576402070c158f3cbc864eb4bcc33efe781a1423cb3be8fe2a"],"2714":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RECEIPT_WF_FAULT_AND_WATCH_20261226.txt","0ff5a30d6967156141db54755b262cb68d496868c7311285a079ecb139ad8a0e"],"2715":["cl_mainline_coord_resume_20261226\\takeover\\RECEIPT_R5_FOUR_AND_WATCH_20261226_r3.md","cb18b3d92f4d7962835ae1e4ccdb5f48a413744d8347739dbac3cff7e0b23d33"],"2716":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RECEIPT_R5_FOUR_AND_WATCH_20261226_r3.txt","521679bf590d1bd0035a54564332eafc3a18cdd98c8297e7fb91ca06034766ef"],"2717":["cl_mainline_coord_resume_20261226\\takeover\\RECEIPT_B3_SPEED_SYNTH_20261226.md","38c833e980213ece4a8ef783e06728029cef102e0da01f1c1d8d736374aec03d"],"2718":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RECEIPT_B3_SPEED_SYNTH_20261226.txt","15467cf0aad6e50bdfccd09b4ecfae4fdad7fe32fce0687e89d8c795016e2d9c"],"2719":["cl_mainline_coord_resume_20261226\\takeover\\RECEIPT_FALLBACK_COLUMNS_AND_QUEUE_20261226_r2.md","958900592f94672278fe60c86f468251bc2cf963f6bc182c0887ce46b54f0770"],"2720":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RECEIPT_FALLBACK_COLUMNS_AND_QUEUE_20261226_r2.txt","0ad97d4297845ec24c316b312c695dcbcc4bc6f04c77ac90020e9de1fa390185"],"2750":["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_SPEED_REMAINING_CUSTODY_PC_20261228.md","1f1f215757416fd93fe4fd218ad98f032422c539a7b30c359fd311af0ba702b3"],"2751":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_SPEED_REMAINING_CUSTODY_PC_20261228.txt","41db74348612c11857a41fa1321281c76a0a0213e231360b01ddc71b8d5cf2eb"],"2773":["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_WF142_PARENT_JOIN_PC_20261228.md","19676a421e7bc3483a40d5be5501b23331bc669e9bdc7ddcc52beeee790b44f6"],"2774":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_WF142_PARENT_JOIN_PC_20261228.txt","f326f2c03ae306ec6166176e4712b728f5eeaf961d7b3b4e1efb8c87bfa6d021"],"2785":["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_FOUR_RECEIPT_TRACE_PC_20261228.md","5f517bcc6a82ad77e52d6ab9c0d04408f57a99809a9b914b08d306c9bf862dde"],"2786":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_FOUR_RECEIPT_TRACE_PC_20261228.txt","14b71ff6034eaa4a335418e352e0c51c7f9e48fa5a177d147f7dd16291beba1f"],"2797":["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_R5_BALANCE_ELEVEN_PC_r2_20261228.md","e191fa3415f7b67c1842886eed551623ff5762696c7c3ddcf7ecfac1c41bdd7d"],"2798":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_R5_BALANCE_ELEVEN_PC_r2_20261228.txt","e051d5dc78d6316e8c2a2d7af952ec0c71315c382fbf5e50c57e65f363add1d5"],"2800":["cl829_mtr_formal_training_entry\\exec\\eval_4090_118_20261212\\records\\dev08_118_I01.txt","09a68b4b007037ffaf5fc6becbcac197e24e14913809d22ac677c799c46f16be"],"2801":["cl829_mtr_formal_training_entry\\exec\\eval_4090_118_20261212\\records\\dev08_118_B01.txt","10a6d1fa8c938fd14c5c3a8bb153c3009bbb0599992a9d6552267b134c0ea91c"],"2802":["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\records\\receive_I01.txt","4d042b5218c2fadb2a3aedab449e26a3ac4aabfc7b3255c8b2b9f28af90d06ee"],"2803":["cl1329_keyan11\\b2_1226\\pc_ndp_first_binding_1227\\bind_first.py","a4b21e4be3baf5da7cf6de9cc6f429d89649d498b08190eccd8005db58c4627a"],"2804":["cl1329_keyan11\\b2_1226\\pc_ndp_first_binding_1227\\synthetic_ndp01.py","228e3a5f949ee7a13bea45d1be05545a7e2cafbaccdbc1e6befaed51ec589dbb"],"2805":["cl1329_keyan11\\b2_1226\\pc_ndp_first_binding_1227\\records\\entry_delta01.diff","7d8f7932167de189f14af94861166c53d9bf6afcc8c8269b22f303b3817a03c4"],"2806":["cl1329_keyan11\\b2_1226\\pc_ndp_first_binding_1227\\PLAN_NDP_FIRST_BINDING_PC_20261227.md","cb8f4b097a4734d498dcf54b5f8354c5f2ed697c8e0ce6eefc3fb90880db1ef8"],"2807":["cl1329_keyan11\\b2_1226\\pc_ndp_first_binding_1227\\CLAIMS_PLAN_NDP_FIRST_BINDING_PC_20261227.txt","2a1aa9fa8b9922ddac2bf3d9800404ae91075407a5566e9a5f3fa070193998e1"],"2808":["cl1329_keyan11\\b2_1226\\pc_ndp_first_binding_1227\\records\\synthetic_ndp01.txt","ab98860bb716dae3f7a09c19fce032ab74e9755f931e6a271261c5a0a85eb0a1"],"2809":["cl1329_keyan11\\b2_1226\\pc_ndp_first_binding_1227\\records\\scan_ndp01.txt","1dec278657ffe6d4813d4707e6186208b9a04c65bc83bc4f1f67021ff108b62a"],"2810":["cl1329_keyan11\\b2_1226\\pc_fallback_custody_1227\\records\\zero_close01.txt","1d0c44a701fd462f505dd8d828532c8fc74620b3a57127a03e14d100439c8955"],"2811":["cl1329_keyan11\\b2_1226\\pc_fallback_custody_1227\\records\\zero_close_original01.txt","748e5a3cfb9709f29bb9707232327499743f3a9b2876ad0ea84437401701decd"],"2812":["cl1329_keyan11\\b2_1226\\pc_fallback_custody_1227\\records\\scan_custody01.txt","6c99fd9534b1456e551931b168caf17d7ad6039ca7babc4cb79e5ea8b307b8bd"]}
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

import re
for i in [1812,1814,1816,1818,2525,2701,2703,2705,2707,2709,2711,2713,2715,2717,2719,2750,2773,2785,2797,2806]:
    rc(i)
for i in (2810,2811,2808):check("admin exit:"+str(i),lines(i)[-1],"exit observed 0 expected 0")
check("no_lookup", "No source lookup or reassembly." in lines(2811),True)
mark(1812,17,'trace_cuts_01.txt')
for l,q in [(19,'ordered_ids_sha256'),(20,'fold_sha'),(21,'order_folds_sha')]:mark(1814,l,q)
s=lines(2808)
check('script-before',s[0].split()[2],pins['2804'][1])
check('script-after',s[-2].split()[2],pins['2804'][1])
for pre in ('candidate before','candidate after'):
    check(pre,[x.split()[3].strip("'") for x in s if x.startswith(pre)],[pins['2803'][1]])
pairs=[re.fullmatch(r"(P[12] .+) result observed '([^']+)' expected '([^']+)'",x) for x in s]
pairs=[m.groups() for m in pairs if m]
check("41 distinct planned occasions",len({n for n,v,e in pairs}),41)
for n,v,e in pairs:check(n,v,e)
check('normal count',sum(e=='pass' for n,v,e in pairs),2)
check('reject count',sum(e!='pass' for n,v,e in pairs),39)
for i,code,stage in [(2800,0,'I01'),(2801,3,'B01')]:
    a=lines(i)
    end=[json.loads(l.split(' ',1)[1]) for l in a if l.startswith('END_08 ')]
    check(stage,[(e['stage'],e['rc']) for e in end],[(stage,code)])
    check(stage+' ssh',a[-2],'SSH_EXIT '+str(code))
    print(a[-1])
check("receipt",lines(2802)[-1],"RECEIVED I01 rc=0 log="+pins["2800"][1])
b,=[json.loads(l[4:]) for l in lines(2801) if l.startswith("B10 ")]
check('B worker exits',b['worker_rc'],[0]*8)
for k in ('status','orders','orders_wanted','max_xy_mm','informative','controls','controls_over_1mm','over_0_1mm','over_1mm','top1_changes','kept_changes','base_differs_from_certificate'):
    print('B10',k,b[k])
check('B disposition',b['status'],'over_line')
check('after',own(),sys.argv[1])
print('RESULT: PASS')
