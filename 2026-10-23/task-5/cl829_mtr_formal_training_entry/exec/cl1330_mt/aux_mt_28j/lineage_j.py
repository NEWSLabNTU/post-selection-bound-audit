"""Approved ordinary sources only. Extract the 28J links without reading cited objects."""
from intake_j import checked,eq,receipt,bound,here,t5
from pathlib import Path
import re, sys
files={
1: ["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_PARALLEL_28J.md","50e2011539102ad3d02f1ae22912b78db26aff5102c9eaee505d04de375160b8"],
2: ["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_PARALLEL_28J.txt","e697e81efcf715ab1a7f1d2e26cc32142fbba352ae413940c068ae0fe7ba2408"],
3: ["cl_mainline_operations_20261222\\REVIEW_RELEASE_07.tsv","36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"],
4: ["cl635_skills_release_active\\DISPATCH_CHECK_DISCIPLINE_v4.md","32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"],
5: ["cl_mainline_coord_resume_20261226\\takeover\\records\\owner_and_pre_28j.json","6a0e140cceaac5d996d55ee28caf4f15974a59d6413a4e79fef7cea313f083e7"],
6: ["cl_mainline_coord_resume_20261226\\takeover\\RECEIPT_AUX_28I.md","b196adf8f934f7ed1f4fd98c8c6984d11e9de96dbc8f3ea6ec2e9444004796ed"],
7: ["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RECEIPT_AUX_28I.txt","dade7b868d2a20020048a587162d9272b47f9b9a7b71fc7c653cc879a86ee30c"],
8: ["cl_mainline_coord_resume_20261226\\takeover\\FOUR_DECISIONS_28I_r3.md","6a09a4ffc3f0ab538f15eee76a248e2fd56d1e0f1ea447ad52e64c9e50532d77"],
9: ["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_FOUR_DECISIONS_28I_r3.txt","7524e1956693caf4ceefa3883a1ca668df2696e8520a11dbec24171dd44f9fb6"],
10: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i_recheck\\HANDOFF_MTR_A17_A18_28I_R2.md","946045f829f49837d0f47d577c3f5bf8e6e8fae09a57616c5f66bc61dcb039b0"],
11: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i_recheck\\CLAIMS_HANDOFF_MTR_A17_A18_28I_R2.txt","4f35611d9665f9212b237e2aaa5b967c1eae15e1412bd6bd8a3ac1374e6d7652"],
12: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i\\STOP_MTR_WOMD_28I.md","65a90225c9ed6e439d396886b0ebdf27ea3e1a484a240c14f17419124df557d0"],
13: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i\\CLAIMS_STOP_MTR_WOMD_28I.txt","795bbec29118e85a2fee845d7557a6082eb828b87358a79dd6ad8685f11da3f7"],
15: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_mt_28j\\intake_j.py","2d192b68ab37e231638a0a2ae24cf326d8ff8575282b6cf8bdd47b54a3f7f4d7"],
16: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_remaining_pc_1228\\HANDOFF_REMAINING_28.md","d37643b6cc2ae7125403743e227eafc393cc2e21a77853dbf5eae8e189a8fa8e"],
17: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_remaining_pc_1228\\CLAIMS_HANDOFF_REMAINING_28.txt","3c347fb904cd0222fcd0a8df233f07f757a7854f214724035686ddcb2c037e65"],
23: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_front_continue_pc_1228\\ROOT_VERSION_HANDOFF_28.md","264f021164b08259ae0e468b570f5d454122164f715cb3c43b432dffc119fda3"],
24: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_front_continue_pc_1228\\CLAIMS_ROOT_VERSION_HANDOFF_28.txt","a68e60a9e4853481e2c3aceda53af54f65a64f49e2c8fcf68d7d4450ca685f35"],
27: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\visit_tail.py","129e5e0926837f970860fca8bfba20cdfdffc89327d7cc47f7e86ea802ec1005"],
29: ["cl_mainline_coord_resume_20261226\\takeover\\RECEIVED_MTR_SCG_12749_20261227.md","63005c08ea731c19e284e5b3704668ef6d976a29ec78dc33d38baa91011591e0"],
30: ["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RECEIVED_MTR_SCG_12749_20261227.txt","dbf8844b74d58ecd67f0886c70f2590825b9c0c2f6473327a7125c28183c305c"],
31: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_28d\\HANDOFF_MTR_WOMD_A04_28D.md","de771827df93a931aa488b3df32207243ab3fb3077e65d0643cec0eb402221d9"],
32: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_28d\\CLAIMS_HANDOFF_MTR_WOMD_A04_28D.txt","142a84441f1671f3556959eea8dc42d8f690ad798b1f5e63c283d88ccf6c0c3e"],
34: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_remaining_pc_1228\\peer28.py","64a23dca0689fd55fc846e026f7b925a698304ed2e13acfaec9cfc1337cc768d"],
35: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\ledger41.py","94bdfa52393123cb3730429c1db79975fe2de49d24c7aecf758e79dd6db6eb24"],
36: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\fit29\\native.py","93b5c2ddd35b2d363dbcea62394cd9aab2981a39097c37e96641926164ef250d"],
37: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\response_table\\read_mtr.py","4ceffb614b5dcb674d94b16dd12aee0e33c52c633a09709151e12380690af7a1"],
41: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_remaining_pc_1228\\reduce_remaining28.py","c7b5cc5f4b7a903a50a5fe1253dfb35de147ffa85f0494c533e436b0166c06f5"],
42: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\postjoint_pc_1227\\post27.py","527b28de253313a97affcde67e4e8575cd7d6acb9db1a188dca83164409b27af"],
43: ["cl1329_keyan11\\b2_1226\\pc_fallback_folds_1226\\fallback.py","409c80c2bed8eb4f3b515158e57a6a420f689c0f1e2babeda045c7b583dbc046"],
45: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_28i\\paired_i.py","573e4591ced867284b1486d092a7858f6310aa55bc5e148de96e20ecefd40ad4"],
46: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_pre06\\DELIVERY_PRE06_RUN_MTR_WOMD_20261226_r2.md","104ce8a1026d4b2e2bc6ec219f1861d5a8e27580c5439252fb3abc21793e53ec"],
53: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\visit_receive_resume.py","3d0375d74e6c451de324db356d690167eb4dd1ec103d38b3f05c625df26fcff5"],
54: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\HANDOFF_241_RESUME_12749.md","88a6cb531c56c6ece325f79f8dacb21434d2da6a24777ae7a555a6447de7370d"],
57: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\prelabel41.py","b1aab53ca9d5c12e1512463212bf65e781c3bc1149f0281795a6ae643ef8f096"],
58: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\release41.py","a96a48572ff818ffbcdb1c61b65ebc0faa6ba147412514777fa5982dd9a09787"],
59: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\parent41.py","95356fcb8fbe3397730eed710829b9d09b74dc39af7e775e68992b959274ccc1"],
60: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_28h\\DELIVERY_MTR_WOMD_28H.md","debcfc3341bab79e99ec08cd47b7ba707f3366bf44f931ca4e5826b111966e11"],
62: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\aux_pc28\\records\\am_premises28.tsv","373107527a3347001aff7d9492ceb3d350abd5b077d9d4152ea5ff2de66fedc0"],
65: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_28h\\a03_sources_28h.tsv","38a99b13cb321ce0f512b129da59e695dd7f6bc28a82f60609cf8b86999db503"],
66: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\response_table\\test_read_mtr.py","fe98dcad596de41805d730f6516aab1d16884fb76a65e781638bdf2051c0aa42"],
67: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_pre06\\rehearsal\\issue41.py","3ab8e081dde0f74f2c1db46a75f76fc68eb66fe09cb55601ad8c51d87f81385a"],
68: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\check_records42.py","8b59a38789fa07f65532e91c7a537ff68cd2463c8a0db3090fa8927ddcdbd510"],
69: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\downstream.py","a169a705b0640b3ceb74bf2ced0113b58fccdfcbe0630da9db16ec736747deca"],
70: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_pre06\\rehearsal\\read54.py","7873a386b7cf5e2f8fcbcf59def1269f39c9053c9b6e86154a919dc461c800fb"],
71: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_pre06\\rehearsal\\pre06_54.py","e6192f7d36ee5cea1c0d4cd8ade9304f5025a35f29f1ab103247a6cfffe5a363"],
74: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_pre06\\site241\\b02_45301.part","ddcc89d593fa273bda4cb85d6976b43015811bc665787b7a21d490ba0bba2743"],
75: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_pre06\\site241\\b02_45302.part","c5cd2d81ca3035e4027aa5981bf3dcedc9f1e5924d05d3735764fe8d4c679d26"],
76: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_pre06\\site241\\b02_9602.part","07e149c5c1709713fae71cd8b2558c7e798b22e2a79497d1f3c9640353b4e547"],
77: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_28h\\CLAIMS_DELIVERY_MTR_WOMD_28H.txt","5486f1cdb0142a348704d988bb573ab53811dddbd6321faf0d8a67d48ea92ac8"],
78: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_28h\\mtr_projection_h.py","8d1113f0663d6bc5777d701fcc2b4ec96155c4742012dfbfc77f26204f5417b8"],
}
# Line locators from the desk read. Neither follow references nor inspect log folders.
evidence={
    37:[2,40,41,46,47,48],66:[1,20,24,29,30,33,34],
    35:[189,194,195,203,206,230,232,233,245,252,258,273],
    57:[84,116,119,120],59:[113,114,119],78:[33,36,47,65,67,70,71,185],
    69:[27,28,33,34,41,65,66,67,72],36:[36,37],
    68:[184,186,196,466,468,471,483,484,516],
    27:[12,14,19,20,21,42,103],53:[95,97,115,167],
    71:[75,76,77,84,102,104,105,110,116],67:[51,60,64,81],
    70:[62,64,65,73,74,75,78],58:[307,314],
    41:[41,45,55,57,58,65,70,72],34:[21,31,32]
}
def main():
    checked(Path(__file__),sys.argv[1])
    docs={k:checked(t5/rel,pin) for k,(rel,pin) in files.items()}
    for k in (1,6,8,10,12,16,23,29,31):
        receipt(docs[k+1],files[k][1])
    receipt(docs[77],files[60][1])
    txt={i:b.decode('utf-8-sig').splitlines() for i,b in docs.items()}
    for i,j in [(1,10),(1,12),(1,8),(12,16),(12,23),(12,27),(12,29),
                (12,31),(12,34),(12,35),(12,36),(12,37),(12,41),(12,42),
                (12,43),(10,45),(16,46),(29,53),(29,54),(54,53),
                (31,57),(31,58),(31,59),(31,69),(60,62),(60,65),(60,78),
                (23,67),(23,70),(23,71),(23,74),(23,75),(23,76)]:
        path,h=files[j]
        needle='| sha | T5\\'+path+' | '+h
        eq('edge %d -> %d'%(i,j),any(needle in x for x in txt[i]),True)
    for i,j,loc in ((62,66,10),(46,68,200)):
        eq('ordinary locator %d:%d -> %d'%(i,loc,j),files[j][0] in txt[i][loc-1].replace('/','\\'),True)
    for i,locs in evidence.items():
        for n in locs:
            print('source',i,n,txt[i][n-1].strip())
    # Deliberately exclude everything following the design token, including numbers/results.
    # Four quoted command labels of the ordinary local handover, not any linked file.
    labels=[]
    for n in (165,166,181,192):
        word=txt[46][n-1].split('contains "',1)[1].split()[0]
        design,arm=word.rsplit(',',1)
        labels.append((design,arm))
    eq('published command labels only', [arm for d,arm in labels], ['A','B','none','AB'])
    eq('published design fields',[len(d.split(',')) for d,arm in labels],[5]*4)
    for k in (74,75,76):
        label=re.search(r"'(before06,across,[^']+)'",txt[k][25]).group(1)
        eq('launcher %d label syntax'%k,len(label.split(',')),5)
        # Inventory only: no required winner; no issuance, deployment or receipt inference.
        print('DESIGN-CROSSWALK',files[k][0].split('\\')[-1],
              'observed=',[arm for d,arm in labels if d==label],
              'expected=inventory_only; verbatim shared five-field prefix; no issued version assumed')
    eq('role template pin across sender/reader',txt[71][31],txt[70][28])
    print('C46:185 pid label only, expected=process marker, observed=', 'run.sh pid' in txt[46][184])
    checked(Path(__file__),sys.argv[1])
    print('LINEAGE END')
if __name__=='__main__':
    main()
