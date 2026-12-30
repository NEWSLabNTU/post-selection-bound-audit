"""28K intake. Explicit ordinary documents and code only."""
from pathlib import Path
from hashlib import sha256
paths=[
 [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_TO_EXECUTION_28K.md",
  "68965e22036ef95dd59f14bcb2d71d5ada4c5a29821b99f2dde7792032fee433"
 ],
 [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_TO_EXECUTION_28K.txt",
  "ea3f11576b1ba08cc3ba825a4c79c79fdac76dad94534a85896c306bcd11f446"
 ],
 [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/aux_dt_28j/HANDOFF_DENSE_28J.md",
  "4db004e501a9a97c92c07a9cfda21bdd2cc35972f47d12ae4d1c6561c03df050"
 ],
 [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/aux_dt_28j/CLAIMS_HANDOFF_DENSE_28J.txt",
  "931d65afbc531de2152c2abd4218c3a016d0de390355a68472401bb7ecad3ab0"
 ],
 [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/post_checkpoint_executor/REVIEW_WOMD_AB_R5.md",
  "a8c80c6c2d72dae98a9bf2f739890415f07b7c596ac6cf11d314a68e997a90a6"
 ],
 [
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ],
 [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_and_status_28k.json",
  "4a60ed2d7126775e83420448d1a28c6724e91efaf28a9a8d71249b4bec025adb"
 ],
 [
  "cl_mainline_coord_resume_20261226/takeover/RECEIPT_AUX_28J_r2.md",
  "e0bf5f2cc9448abc815b43bbbd6908a2450eb80322cc575249271a4aa9bb5d5b"
 ],
 [
  "cl_mainline_coord_resume_20261226/takeover/records/source_links_28j.json",
  "914ec328aa5debc96996385b3ca4150f373b28901a6f9dce2e5e1cc9fe277aa5"
 ],
 [
  "cl_mainline_coord_resume_20261226/takeover/AUX_40_DEPENDENCIES_28J.html",
  "c02916c706c00a23e9dd28b5635707d21a194f2295e681cd0191215f894ada4c"
 ],
 [
  "cl1187_dispatch_118_schedule_densetnt_first_then_ndpnet/DISPATCH_CL1187_118_SCHEDULE_DENSETNT_THEN_NDPNET.md",
  "fa4418c23fe80ddf2b3f06d17a79e57df4eb5af71de76f64faad28247d30067c"
 ],
 [
  "cl1192_ruling_dense118_entry_r7_storage_and_ctrain_accept/RULING_CL1192_DENSE118_ENTRY_R7_STORAGE_CTRAIN.md",
  "02c88273777d667d4428165765f54a78ec352f51b6566e971a4f5f1f922b936c"
 ],
 [
  "cl1193_approval_118_dense_zero_n2_by_sha/APPROVAL_CL1193_118_DENSE_ZERO_N2_BY_SHA.md",
  "a977af5aeef7e9e3aac47e79f145178ed27b6c03ccebfe59234750d131ecfcac"
 ],
 [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1187_landed_f4/code/n0_ledger_r7.py",
  "d5cd644b1dd6e7991a25e1657ef054cb2ca824350f4c516637a905c665335420"
 ],
 [
  "cl436_womd_reader_implementation/code/womdr/scoring.py",
  "f2a090627eb0523e7c958462d00aade395a15e9a5896412285ceb3ef355d02ad"
 ],
 [
  "cl436_womd_reader_implementation/code/womdr/joint_main.py",
  "fabbd9d118fdcd67a9feb36b99cb6c1f2ac07ea17aff1b40806bac27f9277448"
 ],
 [
  "cl1017_ndp08_243_and_118_reuse/USER_INSTRUCTION_20261211_1855_NOISE_SCOPE.md",
  "54c6c1a098124fe9b62abf09412ee5e88bfe2172ab2455d455d22fc09c453a47"
 ],
 [
  "cl1017_ndp08_243_and_118_reuse/USER_INSTRUCTION_20261211_1927_NOISE_PRIORITY.md",
  "3c191ecec23015117863cb4b0025518af932492e164668ba0cad8f3aaee7e000"
 ],
 [
  "cl1030_owner_words_20261212_evening/USER_INSTRUCTION_20261212_1944_CURVES_SEPARATE_READ.md",
  "a908932965375515c3c0b14fd9f2b304cfb3b59a650b4682b5c33ecb6f8e7f68"
 ],
 [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_dense/join30/tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/common.py",
  "01b2b80b24dc0d1bfb981467c123847af9479d42db87cd63c4cc9db2284fb4f4"
 ],
 [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_dense/join30/tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/draws.py",
  "edc4aee1d9daab37eff39e51bbb8edecc86116e95ad5dfdb9976284e34c1ee90"
 ],
 [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_dense/join30/tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/step1a.py",
  "16278df3888569c1b601054f9ed806ef62f595ae1d44acc43e605811fb7e3244"
 ],
 [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/post_checkpoint_executor/DISPATCH_WOMD_NATIVE_INPUTS_AND_SHARED_ACTIONS_r2.md",
  "883e0fd2bc42f69150699f81d73669cdca3c9c997b7f0c7277219515e2c71080"
 ],
 [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/DISPATCH_133_NATIVE_INPUT_AND_INFERENCE_ENTRY_PREP.md",
  "b2ecc9026801fa31dab6b26f683447b47085ad769303094a3e8e0579054d2423"
 ],
 [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/aux_28i/HANDOFF_DENSE_28I_r2.md",
  "b7da1bf97d3674cebbf0d378a7dcae69f8ceb15a46dd206b9b633c5633934738"
 ],
 [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/contract_r3_frozen/WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md",
  "e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd"
 ],
 [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/contract_r3_frozen/R1_READER_SPEC_R3_FROZEN.md",
  "90ad43223f3cf6929a3a87b98578a967018438bb89a9c2fcecddb95f0001b166"
 ],
 [
  "cl436_womd_reader_implementation/code/womdr/step1a.py",
  "16278df3888569c1b601054f9ed806ef62f595ae1d44acc43e605811fb7e3244"
 ],
 [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/aux_28i/spend_i.py",
  "a36d531ef16a46d79b6456e82a1329dc57b6511cf95de1f37cef5f9714cf77cf"
 ],
 [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/aux_28i/peer_i.py",
  "b83583fb3c1f9af3b4dc741d39ee7b7ffddc5ff2d8cd33035c77d019fb598497"
 ],
 [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/aux_W10_28h/route10.py",
  "c5eebc09487dbfbea37bb8473b4559d1043c8d4d67edea7f0c4e43985bafe5f9"
 ],
 [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/aux_ad2_pc28/ad2_join.py",
  "739ae52ed738d84f5a3231ec5b1ee8feac35796f721293b6f3c3a1b1af0b464a"
 ],
 [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/aux_w10_index28/index10.py",
  "242f0ecd16412a5dd5e3ae18aba413283dbb495d6913cb93b6f610b6ba4432a6"
 ],
 [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/aux_w09_origin28/W09_W12_HANDOFF_28C_r3.md",
  "aa3d37ff3ceec5c1c82b0d05024c4d5495d91100c2073fef1a048622c53a81ca"
 ],
 [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/dense_subset118/DELIVERY_CL1187_118_SUBSET_01M_PACKAGE_20261214.md",
  "b068101fb9b25af34020bcb9464725c229385176877a830a2be02fc6eb892d6b"
 ],
 [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/dense_subset118/code/subset_job.sh",
  "73736ba86c7a82c43581a0dbf1995add45b0ee1b88161884cfcc0a5ba2443c9a"
 ],
 [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/dense_subset118/code/check_pos.py",
  "246af0f71430aacc5ad474225d46d7a21c40ca088694fd439d0e7c6ecf8a02d8"
 ],
 [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/dense_subset118/code/run_shard.py",
  "5ab2cd5f58ed830db9f5dbf0e48db828e7a55f491ba062bb77e2af544d36e37e"
 ],
 [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1315_dense/STATUS_CL1315_DENSE.md",
  "9faec031098d61aa7a16386d3c9d936d4b53b5bcb10dbbfc04f11489e9d339f5"
 ],
 [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_dense/join30/tree/bridge/reader.py",
  "8f2c53e73df5139130c93025d1262664d3deb7ce97e4af0fe7d2b322f74a08c8"
 ],
 [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_dense/join30/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main/main_candidate_CL1318.py",
  "76f42e625658c69535c9ed8fdc28584e843221fd9e3da1945c3e0dffd8e36968"
 ],
 [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_dense/join30/tree/cl436_womd_reader_implementation/k31_cl1027/cl1084_g/candidate/ledger.py",
  "5c902d953522e011a8abc7fc709ad70ee99e5627b207e99a5cd9a58bda0504e4"
 ],
 [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_dense/join30/tree/cl436_womd_reader_implementation/k31_cl1027/cl1114_h/projection/projected.py",
  "5fb6d2b0e44c24f52a04f8379b9ab6295a93704f58df239fdfcebc418a28c3e1"
 ],
 [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_dense/join30/tree/cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/wrappers.py",
  "04d531e3a355d53c6ecfadad2eb30b43ee927c420c34db949b7f5cfcc15b1783"
 ],
 [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/aux_dt_28j/shared_j.py",
  "81c8150c3e85995b9471211db2c39877a520c8821882825bc4eb98fe540c85bb"
 ],
 [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/aux_dt_28j/w13_j.py",
  "5fadf7a0cbde14efc968e4af2072e170bdbb2b5f9976413c13fac86fbe71157a"
 ],
 [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/aux_dt_28j/w11_j.py",
  "32324de7464770f506fc11a859f29dd5f6588cb66b067efb368338677193955a"
 ],
 [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/aux_dt_28j/ports_j.py",
  "c84dd3448341aff8e2e82c0e038fe0b6b9ae3ef6ab6d7d41147b08913929120f"
 ]
]
def check(k,v,w):
    print(k, 'observed='+str(v), 'expected='+str(w),flush=True)
    if v!=w:
        raise ValueError(k)
