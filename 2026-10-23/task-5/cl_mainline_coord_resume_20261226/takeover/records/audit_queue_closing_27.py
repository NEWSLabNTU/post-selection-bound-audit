# Administrative signatures and source lines only. No program is imported.
from pathlib import Path
import hashlib,sys,json
def sha(b):return hashlib.sha256(b).hexdigest()
def check(k,a,b):
    print(k,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
def own():return sha(Path(__file__).read_bytes())
check('before',own(),sys.argv[1])
pins={"2868":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_remaining_pc_1228\\STOP_REMAINING_EDITOR_28.md","9a641dc9040faeb2148178dc034f64daa76de6289f67505dda185c5b508dc763"],"2869":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_remaining_pc_1228\\CLAIMS_STOP_REMAINING_EDITOR_28.txt","af3456e0c536983f3cf96684006c5a831649cb825ec622cf3da141b71430c098"],"2870":["cl1329_keyan11\\b2_1226\\pc_r5_balance_1228\\PLAN_R5_ELEVEN_PC_20261228.md","3a90051869d2d9e5de99f113df9e8ad36755347256b15ef5e1e063b88bbfc795"],"2871":["cl1329_keyan11\\b2_1226\\pc_r5_balance_1228\\CLAIMS_PLAN_R5_ELEVEN_PC_20261228.txt","0ca43d456f58621e248992d83b961ff4addf1e60ab98de6e6108d97bab53b441"],"2872":["cl1329_keyan11\\b2_1226\\pc_r5_balance_1228\\records\\check_eleven.txt","87e481f367ea9eaf8c222ecb453aa99ddb30df1a88821d78cff882da1875ed47"],"2875":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_remaining_pc_1228\\records\\verify_remaining28.txt","3be1b016060de4265ba9be841795a202fe8c278256aba10cdba14af8eae15177"],"2876":["cl_mainline_coord_resume_20261226\\takeover\\RESOLVE_R5_ELEVEN_CITATION_20261228.md","8524036e16ee4214c7c8f5c49281118a80a3de441ff767f52b4de733d03ac4ea"],"2877":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RESOLVE_R5_ELEVEN_CITATION_20261228.txt","baaacbd42a4846bac9a8b16f9eaf36d5b0002364ed23c110d80ca61c4218d989"],"2878":["cl1331_wf_nuplan_142\\pc_parent_1228\\REPORT_WF_PARENT_PC_20261228.md","9ec598bc33369953dca7e44c250b29b06a5a0c4b3be149fd63d782e0a51a5544"],"2879":["cl1331_wf_nuplan_142\\pc_parent_1228\\CLAIMS_REPORT_WF_PARENT_PC_20261228.txt","277109fb9aaa86e30040bdf4ff69e3fa4ea89c8875ffae0dc6b2d51f190e8cea"],"2880":["cl1331_wf_nuplan_142\\pc_parent_1228\\ACCEPTANCE.md","15f5ca641826018967473bff6f44d3f9ae4fe51d826a0e0069e728ae3d164425"],"2881":["cl1331_wf_nuplan_142\\pc_parent_1228\\parent.py","0b368a6210c57a495f39d008d0371b388ddfc8a05cebaddaa98c13cadb61bbdd"],"2882":["cl1331_wf_nuplan_142\\pc_parent_1228\\exercise.py","134fbd73f629dfa1be83f1783d3cbf2b08715fe3d53aceb64736abd60cfb2c53"],"2883":["cl1331_wf_nuplan_142\\pc_parent_1228\\records\\exercise.txt","89c07c462a68aa2c29971799d0efac95c84b578c4aad979edb1964211deca27c"],"2884":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_remaining_pc_1228\\HANDOFF_REMAINING_28.md","d37643b6cc2ae7125403743e227eafc393cc2e21a77853dbf5eae8e189a8fa8e"],"2885":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_remaining_pc_1228\\CLAIMS_HANDOFF_REMAINING_28.txt","3c347fb904cd0222fcd0a8df233f07f757a7854f214724035686ddcb2c037e65"],"2886":["cl1329_keyan11\\b2_1226\\pc_r5_balance_1228\\REPORT_R5_ELEVEN_PC_20261228_r2.md","1d537407639dfdbca588f60e06e74bcbf6efbb1ab52c4fec44b1ddafc2978c1f"],"2887":["cl1329_keyan11\\b2_1226\\pc_r5_balance_1228\\CLAIMS_REPORT_R5_ELEVEN_PC_20261228_r2.txt","0c9072ed4e76eea65bdcc06f2acae7ae9463c6289edd570bfe68f3054685ca2b"],"2898":["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_MTR_SPEED_FRONT_PC_20261228.md","0dcedb9d21d2bb6a8d97fdc9d06a8d9f288d56f26e560a5322a1dedd4d52f369"],"2899":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_MTR_SPEED_FRONT_PC_20261228.txt","e8fd198bea3d74a1bff3d70110dab0860d339d86a691437af0cf85661c89b361"],"2900":["cl_mainline_coord_resume_20261226\\takeover\\records\\queue28_close.json","cc7d7c8b3351dae12af68c2a1a2f3335fe0f3b88109eb6e8259b5099822d1a0a"],"2903":["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\REPORT_DEV08_I01_r2.md","25f2cf3b11bf8a3aeefd027020cdccf67a42107baa5a3ada3c00fa0a1b319e77"],"2904":["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\CLAIMS_REPORT_DEV08_I01_r2.txt","e42c0baa2dfa2fb86ee7939c1b03c017191d8c37c681b7955c2d35e73fb37e00"],"2905":["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\REPORT_DEV08_T01_P01_B01.md","0d472cadb16c6b195a08279cee89c69f36c10639fac89d081a0edef4596ca1c7"],"2906":["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\CLAIMS_REPORT_DEV08_T01_P01_B01.txt","69e071492be7fd4d20d947fa40308e88e98ef84ea58d4c9a5b381ceb935a3b3d"],"2907":["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_DEV08_B01_SCOPE_PC_20261228.md","56be63a2bae53a9d0469351d53eadcbf953b57747a007ffbe4a63e24d1bea45d"],"2908":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_DEV08_B01_SCOPE_PC_20261228.txt","86f99aa36133653c8189300982d0494120d52f152141af1b3932935a6458d972"],"2912":["cl1328_keyan10\\wf\\cpu28\\inactive28.sh","7d25b56ae3a0da6c6955bec523323cea5781c0bbf08525e46ffd360930d82af2"],"2915":["cl_mainline_coord_resume_20261226\\takeover\\RESOLVE_CPU28_PATH_PC_20261228.md","604ee499ff3ab595d39c66cf93ca132c2dc32a7d503f59d2872dede9beafd450"],"2916":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RESOLVE_CPU28_PATH_PC_20261228.txt","113e240311fa2431becaab1eb005ca023196de55af64ee463ed089c770994cc8"]}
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

for k in (2868,2870,2876,2878,2884,2886,2898,2903,2905,2907,2915):
    rc(k)
check('eleven','positive 11 single faults rejected 32 checks 265' in lines(2872)[-4],True)
check('eleven exit',lines(2872)[-1],'exit observed 0 expected 0')
check('speed in PC',lines(2875)[-1],'RESULT: PASS')
check('wf in PC',lines(2883)[-1],'PASS 2 properties / 1 positive / 1 isolated arithmetic / 9 expected stops / PC in-memory only')
q=json.loads(buf[2900])
for key,role,pin in [('fix','key',2876),('next','mt241',2898),('scope','nu118',2907),('cpu','wf241',2915)]:
    turn=json.loads(q[key]['sent'][0]['text'])
    check(role,(turn['threadId'],turn['turnId']),(q[role]['thread'],q[role]['turn']))
    check('order',all(pins[str(i)][1] in q[key]['prompt'] for i in (pin,pin+1)),True)
    print(role,q[role]['status'],q[role]['message'])
check('after',own(),sys.argv[1])
print('RESULT: PASS')
