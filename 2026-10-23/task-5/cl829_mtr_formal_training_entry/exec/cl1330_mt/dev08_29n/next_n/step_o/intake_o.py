"""Station 241 PC-only intake and receipt harness. 29O."""
import sys,os,subprocess
from pathlib import Path
from hashlib import sha256
here=Path(__file__).resolve().parent
root=here.parents[5]
pins={
146: ["cl_mainline_coord_resume_20261226\\takeover\\DEV08_ASSEMBLE_29O.md","b2424b6ca5cb1149a2b665ec572017151fee8b5cebcaa4422cac18b2203ad6a6"],
147: ["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DEV08_ASSEMBLE_29O.txt","341f76768b824fcf7b3e064f7d5c172ae81d4dbd7c40b3825e2524def3f20f93"],
124: ["cl_mainline_coord_resume_20261226\\takeover\\OWNER_1308_20261226.txt","e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"],
4: ["cl_mainline_operations_20261222\\REVIEW_RELEASE_07.tsv","36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"],
3: ["cl635_skills_release_active\\DISPATCH_CHECK_DISCIPLINE_v4.md","32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"],
111: ["cl_mainline_coord_resume_20261226\\takeover\\records\\owner_primary29h.json","e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"],
6: ["cl_mainline_mtr_nuplan_heldout_20261225\\DECISION_MTR_NUPLAN08_AND_HELDOUT_PATH_20261229.md","730d7f168c8367a0fe650b5f34c12372a977ed456329e540aa028df125026dd1"],
15: ["cl_mainline_coord_resume_20261226\\takeover\\OWNER_MTR_08_SIGN_29M.txt","2dc269c712b500dd745d28e218f68949fead82ac8913a4082b24cfae727ba9a3"],
112: ["cl_mainline_coord_resume_20261226\\takeover\\records\\owner_primary_29n.json","4f496a7374339ebf846b6328c8145c40942b75941931b766bb2ad58bb193732b"],
109: ["cl_mainline_coord_resume_20261226\\takeover\\PRIMARY_SIGN_AND_ENGINE_29N.md","201f4cc74507c08905872c051412234177a1a09ed2c779379ae419ac5fc71d52"],
110: ["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_PRIMARY_SIGN_AND_ENGINE_29N.txt","84b9e8ad8241c6cc71c7659f7a8e21b98cb55f9983bf3117d950b93b878a50a9"],
144: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\HANDOFF_NEXT_08.md","43c9d9f9682f332546b794ed279d738a8264b1bfea793a53625b0e30186a93c4"],
145: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\CLAIMS_HANDOFF_NEXT_08.txt","64192ac485dac40823f18884a5fa4d73e9ddb192f73922f6d6bbc76b393c7f32"],
148: ["cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\next_n\\HANDOFF_08_N.md","0af554d955fcbc1cf57b692d44eba1cfd9fa62173dfafe88696aeb8973ec1136"],
149: ["cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\next_n\\CLAIMS_HANDOFF_08_N.txt","a07d6aa799aceec9a4c5385f2e8b6ed585f92a95befe0c5b2fdb4cf99313a732"],
8: ["cl1332_mtr_nuplan_118\\dev08_29m\\REQUEST_DEV08_F3_29M.md","fc1ba7e9b47a957992e4152aad71e57c05c662208c6d39cb750834bd9af8a21b"],
132: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\overlay08\\mtr_binding.py","d1cadda161afa137e3983e1ce518165851b78a266d387dc9187de0d71713326f"],
133: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\overlay08\\dev08_entry.py","971fe9e6642c56357f21eec4f7c29820e54ff7f4fedbd5fb4303d2d9b4411a6c"],
134: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\overlay08\\observer.diff","585f3970f68e572bfe145fcb7cc7eae55213512e88c6460ed6785fc2bb2a93fb"],
135: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\overlay08\\BINDINGS_08.json","00a673de5aef6d88e0a6b165556f3588329c3b5c9d35becd4b036e3f5141d7c4"],
137: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\VERSIONS_08.json","7d928ac3b4606ae1efc44f5d0bdebc3c7078c93edb74ecd5716e2bb4ad59a34c"],
139: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\records\\verify_d.txt","8dd37ecd6ddeb3d0cbab47661711a590b208dfd2cfdaf9ec6d24404234ef7075"],
150: ["cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\next_n\\records\\test_issuer_n.txt","79402a0fb15767cc18ba3e01af3335a60a96de03428f1715d156b81774ae6767"],
151: ["cl_mainline_coord_resume_20261226\\takeover\\intake_29o.py","55a729f0d656d6dd972c48306d1899126ad3593760565d9ac6013d36dd565386"],
152: ["cl_mainline_coord_resume_20261226\\takeover\\records\\intake_29o.txt","6e4afde41875b056787513b97f59a8cd6bcce965def3104f1437ac257363fbc2"],
17: ["cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\scoring_entries.py","c9097faceb75cfebbaafc4cf5f75bb026c6459cebf3738ad62ed26d899e5dcc3"],
18: ["cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\access_io.py","bfd80d4318b20d7963af8cea7f77dbc6747eccb0b92d6c28d9acaef7a9039ecb"],
19: ["cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\preconditions.py","f16d687fd0378a01af7ecd1a05c3771ae61d24a577c00804f694209c058f0d60"],
22: ["cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\f3_inputs.py","8a0ba0883c1305e366ebd538aad13d4f4ad2d00f4c50c0ef9e27ce6958d60064"],
5: ["cl958_reviewer_tools_v6\\r3\\gate_all.py","9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6"],
20: ["cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\packing_gate.py","9119af799c85100e1df7f6c95dbbefdf98fdfa5f6047986f6a6c51cceda10b45"],
21: ["cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\order_gate.py","1af2c709543e5be5ecece7b2150b4760c333a2f9ef3eee6ab8f5937a6dad21ed"],
31: ["cl1332_mtr_nuplan_118\\exec\\PAGE_MTR_NUPLAN08_PRODUCTION_INPUTS_20261225.md","32cc40eafc56e1730499f85e952154b02aed57f2464b72d15c81a9530b8bd5e4"],
67: ["cl829_mtr_formal_training_entry\\exec\\mtr_scoring_20261212\\bundle_s06_r2\\candidate_01\\wfledger\\history.py","14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f"],
68: ["cl829_mtr_formal_training_entry\\exec\\mtr_scoring_20261212\\bundle_s06_r2\\candidate_01\\wfledger\\ledger.py","feea10688b83e40c69594fbe72fe0cd0e971ec6a7f9b7fbd365be47f0a265567"],
69: ["cl829_mtr_formal_training_entry\\exec\\mtr_scoring_20261212\\bundle_s06_r2\\candidate_01\\wfledger\\storage.py","3cc9ddaa5fa62276485ecfc46a34a9a0ccd09a6d286f7eeaa362cfa7a91e2c65"],
70: ["cl829_mtr_formal_training_entry\\exec\\mtr_scoring_20261212\\bundle_s06_r2\\candidate_01\\cl807_forward.py","2bcc7ed73f4bfa4d6159f85c401b1c73db6e2b42607bf84df89f4ede2ca51d5d"],
75: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\joint_n\\joint08.py","030925d0c152af0228f4033eac71678ee9f096ad08694cb7bdd315aad9705850"],
81: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\joint_n\\C125_ADMIN.json","48dd8312b5c5d094d338300d82ff929837bdcec9ab76f02251a359aa31ce03e3"],
82: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\joint_n\\C125_REQUEST.tsv","af75433331e1251a8f77e8514b913a3193a958e23f922c4afae88b90b841e7ba"],
107: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\ready_n\\HANDOFF_READY_08.md","6c6649692f5ec5f573de232d1b836cdf259bd8236e5409cbc8ba40eb77fec91e"],
127: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\build_d.py","d1a1948293eb23c8e9ddbb2bc707bc8f5c6fd7f17dc4e35100d7e304ec34ea37"],
}
requested={"13":124,"27":4,"1800":3,"4038":111,"5520":6,"5525":15,"5800":112,"6148":109,"6149":110,"6255":144,"6256":145,"6257":148,"6258":149,"6272":8,"6273":132,"6274":133,"6275":134,"6276":135,"6277":137,"6278":139,"6279":150,"6288":151,"6289":152,"6290":17,"6291":18,"6292":19,"6293":22}

