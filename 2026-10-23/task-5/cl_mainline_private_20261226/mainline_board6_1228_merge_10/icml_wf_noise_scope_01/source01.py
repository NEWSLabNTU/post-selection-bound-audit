import hashlib,re,sys
from pathlib import Path
def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def test(x,actual,expected):
    print(x, 'observed',actual,'expected',expected)
    if actual!=expected: raise SystemExit(1)
def pair(doc,expect=None,rec=None,pin=None):
    f=Path(doc)
    r=Path(rec) if rec else f.with_name('CLAIMS_'+f.stem+'.txt')
    test(str(r)+' exists',r.is_file(),True)
    if pin: test('receipt',sha(r),pin)
    lines=r.read_text('utf-8-sig').strip().splitlines()
    test('receipt last line',lines[-1],'RESULT: PASS')
    h=next(l.split(': ')[-1] for l in lines if l.startswith('draft sha256 after fill:'))
    if expect: test('pinned receipt binding',h,expect)
    test(str(f),sha(f),h)
a={"1":["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_W05_TWO_BATCHES_28I.md","ed98a2c4af4376426f2a418e1a47847a93f1f01056f7bcf20b4967100a08b84f"],"2":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_W05_TWO_BATCHES_28I.txt","dd2c8bcad154d7cd0a1efe2678e11d7632c57304332984a4866b34f469edad57"],"3":["cl_mainline_coord_resume_20261226\\takeover\\records\\owner_28i_q1.txt","dc724b5cae83fce47fc3eee772f50357611356d2236a6c74429e284a7fd6f1b1"],"10":["cl1304_keyan10_execution\\wayformer\\SIGN_WF_TRAIN_CL1304_r2.md","10d8ffe1548f24f7c3cbe124261565ce49fab0a919edf5bffcf1bb33f152fc32"],"11":["cl436_womd_reader_implementation\\k31_cl1027\\wf\\WF.md","76fc5a15cc131aabf8af7e2005a42cfc53fe1e6507d31132955cbb2d32bd3988"],"12":["cl992_wayformer_womd_training_package\\WAYFORMER_WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md","205bfbf986db38dfd77ea5f9fbe9acb9466c451878379b4732dd44af9ca3b53a"],"15":["cl992_wayformer_womd_training_package\\s3_exec\\p6_p7_cl1020\\code\\p7g\\noise_wf.py","65b7112a6727a4b94e31713c45d11fe128e5d452547c161c1b808fff046b1b01"],"16":["cl992_wayformer_womd_training_package\\s3_exec\\p6_p7_cl1020\\code\\p7g\\cl807_wayformer_noise_production\\code\\cl807_forward.py","2bcc7ed73f4bfa4d6159f85c401b1c73db6e2b42607bf84df89f4ede2ca51d5d"],"17":["cl992_wayformer_womd_training_package\\s3_exec\\p6_p7_cl1020\\code\\p7g\\cl286_noise_controls_execution\\stageB\\code\\cl286_forward.py","713616707dde5e0e2eef5073ec3d16e1deda4e59b8fa0a1491fbc8d9934737d2"],"18":["cl992_wayformer_womd_training_package\\s3_exec\\p6_p7_cl1020\\code\\p7g\\cl807_wayformer_noise_production\\code\\cl807_frozen.py","8c117da7112aa53bcbf3a0bd423e0b6940f74932e6b4d70f0a6a90d5ac5d27ca"],"22":["cl1328_wf_origin\\aux_28i\\consume28i.py","7f794ab5ccfbacbb79ca403f575b9524d3c91be4a1658856c7c66f40676cd9e2"],"23":["cl428_womd_addendum04_freeze\\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md","73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff"],"24":["cl443_wayformer_plan_v0_3\\out\\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md","4852c32d18662afedad2ed239222c8554d4812848608aef69893b6063cfdde1e"],"26":["cl1018_womd_noise_after_main_reads\\RULING_RECORD_CL1018_WOMD_NOISE_AFTER_MAIN_READS.md","5da7beced1f9c43808e8b982b4ca251201b19d7e27b9bf279eb1c54b5d792ab4"],"27":["cl275_noise_controls_v0_2\\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md","b3245ac116aa577e84d02ea3be3a739bf2fee94089d1276a76eea047086c5d79"],"28":["cl337_noise_addendum03\\NOISE_CONTROLS_REGISTRATION_ADDENDUM_03_FROZEN.md","ab5ca9e5a1917af4def28056465e020866c9784658fcf6014676bb39e9b9a504"]}
pair(*a["1"],*a["2"])
for i,v in list(a.items())[2:]:test("C"+i+" "+v[0],sha(v[0]),v[1])
