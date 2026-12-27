from handover import *
stage,check,arm,progress=sys.argv[1:5]
files=[p/'PLAN_243_PARALLEL06_r2.md',p/'CLAIMS_PLAN_243_PARALLEL06_r2.txt',p/'deployed.tsv',record(stage),record(check),record(arm),record(progress),p/'takeover.sh',p/'parallel_runner.py',p/'guard.py',p/'stage.sh',p/'arm.sh',p/'progress.sh',p/'prearm.sh',p/'CLAIMS_PLAN_243_PARALLEL06.txt',p.parents[1]/'cl1180_n1zero243/code/check_zero.py',root/'cl1249_ndpnet08_host_placement/RECORD_CL1249A_OWNER_AND_243_ZERO.md']
for n in sys.argv[5:]:files.append(root/'cl1265_ndpnet06_243_zero_parallel'/n)
files.extend([p/'readstart.sh',record(9389)])
body=(p/'summary.txt').read_text()
output('REPORT_CL1265_START_243',body,files,[(p/'deployed.tsv','MATCH',71),(record(progress),'SHARD_START N2_20261006_s00_',1),(record(progress),'START_CHECK rc=0',1)])
