"""Last administrative links and coverage from the stored checks, no imports of producers."""
from intake_j import checked,eq,receipt,t5
from pathlib import Path
import sys, re
files={
12: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i\\STOP_MTR_WOMD_28I.md","65a90225c9ed6e439d396886b0ebdf27ea3e1a484a240c14f17419124df557d0"],
23: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_front_continue_pc_1228\\ROOT_VERSION_HANDOFF_28.md","264f021164b08259ae0e468b570f5d454122164f715cb3c43b432dffc119fda3"],
27: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\visit_tail.py","129e5e0926837f970860fca8bfba20cdfdffc89327d7cc47f7e86ea802ec1005"],
29: ["cl_mainline_coord_resume_20261226\\takeover\\RECEIVED_MTR_SCG_12749_20261227.md","63005c08ea731c19e284e5b3704668ef6d976a29ec78dc33d38baa91011591e0"],
46: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_pre06\\DELIVERY_PRE06_RUN_MTR_WOMD_20261226_r2.md","104ce8a1026d4b2e2bc6ec219f1861d5a8e27580c5439252fb3abc21793e53ec"],
47: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_pre06\\site241\\pack53.py","0ffbe71b65f124890383cede5f5caa966b8160d7b3050f5bfb8adc29721ff92a"],
53: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\visit_receive_resume.py","3d0375d74e6c451de324db356d690167eb4dd1ec103d38b3f05c625df26fcff5"],
54: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\HANDOFF_241_RESUME_12749.md","88a6cb531c56c6ece325f79f8dacb21434d2da6a24777ae7a555a6447de7370d"],
55: ["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_MTR_SCG_RESUME_ONCE_20261227.md","8a4594044deeb126e3df9505ced228d2c5c4fcde8966107406edeb8a1a9c29de"],
68: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\check_records42.py","8b59a38789fa07f65532e91c7a537ff68cd2463c8a0db3090fa8927ddcdbd510"],
69: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\downstream.py","a169a705b0640b3ceb74bf2ced0113b58fccdfcbe0630da9db16ec736747deca"],
70: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_pre06\\rehearsal\\read54.py","7873a386b7cf5e2f8fcbcf59def1269f39c9053c9b6e86154a919dc461c800fb"],
71: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_pre06\\rehearsal\\pre06_54.py","e6192f7d36ee5cea1c0d4cd8ade9304f5025a35f29f1ab103247a6cfffe5a363"],
74: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_pre06\\site241\\b02_45301.part","ddcc89d593fa273bda4cb85d6976b43015811bc665787b7a21d490ba0bba2743"],
79: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_mt_28j\\lineage_j.py","d114b6f315cb38115bc4a24da1c0650edea4aef439a5a0a4a486347358815b59"],
81: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_mt_28j\\records\\intake_j.txt","b396167a316f9346ea168fbb6adb998c6652cee0eb3942bfb6cf836fb61fa922"],
83: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_mt_28j\\records\\lineage_j.txt","0ca9a24f361494a6b5dc7d44106a6b79da113c4197427a14dbb8e0a8a314b67e"],
84: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_mt_28j\\check_a18_j.py","b4a9dcf289ef8bd2ca42da965e2bf739b0dcfd4ba2229f4acbc385fb61328651"],
85: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_mt_28j\\PLAN_A18_J.md","669f8b68dc531fb94c3d0cc9bf0480b283a37b9fcedc8ccc849119b8e5db3b7c"],
86: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_mt_28j\\CLAIMS_PLAN_A18_J.txt","1e722575306af12227d05a1712905035a344faf57eb381d9b229f940d8f41f2d"],
87: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i\\records\\rows_i.txt","c1e78ceee1a9b84ec4c6d008aa1ac755938e238b6a280e6fc7f2d255e5ed742e"],
88: ["cl_mainline_coord_resume_20261226\\takeover\\AUX_REGISTER_20261228_r3.md","7eda3b6e6b11f958e31435579448e8510af800a70184c4e298ccc2a99d5c2001"],
89: ["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_MTR_SCG_RESUME_ONCE_20261227.txt","a210b251d03fbf196bf3c76e9b3c832af06188810b7c37806941a94ac0e9c0f7"],
90: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\CLAIMS_HANDOFF_241_RESUME_12749.txt","18854ba1af9afdd9d571563bc674eb5b57cfde50b858351c3a3219a2d45f3c75"],
91: ["cl_mainline_coord_resume_20261226\\takeover\\records\\aux_mt_28.json","82d3b341651bd99f79b2cf70427a7e7f050b2fb493aa9d1c87e589addaab3792"],
92: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_mt_28j\\records\\check_a18_j.txt","194c902c0f13178f4b33846eb2de07a0e7f0cf25557d4c917b80172fc1991d66"],
93: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_mt_28j\\records\\gate_plan_j.txt","4e4336f16dc8dd6b4a12235cc62ca608e370f128991b83ad3b0d1d23373e00cc"],
}
def text(b):
    return b.decode('utf-16' if b[:2] in (b'\xff\xfe',b'\xfe\xff') else 'utf-8-sig').splitlines()
