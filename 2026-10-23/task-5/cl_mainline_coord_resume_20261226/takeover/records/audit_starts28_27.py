# Administrative signatures and source lines only. No program is imported.
from pathlib import Path
import hashlib,sys,json
def sha(b):return hashlib.sha256(b).hexdigest()
def check(k,a,b):
    print(k,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
def own():return sha(Path(__file__).read_bytes())
check('before',own(),sys.argv[1])
pins={"3187":["cl1328_wf_origin\\evidence_link_pc_1228\\once28\\admin_once.sh","600d584fde48b2378b70ff16a5f892e81bebf3a963129b0ad21a7376866f3622"],"3210":["cl1328_wf_origin\\evidence_link_pc_1228\\once28\\pc_receipt.py","0cf4a85196fafa0435d27a66555fb334903d9c78400192fc679fab6b017c8728"],"3211":["cl1329_keyan11\\b2_1226\\evidence_link_pc_1228\\CUSTODY_CONTACTS_AB_NDP_PC_20261228.md","1415fb3dcd8e200c21e9a47eaf57dfecd5a810a5ffb82c1d7d036ebc8e77064c"],"3212":["cl1329_keyan11\\b2_1226\\evidence_link_pc_1228\\CLAIMS_CUSTODY_CONTACTS_AB_NDP_PC_20261228.txt","ed20ac901a7f479beffbef961bf6d1d6e07c9e63697af05f742d4831e7aa604a"],"3213":["cl1328_wf_origin\\evidence_link_pc_1228\\once28\\summary_once.sh","914e950288653fcffca53d339e81da14183b7797ece54088eb64e53c4ca08cee"],"3221":["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\b01_diagnostic_1228_r2\\REQ_D01.sh","54f2deb796a0789bec0ffad36bf2fe24a2451f44c1f065b9dc409b87673144ec"],"3222":["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\b01_diagnostic_1228_r2\\REQ_G01.sh","dab681f129007fd4b4e343245e88f9bf5e70e5eaee4987f299edee76acd9c086"],"3229":["cl_mainline_coord_resume_20261226\\takeover\\ORDER_118_CAUSE28_NEW_ROOT_20261228.md","12debdb500a6a17f2aedeb49aa68fa56c865ca982a4464cac090cabba16585ed"],"3230":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_ORDER_118_CAUSE28_NEW_ROOT_20261228.txt","7b060f0ba44ac8d299b9ace5b8826db83f2007758066611003b50e6729aaa34d"],"3238":["cl1328_wf_origin\\evidence_link_pc_1228\\once28\\HANDOFF_WF_PROVENANCE_PC_1228.md","89754a7ea6dcfaad4b9adf3580428457d1625a3dc8b54ae2a6c69c6e3ed7ab1a"],"3239":["cl1328_wf_origin\\evidence_link_pc_1228\\once28\\CLAIMS_HANDOFF_WF_PROVENANCE_PC_1228.txt","a7f79258173c85a6098acfd4c25a2d6b9907270fffad5fd1839c46e4b9a9ebef"],"3247":["cl_mainline_coord_resume_20261226\\takeover\\READ_WF241_IDENTITY_ONLY_20261228_r3.md","c4fbf6d5bf04f5d640710b8c3937e9b6e23c1aa01929f473cce7a43560cd5e68"],"3248":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_READ_WF241_IDENTITY_ONLY_20261228_r3.txt","9e3e601bb50a7223bf21d3543699dbb417f5b679a7d846b804858bbf1295f740"],"3251":["cl829_mtr_formal_training_entry\\exec\\eval_4090_118_20261212\\records\\dev08_cause28_r2_G01.txt","7e4a8b1ef4c4ce33570541de482da94dedb62f91afef5f626f0820c9236db00b"],"3252":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_front_continue_pc_1228\\ROOT_VERSION_HANDOFF_28.md","264f021164b08259ae0e468b570f5d454122164f715cb3c43b432dffc119fda3"],"3253":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_front_continue_pc_1228\\CLAIMS_ROOT_VERSION_HANDOFF_28.txt","a68e60a9e4853481e2c3aceda53af54f65a64f49e2c8fcf68d7d4450ca685f35"],"3254":["cl1328_wf_origin\\evidence_link_pc_1228\\once28\\records\\identity_live_r3.txt","5916b627429334212a2eaa3ec96415d328f705b630d031d1b43d5cb7b82f4291"],"3255":["cl131_post_seed2_tools\\phase_b\\ssh_log\\12753_10.4.42.241\\stderr.txt","bb0345f43f523ffc668f9895a4a7b01889896089719131337b4828be10c7a9f8"],"3256":["cl131_post_seed2_tools\\phase_b\\ssh_log\\12753_10.4.42.241\\meta.json","31a3c7ddc2099ded362419b331548efe6235b32a97468dd55cfa44ee956fa960"],"3257":["cl_mainline_coord_resume_20261226\\takeover\\PREP_RECONCILE_G01_PARENTS_20261228.md","b75366c5aa94849769066e36c69032beada3164dee74f2afd23c40c5d8ff3c1d"],"3258":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_PREP_RECONCILE_G01_PARENTS_20261228.txt","dcffd052f43423ba9c8954e1420be5d6fc7c519000ff4cfbb11d7efb63ba7ae3"],"3259":["cl_mainline_coord_resume_20261226\\takeover\\VERIFY_241_TRANSPORT_ONLY_20261228.md","f7d8e39288a6b455694c775909bdac09328a63952b8827577c95b094128af15d"],"3260":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_VERIFY_241_TRANSPORT_ONLY_20261228.txt","392b6dcec43ca80de03baf919c18e51267822256865c4e0c83df1cea0e0aa556"],"3266":["cl131_post_seed2_tools\\phase_b\\ssh_log\\12754_10.4.42.241\\meta.json","13906a3b5e5f2be4c557e12b6abf80fa11148ce2f86e4c8a183a38c0d69bf56e"],"3267":["cl131_post_seed2_tools\\phase_b\\ssh_log\\12754_10.4.42.241\\stderr.txt","bb0345f43f523ffc668f9895a4a7b01889896089719131337b4828be10c7a9f8"],"3275":["cl1328_wf_origin\\evidence_link_pc_1228\\once28\\DELIVERY_WF_RESTRICTED_SUMMARY_PC_1228.md","2a01778a102d1a930224c3210147fc9a66f3345a7d9d0ab43d3a8042dfbfa910"],"3276":["cl1328_wf_origin\\evidence_link_pc_1228\\once28\\CLAIMS_DELIVERY_WF_RESTRICTED_SUMMARY_PC_1228.txt","4609b02a8bae9aa0a1f1eefdb72cc0995f5d210a536826ab8f321350ce0f9e76"]}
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

