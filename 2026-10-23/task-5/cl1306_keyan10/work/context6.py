from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"cl1305_keyan10_mainlines/work"))
from context5 import *
R5=R
R=Path(__file__).resolve().parents[1]
ctx4.R=R
new('OB00',R/'OWNER_CL1306.txt')
def raw(k,a=1,b=0):
 print(k,identify(k).name)
 for i,l in enumerate(doc(k),1):
    if i>=a and (not b or i<=b) and l.strip():print(i,l)

def site6(n,a,b,s=''):
 for i,j,k in [(n,a,241),(n+3,b,243)]:batch('SV',i,ssh/(str(j)+'_10.4.42.'+str(k)),'stdout.txt request.txt meta.json')
 for i,k in enumerate([118,142,133,139],n+6):new('SV%02d'%i,R/'work'/('obs'+str(k)+s+'.txt'))
site6(1,9490,9491)
new('OB01',T/'cl999_heldout_protected_build_prep/EVIDENCE_7B_SINGLE_LABEL_ACCESS_AND_MULTIOBJ_FIELDS_20261211.md')

new('OB02',identify('WW25').with_name('history.py'))
new('OB03',identify('H16').with_name('RECORD_CL1235_Q6_COUNTS_A_r2.md'))
new('OB04',identify('SV01').parent/'stderr.txt')
root6=wf.parent/'phase_b/root_record'
batch('OB',5,root6,'ROOT_RECORD_WOMD_LZF_v2.json ACCEPTANCE_BASIS_v2.txt PRETRAIN_BINDING_TABLE_WAYFORMER_WOMD_20261208_FOR_CHECK_r2.md')
new('OB08',R5/'INDEX_CL1305.tsv')
new('OB09',R5/'SUMMARY_CL1305.md')
new('OB10',R5/'CLAIMS_SUMMARY_CL1305.txt')

new('OB11',R/'auto/holder_stat.py')

batch('OB',12,wf.parent,'phase_a/scripts/s3_convert_00008.py phase_b/scripts/s3checks_r4a.py phase_a/REPORT_CL992_S3_PHASE_A.md phase_b/REPORT_CL992_S3_PHASE_B_STEPS_6_8.md phase_b/REPORT_CL992_S3_PHASE_B_P10.md')
for s in range(6,9):new('OB%d'%(s+11),wf/('p6_s0%d/MANIFEST.json'%s))
batch('OB',20,wf,'records/STATUS_142_console.txt records/STATUS_142_S07_END_LF.txt records/wait_p6_s08/terminal.txt code/p7g/ref_xy30.py records/RELEASE_P7_S06_LATER_from_241.json')
new('OB25',wf.parent/'cl1008_s08_waiter/records/SSH_2627_stdout.txt')

new('OB26',T/'cl211_womd_train_repilot/final_aggregate.json')
new('OB27',T/'cl202_womd_train_shards/TRAIN_SHARDS_v1.txt')
new('OB28',wf.parent/'seed08_prep_20261211/set/womd-s20261008-v1-application-corrected.json')

new('OB29',wf.parent/'dot_cl992_t1_20261208/DRAFT_womd-s20261006-v1_with_womd_application.json')
new('OB30',wf.parent/'seed08_prep_20261211/extracted/launch_s07_formal_142_20261210.CONFIG.json')

new('OB31',wf/'records/P1_S07_console_1.txt')
new('OB32',mt/'mtr_apply_20261212/r3/code/cl162/features_v1.py')
batch("OB",33,dev/'frozen','cl172_analysis.py cl172_sampler.py cl155_posthoc.py')
new("OB36",dev/'cl131/cache_build.py')
new('OB37',identify('Y03').parent/'b/cl449/supervisor.py')
batch('OB',38,R/'wayformer','binding.py train_private.py order.py archive.py sources.py facts.py ROOTS.tsv MODELS.tsv CHANGES.diff')
new("OB47",R/'work/bind6.py')
new('OB48',R/'SIGN_H0_CL1306.md')
new('OB49',R/'CLAIMS_SIGN_H0_CL1306.txt')

new('OB50',identify('A21').parents[1]/'code/v2/ho_core.py')
new('OB51',identify('MM04').parent/'TABLE_CL1244_ALL.tsv')
new('OB52',identify('MM04').parent/'TABLE_CL1244_TOP.tsv')
new('OB53',identify('MM04').parent/'pair44.py')
new('OB54',R5/'auto/core/pair.py')

