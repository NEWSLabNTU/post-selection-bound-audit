$ErrorActionPreference="Stop"
$t="cl829_mtr_formal_training_entry/exec/cl1330_mt";$b="$t/link08prod";$p="cl1330_keyan10/mt/primary30"
$e='cl829_mtr_formal_training_entry/exec';$z='cl131_post_seed2_tools/phase_b/ssh_log';$m='cl1330_keyan10/mt';$r='cl1330_keyan10/records';$d='cl1329_keyan11/da29/r2';$f="$d/collect_01/fit29";$dir="$t/primary_local/env1278";$lines=@'
calibration|@e/cl1309_mt_a02_bound/code/calibration.py|76-86
independent|@e/cl1309_mt_a02_bound/code/check_train.py|11-end
policy|cl1278_cross_environment_review/OWNER_ENV_SIGNOFF.txt|3-7
legacy|cl1278_cross_environment_review/ENV_CL1278_r2.tsv|18-27
gate|cl1278_cross_environment_review/GATE_CL1278_ENVIRONMENT.md|9-14,20,26,33
plan|cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/executor_prep/MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md|286,293,299,395
A04|cl428_womd_addendum04_freeze/WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md|324-327,405-407,432-438,478,555-557
tgrant|cl1308_keyan10/REQUEST_MTR_T_CL1308.md|8-22
treplace|cl1309_keyan10/REQUEST_MT_RECOVERY_CL1309_r2.md|14-20
weights|cl1308_keyan10/mtr/BINDINGS.tsv|1-4
origin|@e/cl1309_mt_a02_bound/REPORT_MT_A02_CLOSED.md|5-19
cpu|@z/9537_10.4.42.241/stdout.txt|1-10
history|@e/cl1309_mt_a02_bound/code/history.py|12,46,78,95
predict|@t/review7/code/model241.py|56-58,81-107
runtime|@t/review7/code/site241.py|262-273
meta|@t/review7/code/private_io.py|46-82
traincheck|@t/training/receipt_stage.py|30-44
treview|@m/TRAIN_REVIEW.txt|1-4
t7|@m/PRIORITY7.txt|1-3
tpass|@m/CLOSED_241_MT_CL1308_a02.md|5-14
idx|@t/receive08/origins.json|1
feed|@t/receive08/feed29.py|24-65,113-131
links|@t/primary_local/paired_feed.py|1-21
bind|@t/primary_local/handoff30.py|whole
oldcheck|@t/primary_local/handback_delta01.txt|whole
feedcheck|@t/primary_local/feed_delta01.txt|1-2
dev|cl_mainline_mtr_device_20261222/NOTE.md|6-17,29-33
cmp|cl_mainline_mtr_device_20261222/CHECKS.txt|1-19
06build|@z/9445_10.4.42.241/stdout.txt|5904-5905
06cost|cl1284_mtr06_highest_full/REPORT_CL1284_F_AND_C06.md|10-12,45,51
06F|cl1284_mtr06_highest_full/produce84.py|47,70-92
06C|cl1286_mtr06_highest_certificate/produce86.py|112-118
06both|@z/10116_10.4.42.241/stdout.txt|2
pair|@b/overlay/pair139.py|68-80,96-160
07C|cl_mainline_review_handback_20261220/ENV139.txt|11-12,31-38
07lost|cl_mainline_review_handback_20261220/META_139.txt|11-24
07B|@t/final07b/aggregate07b.out|2
exception|@m/DECISION_07B.md|3-7
diag|@r/primary30_evidence.txt|whole
pre|@p/BEFORE_08.md|5-15,22-35
08FC|@b/phaseC08_0022.out|1-9
08lib|@b/order139_env08proj.out|1
07lib|@b/order139_family07.out|whole
auth07|@p/DELEGATED_139_07.txt|1-7
auth08|@p/DELEGATED_139_08.txt|whole
order|@p/ORDER_HIGH.md|3-8
owner|@p/OWNER_ORDER_HIGH.md|1-11
order06|@t/orderhigh/highest_order.py|18-26,59-104,122-177
order07|@t/order139s07/highest_order.py|18-26,59-104,122-177
order08|@t/order139s08/highest_order.py|18-26,59-104,122-177
batch|@t/orderhigh/worker.py|47-89
pack|@e/cl1124_order/order_ledger.py|52-85
O6|@z/10304_10.4.42.241/stdout.txt|1-25
H6|@r/return_10304.txt|1
project6|@r/primary30_high06.json|1
projector|@p/high_order_index.py|whole
S07|@b/order139s07_collect07_handover_0022.out|1-3
S08|@b/order139s08_collect08_handover_0022.out|1-3
oldO|@r/primary30_precision.txt|whole
staged|@p/staged.py|28-39,79-149,153-221
fit29.main|@f/main.py|whole
fit29.three_r3|@f/three_r3.py|whole
fit29.dual|@f/dual.py|7-32
fit29.native|@f/native.py|125-151
fit29.independent|@f/independent.py|274-287
mtr_parent29|@d/mtr_parent29.py|whole
mtr_sink29_r2|@d/mtr_sink29_r2.py|whole
paper29|@d/paper29.py|whole
synth|@r/mt_flow.txt|1-14
delta|@r/primary30_staged.txt|1-13
scope|cl_mainline_mtr_scope_20261221/REPORT_r2.md|39-55
flow|@m/test_flow.py|8-16
stagedcheck|@p/test_staged.py|1-20
'@
$refs=[ordered]@{}
foreach($row in ($lines -split "\r?\n")){
 $id,$source,$ln=$row.Split('|')
 if ($source.StartsWith('@')){$source=(Get-Variable -Name $source.Substring(1,1) -ValueOnly)+$source.Substring(2)}
 if(!(Test-Path -LiteralPath $source)){throw $source}
 $refs[$id]=[ordered]@{file=$source;lines=$ln;sha256=(Get-FileHash -LiteralPath $source).Hash.ToLower()}
}