import ast
for i in [3211,3229,3238,3247,3252,3257,3259,3275]:rc(i)
for i,stage,w in [(3221,'D01',3),(3222,'G01',4)]:
    p=Path('cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records')/('dev08_cause28_r2_'+stage+'.txt')
    with p.open(encoding='utf8') as f:t=[f.readline().strip() for _ in range(9)]
    check('bound',t[2],'SCRIPT_SHA256 '+pins[str(i)][1])
    check('workers',json.loads(t[6].split(' ',1)[1])['workers'],w)
    r=json.loads(t[8].split(' ',1)[1])
    check('begin',t[8].split()[0],'BEGIN')
    check('stage',r['stage'],stage)
    print(str(p),t[0],t[7],t[8])
check('G01 process',json.loads(lines(3251)[9].split(' ',1)[1])['rc'],0)
check('G01 receipt',[json.loads(lines(3251)[10].split(' ',1)[1])['kind'],lines(3251)[14]],['KeyError','SSH_EXIT 1'])
mark(3222,198,"m['orders_sha256']")
program,d=ast.literal_eval(lines(3222)[281].split('=',1)[1])['neighbours28.py']
check('embedded code',sha(program.encode()),d)
runblock=program.split('def run(a):')[1].split('def geometry_facts')[0]
check('geometry writer: job, rows, orders',[s+'_sha256' in runblock for s in ['job','rows','orders']],[True,True,False])
check('actual order guard',"G.sha(raw) == a.orders_sha" in program,True)
for m,e,n,q in [(3256,3255,12753,pins['3187'][1]),(3266,3267,12754,sha(b'nvidia-smi --help >/dev/null'))]:
    o=json.loads(buf[m]); check('real request',[o[k] for k in ['n','host','rc','request_sha256','stdout_sha256','stderr_sha256']],[n,'10.4.42.241',255,q,sha(b''),sha(buf[e])])
    check('timeout','Connection timed out' in lines(e)[0],True)
    print(n,o['start'],o['end'])
check("before action", "mode in ('SUMMARY','IDENTITY')" in buf[3210].decode(), True)
check("WF bind summary", pins['3213'][1] in buf[3275].decode(), True)
check("schema receipt",'RESTRICTED_WIRE_ONLY' in buf[3210].decode(),True)
check("role of identity", "RESTRICTED_WIRE_ONLY" in buf[3275].decode(),True)
check('after',own(),sys.argv[1])
print('RESULT: PASS')
