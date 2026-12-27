import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'cl1306_keyan10/work'))
from context6 import *
R6=R
R=Path(__file__).resolve().parents[1]
ctx4.R=R
W=R/'work'
batch("ZX",0,R,"OWNER_CL1307.txt PC_H0_CL1307.tsv RECEIPT_H0_heldout_CL1307.json RECEIPT_H0_COMBO_CL253.txt H0_CLOSED.tsv work/close_h.py")
batch("ZX",6,R6,"SUMMARY_CL1306.md CLAIMS_SUMMARY_CL1306.txt INDEX_CL1306.tsv STATIC.tsv")
batch("ZX",10,W,"obs118u.txt obs142u.txt obs133z.txt obs139z.txt check118u.sh check142u.sh check133z.sh check139z.sh")
batch("ZX",18,ssh/"9497_10.4.42.241","stdout.txt request.txt meta.json stderr.txt")
batch("ZX",22,ssh/"9498_10.4.42.243","stdout.txt request.txt meta.json")
batch("ZX",25,R6/'auto/core','identity.py fields.py policy.py pair.py observe.py transport.py')
batch("ZX",31,R6/'wayformer','binding.py facts.py sources.py train_private.py site.py order.py archive.py')
batch("ZX",38,R6/'work','h.refs ops2.refs')
mt=T/'cl829_mtr_formal_training_entry/exec'
npb=identify('OB37').parents[2]

batch('ZM',0,mt,'DELIVERY_CL829_WOMD_PHYSICAL_MEMBERSHIP.md build_membership.py records/cpu_job_241_womd_membership_prepare_v1/womd_membership_spec.json entry_womd_241_archive_wait/mtr_ordered_data.py records/cpu_recovery_241_womd_membership_full_v1_verify.txt eval_4090_production_20261212/tools/ledger_4090_r2.py')
batch('ZM',6,mt/'cl1118_inputs/copies','241__s06_formal__RUN_IDENTITY.json 139__s07_formal__RUN_IDENTITY.json 139__s08_formal__RUN_IDENTITY.json')
batch('ZB',0,npb,'CODE43_r2.tsv b/launch241.py b/launch/blindfit_launch.sh b/cl449/realbind.py REBIND.tsv')
batch('ZH',0,R,'REQUEST_HP_CL1307.md CLAIMS_REQUEST_HP_CL1307.txt')

batch("ZW",0,T/'cl1307_wf_womd_origin',"origin.py train_private_r2.py")
batch("ZW",2,R,"work/result3.txt wft/submit.py wft/FILES.json wft/WFT_STAGED_INPUTS.tsv wft/BUILD.sha256")
new("ZW07",identify('OB05').parents[1]/'records/BINDING_INPUTS_142.txt')
new("ZW08",T/'cl202_womd_train_shards/TRAIN_SHARDS_v1.txt')
new("ZW09",identify('WW48').parent/'SHA256SUMS_BOUND.txt')
batch("ZH",2,R,"OWNER_HP_CL1307.txt work/hp5.json work/hp2.json work/result5.txt work/result2.txt")

batch("ZW",10,R,"REQUEST_WFT_CL1307.md CLAIMS_REQUEST_WFT_CL1307.txt work/buildwt.py")
new("ZM09",next(T.glob('cl1245*/DRAFT*ANNEX*md')))
new("ZM10",next(T.glob('cl1266*/REPORT*md')))
new("ZM11",next(T.glob('cl1286*/RELEASE*md')))

new('ZM12',mt/'handoff_20261206/recovery16/observed/6252/MTR_WOMD_S20261006_NAS.json')
new('ZM13',ssh/'6697_10.4.42.241/stdout.txt')
new('ZM14',mt/'mtr08_ledgers_139_20261211/s08_r2/config_s08_a0004.json')
new('ZM15',mt/'handoff_20261206/s0708_recovery/s07_a0004/observed_6583/MTR_WOMD_S20261007_NAS.json')
new('ZM16',ssh/'6675_10.4.42.241/request.txt')
new('ZM17',ssh/'6675_10.4.42.241/stdout.txt')

