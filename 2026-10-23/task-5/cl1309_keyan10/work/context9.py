import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'cl1308_keyan10/work'))
from context8 import *
R8=R; W8=W; R=Path(__file__).resolve().parents[1];W=R/'work'
ctx4.R=R
new('YA00',R/'OWNER_CL1309.txt')
batch('YA',1,R8,'SUMMARY_CL1308_r3.md CLAIMS_SUMMARY_CL1308_r3.txt INDEX_CL1308.tsv')
batch('YA',4,W,'msg_mt9.json msg_rv9.json msg_d9.json')

batch('YS',0,W,'obs118a.txt obs142a.txt check118a.sh check142a.sh site.py')
batch('YS',5,ssh/'9513_10.4.42.241','stdout.txt request.txt meta.json stderr.txt')
batch('YS',9,ssh/'9514_10.4.42.243','stdout.txt request.txt meta.json')

batch('YK',0,R/'k31','main_candidate_CL1309.py paper1309.py PAPER.diff DENSE_OPTION.diff DENSE_MERGED.sha256')
new('YK05',W/'k31build.py')
batch('YS',12,ssh/'9515_10.4.42.241','stdout.txt request.txt meta.json')
new('YL00',T/'cl820_labdrive_loader/GATE_CL820_LABDRIVE_LOADER.md')
new('YL01',T/'cl815_labdrive_speed/exec/DELIVERY_CL815_LABDRIVE_SPEED_20261201.md')

m9=m8.parent/'cl1309_mt_a01'
rv9=T/'cl1309_mt_independent_review'
batch('YV',0,rv9,'REVIEW_MT_CL1308.md CLAIMS_REVIEW_MT_CL1308.txt')
new('YV02',W/'rv9.txt')
batch('YM',0,m9,'ADMISSION.md CLAIMS_ADMISSION.txt RUNTIME.md CLAIMS_RUNTIME.txt runtime.sha256')
new('YK06',W/'paper_check.py')
new('YK07',R/'k31/ALGEBRA.txt')

batch("YK",8,R/"k31/r2","main_candidate_CL1309.py paper1309.py PAPER.diff DENSE_OPTION.diff DENSE_MERGED.sha256 ALGEBRA.txt")
new('YK14',W/'paper_r2.py')

d9=d8.parent/'cl1309_disk118'
batch('YD',0,d9,'RECEIPT_CL1309_118.md CLAIMS_RECEIPT_CL1309_118.txt EVIDENCE_CL1309_118.txt')
batch('YM',5,m9,'PACKAGE.tsv launch_cpu.py cpu_origin.py origin241.py calibration.py parent241.py history.py')
new('YV03',W/'msg_rv9b.json')

batch('YM',12,m9,'REVIEW_r2.md CLAIMS_REVIEW_r2.txt EXPECTED_SCOPE.json')

batch('YV',4,rv9,'REVIEW_MT_CL1308_CPU.md CLAIMS_REVIEW_MT_CL1308_CPU.txt')
new('YM15',W/'mt_scope.py')
new('YM16',W/'mt9.txt')

new("YV06",rv9/"CLAIMS_REVIEW_MT_CL1308_CPU_2.txt")
new("YM17",W/'msg_mt9b.json')
new("YM18",R7/'mtr/ROOTS.tsv')
new("YW00",R8/'wf/accept_public.py')
new("YW01",wf/'collect.py')
new('YW02',wf.parent/'train_private_r2.py')

batch('YS',15,ssh/'9517_10.4.42.241','stdout.txt request.txt meta.json')
new('YH00',R7/'hp/PLAN.tsv')
new('YH01',R8/'auto/HP_INPUTS.tsv')
new('YH02',R/'hp/pc_link.py')
new('YH03',W/'msg_hp9.json')
batch('YH',4,R7,'OWNER_HP_CL1307.txt REQUEST_HP_CL1307.md CLAIMS_REQUEST_HP_CL1307.txt')
batch('YH',7,R7/'work','hpseq.txt oseq.txt')
new("YH09",R7/'work/msg_hpseq.json')

new("YH10",W/'hp_link_check.py')
batch('YS',18,W,'ops9.py OPS9.tsv')
batch('YM',19,m9,'STAGE_r3.md CLAIMS_STAGE_r3.txt')

batch('YS',20,ssh/'9518_10.4.42.241','stdout.txt request.txt meta.json')
batch('YM',21,m9,'ISSUE.md CLAIMS_ISSUE.txt')

batch('YS',23,ssh/'9519_10.4.42.241','stdout.txt request.txt meta.json stderr.txt')
batch('YS',27,ssh/'9520_10.4.42.241','stdout.txt request.txt meta.json')
batch('YM',23,m9,'issue.sh collect.sh hold_receipts.sh')

