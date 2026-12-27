$ErrorActionPreference='Stop'
$pairs=@(@('cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/payload/A1_EVAL_CONFIG.json','2ffa4d2f987c1713d5ad314ff788716c6d494970f3d8b73d9d84dc6e1433591d'),@('cl829_mtr_formal_training_entry/exec/cl1330_nuplan_pc_20261222/a1_rebind_01/replacement/payload/A1_DERIVED_FROM_06_SEED07.json','b45874cd1a51206ffdc769c25e7d46f7427597ebc25401da403c6c41581edffb'))
foreach($p in $pairs){
  $h=(Get-FileHash -LiteralPath $p[0]).Hash.ToLower()
  "$($p[0]) observed=$h expected=$($p[1])"
  if($h -cne $p[1]){throw 'digest'}
  $cfg=Get-Content -LiteralPath $p[0] -Raw | ConvertFrom-Json -AsHashtable
  "seed=$($cfg.seed) case-preserved keys=$($cfg.Keys -cmatch '^(WEIGHT_DECAY|weight_decay)$')"
  $cfg.MOTION_DECODER | ConvertTo-Json -Compress -Depth 6
}