batch('OB',55,identify('Y03').parent/'b','outer_wait93_r3.py launch241.py launch/blindfit_launch.sh')
batch('OB',58,R,'auto/core/pair.py auto/core/policy.py auto/core/resident.py auto/core/interface.py auto/core/runner.py auto/CHANGES.diff auto/MEMORY.tsv readers/main.py readers/LINKS.tsv work/reader6.py work/auto6.py')

site6(11,9492,9493,'z')
new("OB69",identify('SV11').parent/'stderr.txt')
batch("OB",70,R,'wayformer/site.py auto/desktop.py nuplan/outer.py nuplan/B.diff readers/cl298_core.py readers/native.py')
batch('OB',76,reader,'cl1257_main/r9_input.py cl1084_g/candidate/reader_r2.py')


batch("SV",21,ssh/'9494_10.4.42.241','stdout.txt request.txt meta.json')
batch('OB',78,R,'ZERO.tsv ETA.tsv work/snap6.py')


batch('OB',81,reader,'cl1152_pc/ERRATUM_CL1152_R9_DENSE_SCORES.md cl1152_pc/CLAIMS_ERRATUM_CL1152_R9_DENSE_SCORES.txt cl1157_arrival/REPORT_CL1157_r2.md cl1257_main/REPORT_CL1257_r3.md cl1257_main/primitives.py')
new('OB86',next(T.glob('cl1155*/*.md')))
batch('OB',87,R/'dense','b12.py b3.py receive.py stream.py train_check.py storage.py')


batch("OB",93,R,"nuplan/metadata142.py nuplan/TREE.tsv readers/controls.py readers/k6_second.py readers/NDP_PATHS.tsv STATIC.tsv work/static6.py")
new("CC01",wf.parent/'phase_b/REPORT_CL992_S3_PHASE_B_STEPS_3_5.md')
batch('CC',2,R/'work','check118z.sh check142z.sh check133z.sh check139z.sh')


new("CC06",T/'cl471_wayformer_training/remote/ssh142_log/2299_10.2.15.142/stdout.txt')
new("CC07",wf.parent/'phase_b/records/STEP2_241_RESULT_6154.txt')
new('CC08',R/'dense/SCORES.diff')
new('CC09',R/'auto/core/bounds.py')
new('CC10',R/'auto/core/independent.py')
new("CC11",R/'auto/core/reducer.py')


batch('CC',12,wf,"records/M6_2/new/RELEASE_P7_S07_MAIN.json records/cl1204_final/check_m6/new/RELEASE_P7_S08_MAIN.json code/p7g/waiter.py")

batch('CC',15,R,'wayformer/order_origin.py wayformer/ORDER_SOURCE.tsv work/actions6.py')
batch('CC',18,T,'cl1302_keyan10_preparation/OWNER_CL1302.txt cl1303_keyan10_mainlines/OWNER_CL1303.txt')
for j,n in enumerate((188,215,216),20):
 new("CC%02d"%j,T/row("WT08",n).split(chr(96))[1])
batch('CC',23,wf,'code/cl1038/make_main_release.py code/cl1162_home/make_main_release.py')


batch('CC',25,R,'DECIDE_B_CL1306.md CLAIMS_DECIDE_B_CL1306.txt dense/SPACE.tsv DECISIONS_CL1306.tsv TRACE_CL1306.tsv')
new("CC30",R5/"site/OPERATIONS_CL1305_r2.md")
new("CC31",R5/"readers/READERS_CL1305.md")
new("CC32",R5/"wayformer/order.py")

batch("SV",24,ssh/'9495_10.4.42.241','stdout.txt request.txt meta.json stderr.txt')
batch("SV",28,ssh/'9496_10.4.42.243','stdout.txt request.txt meta.json')
batch("SV",31,R/'work','obs118u.txt obs142u.txt check118u.sh check142u.sh')
batch("CC",33,R,"APPLICATIONS_CL1306_r2.md CLAIMS_APPLICATIONS_CL1306_r2.txt")


batch("CC",35,R,"ETA_CURRENT.tsv work/latest6.py")