batch('ZV',0,W,'obs118v.txt obs142v.txt obs133v.txt obs139v.txt check118v.sh check142v.sh check133v.sh check139v.sh')
batch('ZV',8,ssh/'9499_10.4.42.241','stdout.txt request.txt meta.json stderr.txt')
batch('ZV',12,ssh/'9500_10.4.42.243','stdout.txt request.txt meta.json')
wf=T/'cl1307_wf_womd_origin/a01'
batch('ZW',13,R,'OWNER_WFT_REVIEW_CL1307.txt work/revwt.txt PC_WFT_CL1307.tsv work/startwt.txt work/wtcont.txt')
batch('ZW',18,wf,'WF-T-CL1307-a01.HOLD.json WF-T-CL1307-a01.ADMISSION_CORRECTION.json WF-T-CL1307-a01.ACTIVE.json WF-T-CL1307-a01.STARTED.json collect.py receipt_3051.json')
batch('ZH',7,R,'work/revhp.txt work/revhp2.txt work/hpresult2.txt work/hpresult5.txt hp/CODE.tsv hp/PLAN.tsv hp/files.json hp/controller.py hp/dispatch.py hp/receipt.py hp/workers.py hp/ledger.py hp/entry.py hp/join.py')
batch('ZH',21,T/'cl1307_hp_heldout','parent_r2.py sources.py weights.py pins.py HANDOFF_HP07_HELDOUT_r3.md CLAIMS_HANDOFF_HP07_HELDOUT_r3.txt')
batch('ZH',27,T/'cl1307_hp_combo','combo.py origin_r5.py INTEGRATION_HP07_r6.md CLAIMS_INTEGRATION_HP07_r6.txt')
batch('ZM',18,R,'mtr/ROOTS.tsv mtr/BINDINGS.tsv mtr/train.py work/mtbind.py dense/site118.py')

np7=T/'wayformer_posttraining_ports/policy31/cl1206_7b'
batch('ZB',5,np7,'cl1267a_members/REPORT_CL1267A_MEMBERS.md cl1271_place/REPORT_CL1271_PLACEMENT.md cl1271a_readonly/REPORT_CL1271A_READONLY.md cl1271a_readonly/ARGUMENTS.tsv cl1271a_readonly/LIVE_FILES.tsv cl1271a_readonly/derive.py')
batch('ZB',11,R6,'DECIDE_B_CL1306.md CLAIMS_DECIDE_B_CL1306.txt')
batch('ZV',15,R,'dense/SPACE.tsv ETA_CURRENT.tsv work/eta7.py')

batch('ZB',13,R,'nuplan/desktop.py nuplan/RECHECK.tsv CHECKS.txt work/verify7.py')
batch('ZO',0,R6/'wayformer','ORDER_SOURCE.tsv MODELS.tsv order_origin.py')

batch('ZM',23,R,'mtr/receipt.py REQUEST_NEXT_CL1307_r2.md CLAIMS_REQUEST_NEXT_CL1307_r2.txt')
batch('ZH',31,R,'hp/pc_reconcile.py hp/BUILD.sha256 work/pc_hp.py work/hpbuild.py')

batch('ZW',24,wf,'receipt_3057.json collect.sh')
batch('ZW',26,T/'cl471_wayformer_training/remote/ssh142_log/3057_10.2.15.142','stdout.txt meta.json')
batch('ZW',28,T/'cl471_wayformer_training/remote/ssh142_log/3043_10.2.15.142','meta.json stderr.txt')

new('ZV18',R/'DECISIONS_CL1307.tsv')

batch('ZQ',0,R,'OWNER_NEXT_CL1307.txt work/hpbind.txt work/revhp3.txt work/revod.txt work/msg_wfo.json work/msg_db.json work/msg_revod.json work/msg_dbfix.json work/msg_hpsite.json')
batch('ZQ',9,T/'cl1307_hp_origin','ORIGIN_HP07.md CLAIMS_ORIGIN_HP07.txt origin_outer.py SHA256SUMS.txt')
new('ZQ13',identify('DD11').parent/'recompute_table.py')
batch('ZQ',14,R6/'readers','native.py independent.py joint.py cl298_core.py')
new('ZQ18',R/'read/three.py')
new('ZQ19',R/'DECISIONS_CL1307_r2.tsv')