def eq(k,a,b):
    print(k,'observed=',a,'expected=',b,flush=True)
    if a!=b:raise SystemExit(1)
def verified(p,h):
    eq(p.name+' file',p.is_file(),True)
    data=p.read_bytes()
    eq(p.name,sha256(data).hexdigest(),h)
    return data
def read(i):
    p,h=pins[i]
    return verified(root/p,h)
def receipt(data,h):
    l=data.decode('utf-8-sig').splitlines()
    eq('last',l[-1],'RESULT: PASS')
    eq('filled',[s for s in l if s.startswith('draft sha256 after fill:')],['draft sha256 after fill: '+h])
def intake():
    for n,k in ((146,147),(109,110),(144,145),(148,149)):
        receipt(read(k),pins[n][1])
        read(n)
    doc=read(146).decode('utf-8-sig').splitlines()
    eq('claim count',len(requested),27)
    for c,i in requested.items():
        p,h=pins[i]
        eq('C'+c+' named source and version',('C'+c+' | sha | T5\\'+p+' | '+h) in doc,True)
        read(i)
    old=read(144).decode('utf-8-sig')
    for i in (5,20,21,31,67,68,69,70,75,81,82,107,127):
        p,h=pins[i]
        eq('previous C'+str(i)+' bound','T5\\'+p+' | '+h in old,True)
        read(i)
    seen=[]
    for row in read(4).decode('utf-8-sig').splitlines():
        name,h=row.split()
        if name in ('research-core','research-analysis'):
            seen.append(name)
            verified(Path.home()/'.codex'/'skills'/name/'SKILL.md',h)
    eq('07 skills',sorted(seen),['research-analysis','research-core'])
    print('29O INTAKE PASS')
def document(name,h):
    p=here/name
    ticket=here/('CLAIMS_'+p.stem+'.txt')
    read(5)
    eq('local document',p.parent==here and p.suffix=='.md',True)
    eq('new receipt',ticket.exists(),False)
    verified(p,h)
    r=subprocess.run([sys.executable,'-B',str(root/pins[5][0]),str(p),'--t5',str(root),'--expect-sha',h],cwd=root,env={**os.environ,'PYTHONIOENCODING':'utf-8'},stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
    sys.stdout.buffer.write(r.stdout)
    sys.stdout.flush()
    read(5)
    print('document',name,sha256(p.read_bytes()).hexdigest())
    if ticket.is_file(): print('receipt',ticket.name,sha256(ticket.read_bytes()).hexdigest())
    eq('v6 exit',r.returncode,0)
    receipt(ticket.read_bytes(),sha256(p.read_bytes()).hexdigest())
if __name__=='__main__':
    verified(Path(__file__),sys.argv[1])
    try:
        if len(sys.argv)==2:intake()
        else:document(*sys.argv[2:])
    finally:verified(Path(__file__),sys.argv[1])