batch("YM",26,m9,"REPORT_MT_HOLD.md CLAIMS_REPORT_MT_HOLD.txt")
new("YM28",W/"msg_mt9c.json")
new("YV07",W/"msg_rv9d.json")
new("YM29",T/"cl722_mtr_trial_dispatch/supp06_womd_train_extra_keys_241.py")

evo9=m9.parent/'formal_training_241_20261202/evo_preparation/concurrent_r2'
batch('YM',30,evo9,'MIGRATION_COMPLETION_SUMMARY.json completion_readback/COMPLETION_READBACK.json')
new('YM32',m9.parent/'handoff_20261206/HANDOFF_CL829_WOMD_241_20261206.md')

new("YM33",ssh/"5520_10.4.42.241/stdout.txt")

batch('YV',8,rv9,'POSTMORTEM_MT_CL1308_A01.md CLAIMS_POSTMORTEM_MT_CL1308_A01.txt')
batch('YA',7,R,'REQUEST_MT_RECOVERY_CL1309_r2.md CLAIMS_REQUEST_MT_RECOVERY_CL1309_r2.txt')
m9r=m9.parent/'cl1309_mt_repair_local'

batch('YT',0,W,'obs118b.txt obs142b.txt obs133b.txt obs139b.txt check118b.sh check142b.sh check133b.sh check139b.sh')
batch('YT',8,ssh/'9521_10.4.42.241','stdout.txt request.txt meta.json stderr.txt')
batch('YT',12,ssh/'9522_10.4.42.243','stdout.txt request.txt meta.json')
batch("YR",0,m9r,"CHAIN.tsv code/PACKAGE.tsv code/metadata_only.py code/launch_cpu.py code/cpu_origin.py call_chain.py stage.template issue.sh collect.sh PHYSICAL_SCOPE.json changes.diff")
new("YR11",W/'msg_rv9e.json')

new('YH11',T/'cl1308_hp_origin/adapter.py')
new('YH12',W/'hp9.txt')
batch("YR",12,m9r,"REVIEW_A02.md CLAIMS_REVIEW_A02.txt")

new('YA09',R/'OWNER_MT_A02_CL1309.txt')
batch('YV',10,rv9,'REVIEW_MT_CL1308_A02_STATIC.md CLAIMS_REVIEW_MT_CL1308_A02_STATIC.txt')
batch('YH',13,R/'hp','pc_link_r2.py PC.diff')
batch('YH',15,W,'hpv9.txt hp_check_r2.py')
new('YT15',R/'ETA_CL1309.tsv')
new('YT16',W/'current9.py')
new('YM34', m9.parent/'cl1138_gpu1/records/ssh241_08_s0708_files.txt')

batch('YH',17,W,'hpv9b.txt msg_hpv9b.json msg_hpv9.json')
new('YM35',W/'msg_mt9f.json')
new("YW03",R8/"wf/MODULE_WOMD_v0_6_CL1308.txt")

m9b=m9.parent/'cl1309_mt_a02_bound'
batch("YB",0,m9b,"CHAIN.tsv code/PACKAGE.tsv code/metadata_only.py code/launch_cpu.py code/cpu_origin.py call_chain.py stage.template issue.sh collect.sh PHYSICAL_SCOPE.json changes.diff")

batch('YB',11,m9b,'REVIEW_BOUND_A02_r2.md CLAIMS_REVIEW_BOUND_A02_r2.txt stage.sh')
new('YB14',W/'verify_bound.py')
dwn9=m9r/'downstream'
batch('YG',0,dwn9,'REVIEW_DOWNSTREAM.md CLAIMS_REVIEW_DOWNSTREAM.txt controller.py roles.py transfer.py private_io.py original.py ORIGINAL241.tsv LOCAL.tsv')

batch('YV',12,rv9,'BOUND_MT_CL1308_A02.md CLAIMS_BOUND_MT_CL1308_A02.txt')

batch("YB",15,m9b,"PLACE02.md CLAIMS_PLACE02.txt")
new("YB17",W/"msg_mt9g.json")
new("YV14",W/"msg_rv9g.json")
new("YV15",W/"msg_rv9f.json")

batch("YJ",0,ssh/'9523_10.4.42.241','stdout.txt request.txt meta.json')

new('YD03',d8/'B1_r2/package/cl1306_keyan10/dense/storage.py')

batch("YJ",3,ssh/"9524_10.4.42.241","stdout.txt request.txt meta.json stderr.txt")
batch('YD',4,W,'disk9.py volumes.tsv')
batch("YB",18,m9b,"SEND02.md CLAIMS_SEND02.txt send02.sh")