def main():
    checked(Path(__file__),sys.argv[1])
    raw={i:checked(t5/x,h) for i,(x,h) in files.items()}
    for a,b in ((54,90),(55,89)):
        receipt(raw[b],files[a][1])
    lines={i:text(b) for i,b in raw.items()}
    for i,n,j,typ in ((55,194,27,'sha'),(55,232,53,'exec'),
                      (54,28,55,'sha'),(54,34,89,'sha'),(54,51,53,'sha'),
                      (29,34+1,27,'sha'),(29,50,53,'sha'),(29,68,55,'sha'),(29,69,89,'sha'),
                      (29,83,54,'sha'),(29,84,90,'sha'),(46,187,70,'sha'),(23,97,47,'sha'),
                      (12,99,87,'sha'),(88,215,91,'sha')):
        line=lines[i][n-1].replace('/','\\')
        eq('link %d:%d -> %d'%(i,n,j),line.split(' | ')[1:], [typ,'T5\\'+files[j][0],files[j][1]])
    # Compare only the three administrative bindings, never open the material they bind.
    for i,n,k in [(55,202,'exec'),(54,53,'sha'),(29,37,'sha')]:
        eq('same request binding %d:%d'%(i,n),
           lines[i][n-1].split(' | ')[1:],[k,'T5\\'+"cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\one_visit_resource.sh","55a4d1c34c56bcdb3e70519a799a953861976c09f926a6b5d98a1761abe3a24c"])
    for i,locs in ((47,[16,17,48]),(68,[42,43,44,45,46,47,48]),(69,[42,43,50,51,76,77]),
                   (70,[32,33,34,78,81,82,83,128,132]),(71,[117,118,119,120,121])):
        for n in locs: print('source',i,n,lines[i][n-1])
    # Record syntax, not a live-shell conclusion. No site-specific path or arguments printed.
    for n,token in ((17,'run.sh pid $$'),(20,'pre06_54.py make'),(21,'pre06_54.py go'),
                    (22,'wait'),(23,'read54.py'),(24,'echo finished > FINISHED')):
        eq('launcher token L%d'%n,token in lines[74][n-1],True)
    print('L23-24 explicit handling inventory observed=',
          re.findall(r'\bif\b|&&|\|\||\$\?|PIPESTATUS|pipefail|set -e', '\n'.join(lines[74][22:24])),
          'expected=inventory only; syntax, not site status')
    for i in (81,83,93,92):
        print('file',files[i][0].split('\\')[-1],'lines',len(lines[i]),
              'observed/expected positions',sum('observed=' in x and 'expected=' in x for x in lines[i]))
    for i,k in ((81,'IDENTITY PASS'),(83,'LINEAGE END'),(92,'A18 J END PASS')):
        eq('first saved output last '+str(i),lines[i][-1],k)
    for i,start in ((83,'DESIGN-CROSSWALK'),(92,'J1.'),(92,'J2.'),(92,'J3.'),(92,'single-field rejections')):
        print(i,start,[n for n,v in enumerate(lines[i],1) if v.startswith(start)])
    print('authority records already in 28I, requested positions only')
    for n in range(9,16):
        print('C87',n,lines[87][n-1].split(' ',1)[0])
    checked(Path(__file__),sys.argv[1])
    print('TRACE END')
if __name__=='__main__':
    main()