def main():
    src={}
    for i in (2,1,4,3,*range(5,len(paths)+1)):
        n,h=paths[i-1]
        b=Path(n).read_bytes()
        check('C%02d'%i,sha256(b).hexdigest(),h)
        src[i]=b.decode('utf-8-sig').splitlines()
        if i in (2,4):
            check('after',src[i][1],'draft sha256 after fill: '+paths[i-2][1])
            check('gate',src[i][-1],'RESULT: PASS')
    for key in ('research-core','research-analysis'):
        code=Path('C:/Users/12254/.codex/skills')/key/'SKILL.md'
        check(key,sha256(code.read_bytes()).hexdigest(),dict(r.split() for r in src[6] if r.strip())[key])
    check('owner','01a2bd39-4dcf-72e0-8644-7e1f2dcd3d0c' in src[8][4],True)
    # New statements only. No inference of spending from program contents.
    for c,line,phrase in [
        (1,13,'W11、W13'),(12,6,'科研（8）'),(12,7,'准备（2）'),
        (12,15,'按摘要批准'),(12,27,'不排'),(12,40,'等排到时再补'),
        (12,66,'负责人定了基准'),(13,34,'曲线那几档以后补时也算'),
        (14,7,'准备（2）'),(14,15,'arm118_n2zero_01.sh'),(14,29,'候选件'),
        (18,3,'三条大幅度曲线'),(19,5,'不代表三条大幅度曲线不做了'),
        (20,5,'同意曲线另读一次真值'),(24,16,'before cutting at K=31'),
        (24,18,'raw0–20 history/validity'),(24,20,'Retain the windows without replacements'),
        (5,10,'raw20 anchor, ordered baseline and outside slice'),(5,11,'outside the baseline'),
        (25,12,'Reuse r5'),(25,45,paths[4][1]),(10,13,'锚速历史'),
        (9,20,'不开保护件'),(15,134,'N1:{o}:{q}'),(15,137,'N1b:{q}'),
        (15,432,'excluded_actions'),(43,35,'scenario_id'),(44,34,'wr.K = WIDTH'),
        (17,261,"mode='n2'"),(17,269,"rows=r['rows'], ledger=pl"),(17,276,'step1a(final'),
        (16,76,'draw_row_ades'),(16,88,'window_id'),(23,151,'compare_prefix')]:
        check('C%d.%d %s'%(c,line,phrase if line!=45 else 'r5'),phrase in src[c][line-1],True)
    print('28K PC ordinary inputs closed',len(paths))
if __name__=='__main__':
    main()