batch('ZS',0,W,'obs118w.txt obs142w.txt obs133w.txt obs139w.txt check118w.sh check142w.sh check133w.sh check139w.sh')
batch('ZS',8,ssh/'9505_10.4.42.241','stdout.txt request.txt meta.json stderr.txt')
batch('ZS',12,ssh/'9506_10.4.42.243','stdout.txt request.txt meta.json')
batch('ZQ',20,R,'mtr/AFTER06.tsv nuplan/verify_binding.py work/wfo.txt work/msg_revo.json work/msg_hpsolve.json')
batch('ZQ',25,T/'cl1307_wfo_a01','REVIEW.json SITE_EVIDENCE.json dispatch.sh bind_pc.py entry/FILES.json')

dd7=identify('DD01').parents[1]/'cl1307_dense118'
batch('ZQ',30,R,'work/revo.txt work/msg_revd.json work/current.py ETA_CL1307.tsv dense/SPACE_r2.tsv')
batch('ZQ',35,dd7/'r1','MANIFEST.B1 MANIFEST.B2 control.py training.py independent.py issue.sh boot.py assemble.py')
batch('ZQ',43,T/'cl1307_wfo_a01/entry','run.py wayformer/site.py')
new('ZQ45',R6/'dense/b3.py')

batch('ZQ',46,dd7,'assemble.py parameters.py STATIC_r1.txt')
new('ZQ49',R/'mtr/check_train.py')

batch('ZQ',50,dd7,'REVIEW_CL1307_118_r2.md CLAIMS_REVIEW_CL1307_118_r2.txt PARAMETERS_r1.txt')
new('ZQ53',W/'msg_revd2.json')

fd7=T/'cl1307_hp_fd'
batch('ZA',60,fd7,'CODE.tsv files.json origin_outer.py pc_reconcile.py SHA256SUMS.txt static.txt')
batch('ZA',66,W,'msg_revhp4.json dbfix.txt')

batch('ZA',68,fd7,'HANDOFF_HP07_FD.md CLAIMS_HANDOFF_HP07_FD.txt')
batch('ZA',70,W,'revd2.txt msg_dseq.json')

batch('ZA',72,W,'msg_oseq.json oseq.txt hpsolve.txt msg_hpfix.json')
batch('ZA',76,ssh/'9503_10.4.42.241','stdout.txt request.txt meta.json')
batch('ZA',79,ssh/'9504_10.4.42.241','stdout.txt request.txt meta.json')

batch('ZA',82,W,'revhp4.txt dseq.txt msg_hpfix2.json')
new('ZA85',identify('DD01').parent/'records/cl1307_state02')

fd72=T/'cl1307_hp_fd_r2'
batch('ZA',86,fd72,'CODE.tsv files.json origin_outer.py pc_reconcile.py SHA256SUMS.txt static.txt patches/hp07_fd.py')
batch('ZA',93,W,'msg_revhp5.json hpfix2.txt revhp5.txt')
new('ZA96',dd7/'state118.sh')

batch('ZA',97,fd72,'HANDOFF_FD_R2.md CLAIMS_HANDOFF_FD_R2.txt')
new('ZA99',W/'confirmed_static.txt')

batch('ZT',0,ssh/'9507_10.4.42.241','stdout.txt request.txt meta.json stderr.txt')
new('ZT04',W/'msg_hpseq.json')

batch('ZT',5,R,'ETA_CL1307_r2.tsv work/current_r2.py')
batch('ZT',7,identify('ZW26').parents[1]/'3068_10.2.15.142','stdout.txt meta.json')
new('ZT09',wf/'receipt_3068.json')

new("ZT10",W/'hpseq.txt')