$origins=Get-Content $refs.idx.file -Raw -Encoding utf8 | ConvertFrom-Json
$train=[ordered]@{}
foreach($k in 'p06','c06','p07','c07','p08','c08'){
 $o=$origins.$k
 $src="$z/$($o.n)_10.4.42.241/stdout.txt"
 $h=(Get-FileHash -LiteralPath $src).Hash.ToLower()
 $v=(Get-Content $src -TotalCount 2)[1]|ConvertFrom-Json
 if($h -cne $o.stdout -or $v.stage -cne $k -or $v.state -cne 'CLOSED' -or $v.parent_exit -ne 0 -or ($v.codes -join ',') -ne $(if($k[0] -eq 'p'){'0,0'}else{'0'})){throw $k}
 foreach($key in 'closed','exit_sha','grant','start','rows'){if($v.$key -cne $o.$key){throw "$k $key"}}
 $refs[$k]=[ordered]@{file=$src;lines='2';sha256=$h}
 $train[$k]=[ordered]@{ref=$k;stage=$v.stage;roster=$v.rows;stage_grant=$v.grant;closed=$v.closed;runtime_digest=$v.runtime;exit_digest=$v.exit_sha;codes=$v.codes;parent_rc=$v.parent_exit;wall_seconds=[math]::Round(($v.end-$v.begin)/1e9,6)}
}
$verified=[ordered]@{}
foreach($name in 'synth','delta'){
 $matched=@()
 foreach($row in Get-Content $refs[$name].file){
  if($row -cmatch '^(\S+) ([0-9a-f]{64})$'){
   $a=$Matches[1]
   if($refs[$a].sha256 -cne $Matches[2]){throw $a}
   $matched+=$a
  }
 }
 $verified[$name]=$matched
}
$arm=Get-Content $refs.H6.file -Raw|ConvertFrom-Json
$idx=Get-Content $refs.project6.file -Raw|ConvertFrom-Json
$o6=[ordered]@{}
$verify=@(Get-Content $refs.O6.file |Where-Object {$_ -match '^verify.exit '} |ForEach-Object {($_ -split ' ',3)[2]|ConvertFrom-Json})
foreach($armname in 'formal','certificate'){
 $isC=$armname -eq 'certificate'; $k=if($isC){'O_CERT'}else{'O'}
 $i=$arm.arms.$armname
 $e=$verify[[int]$isC]
 if($idx.$k.closed -cne $i.closed -or $i.H -ne 'pass' -or $e.rc -ne 0){throw $k}
 $o6[$k]=[ordered]@{refs='O6 H6 project6';closed=$i.closed;actions=$i.order;H=$i.H;matched=$i.matched;start_to_verify_exit_s=[math]::Round(($e.end-$i.ns)/1e9,6)}
}
$snap=[ordered]@{}
foreach($id in 'S07','S08'){
 $raw=Get-Content $refs[$id].file -TotalCount 3
 $v=$raw[2].Substring(5)|ConvertFrom-Json
 $snap[$id]=[ordered]@{at=$raw[0];chain=$raw[1];state=$raw[2].Substring(0,4);phase=$v.phase;c_phase=$v.proof.c_phase;ready=$v.proof.ready}
}
$fc=Get-Content $refs.'08FC'.file -TotalCount 9
$snap['08C']=@($fc[0],$fc[7],$fc[8])
$hw=[ordered]@{preflight_06=(Get-Content $refs.'06build'.file -TotalCount 5905)[5904].Split('/')[0].Trim();start_C07=(Get-Content $refs.'07C'.file -TotalCount 34)[33];reader_synthetic_only=(Get-Content $refs.synth.file -TotalCount 9)[8]}
$ledger=[ordered]@{scope='PC administrative evidence only';release=$false;observations=$snap;versions=$hw;training=$train;O06=$o6;reader_source_matches=$verified;refs=$refs}

$times=@(Get-Content $refs.'08FC'.file -TotalCount 6|Where-Object {$_ -match '^EXIT_STAGE '}|ForEach-Object {
 if($_ -match "'begin': (\d+), 'end': (\d+), .*'rc': 0, 'stage': '(formal_produce|formal_original_readback)'"){
  [ordered]@{role=$Matches[3];seconds=([int64]$Matches[2]-[int64]$Matches[1])/1e9}
 }
})
$ledger['F08_wall']=$times
$ledger['epoch40']=@(Import-Csv -LiteralPath $refs.weights.file -Delimiter ([char]9)|Select-Object seed,run_identity,epoch,checkpoint_sha256,run_config_sha256)
$ledger['source_root']='D:\Codex\2026-10-23\task-5'
$ledger['timing']='Training wall = (end - begin)/1e9. O wall = (verify.exit.end - START.ns)/1e9. Wall includes waits inside the stage. No utilization correction.'

$ledger|ConvertTo-Json -Depth 12