batch("YJ",6,ssh/"9525_10.4.42.241","stdout.txt request.txt meta.json")
batch("YB",21,m9b,'STATUS02.md CLAIMS_STATUS02.txt status02.sh RECEIVE02.md CLAIMS_RECEIVE02.txt receive02.sh')

batch("YB",27,m9b,"STARTED_A02.md CLAIMS_STARTED_A02.txt")
batch("YR",0,ssh/"9526_10.4.42.241","stdout.txt request.txt meta.json stderr.txt")
batch("YR",4,T/"cl1286_mtr06_highest_certificate","OWNER_CL1286.txt RELEASE_CL1286_C06.md CLAIMS_RELEASE_CL1286_C06.txt run86.sh produce86.py")

batch("YV",16,rv9,"DOWNSTREAM_MT_CL1308_A02.md CLAIMS_DOWNSTREAM_MT_CL1308_A02.txt")
mdesc=m9.parent/'cl1309_mt_descriptor_local'
batch("YG",9,mdesc,'REVIEW_DESCRIPTOR.md CLAIMS_REVIEW_DESCRIPTOR.txt descriptor_bridge.py DESCRIPTOR.tsv DESCRIPTOR.diff')
batch("YU",0,ssh/"9526_10.4.42.241","stdout.txt request.txt meta.json stderr.txt")
batch("YU",4,T/"cl1286_mtr06_highest_certificate","OWNER_CL1286.txt RELEASE_CL1286_C06.md CLAIMS_RELEASE_CL1286_C06.txt run86.sh produce86.py")
batch("YR",0,m9r,"CHAIN.tsv code/PACKAGE.tsv code/metadata_only.py code/launch_cpu.py code/cpu_origin.py call_chain.py stage.template issue.sh collect.sh PHYSICAL_SCOPE.json changes.diff")

batch("YJ",9,ssh/"9527_10.4.42.241","stdout.txt request.txt meta.json")
new("YU09",m9b/"code/origin241.py")

new('YU10',R/'OWNER_241_CL1309.txt')
new('YU11',W/'before241.sh')
batch('YU',12,T/'cl1286_mtr06_highest_certificate','activate86.sh status86.sh')
new('YU14',T/'cl1220_multiobj_readiness_and_deployment/DEPLOYMENT_RULE_CL1220.md')
new('YU15',T/'cl1284_mtr06_highest_full/run84.sh')

batch('YV',18,rv9,'DESCRIPTOR_MT_CL1308_A02.md CLAIMS_DESCRIPTOR_MT_CL1308_A02.txt')
new('YV20',W/'msg_rv9h.json')
new('YB29',W/'msg_mt9h.json')

new('YG14',R/'mtr/current_snapshot.py')
batch('YG',15,mdesc,'controller.py roles.py')
batch('YJ',12,ssh/'9528_10.4.42.241','stdout.txt request.txt meta.json')

batch('YU',16,ssh/'9452_10.4.42.241','stdout.txt request.txt meta.json')
new('YV21',W/'msg_rv9i.json')

batch("YV",22,rv9,"CURRENT_SNAPSHOT_MT_CL1308_A02.md CLAIMS_CURRENT_SNAPSHOT_MT_CL1308_A02.txt")
new('YU19',W/'admin241.py')

batch("YJ",15,ssh/'9529_10.4.42.241','stdout.txt request.txt meta.json')

batch("YJ",18,ssh/'9530_10.4.42.241','stdout.txt request.txt meta.json')

batch('YF',0,ssh/'9537_10.4.42.241','stdout.txt request.txt meta.json')
batch('YF',3,ssh/'9538_10.4.42.241','stdout.txt request.txt meta.json')
batch('YF',6,ssh/'9536_10.4.42.241','stdout.txt request.txt meta.json')

new('YW04',wf/'receipt_3138.json')
batch('YW',5,identify('ZW26').parents[1]/'3138_10.2.15.142','stdout.txt meta.json')
new('YW07',wf/'WF-T-CL1307-a01.STARTED.json')
new('YW08',wf/'collect.sh')

batch('YF',9,m9b,'REPORT_MT_A02_CLOSED.md CLAIMS_REPORT_MT_A02_CLOSED.txt')

new('YU20',m9.parent/'label_free_throughput_20261206/womd/gpu0_a0016_20261209/womd_throughput_gpu0.py')

batch("YU",21,ssh/'9539_10.4.42.241','stdout.txt request.txt meta.json')
batch("YU",24,ssh/'9540_10.4.42.241','stdout.txt request.txt meta.json')
batch('YU',27,W,'recheck241.sh recheck241_r2.sh')

new('YW09',wf/'receipt_3139.json')
batch('YW',10,identify('ZW26').parents[1]/'3139_10.2.15.142','stdout.txt meta.json')
