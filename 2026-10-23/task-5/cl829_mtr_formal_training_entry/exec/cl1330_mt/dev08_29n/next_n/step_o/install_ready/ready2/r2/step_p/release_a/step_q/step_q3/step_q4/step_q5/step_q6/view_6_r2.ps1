Write-Output 'C5823 scoring.py'
Get-Content -Encoding UTF8 -LiteralPath 'cl131_post_seed2_tools\tools\cl131\scoring.py' | Select-String -Pattern 'cl149|scorer|reference|identity|eligib|window|history|authority|def |\.py''' | ForEach-Object { $_.Line }
Write-Output 'C5822 common.py'
Get-Content -Encoding UTF8 -LiteralPath 'cl131_post_seed2_tools\tools\cl131\common.py' | Select-String -Pattern 'identity|day|wid|anchor|recording|eligib|scorer|reference|f3' | ForEach-Object { $_.Line }
Write-Output 'C7165 cache_build.py'
Get-Content -Encoding UTF8 -LiteralPath 'cl_mainline_coord_resume_20261226\takeover\records\release131_29p_source\cache_build.py' | Select-String -Pattern 'identity|day|wid|anchor|recording|eligib|scorer|reference|f3' | ForEach-Object { $_.Line }
Write-Output 'C411 native_rows.py'
Get-Content -Encoding UTF8 -LiteralPath 'cl131_post_seed2_tools\tools\cl131\native_rows.py' | Select-String -Pattern 'identity|day|wid|anchor|recording|eligib|scorer|reference|f3' | ForEach-Object { $_.Line }
Write-Output 'C23 access_io.py'
Get-Content -Encoding UTF8 -LiteralPath 'cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py' | Select-String -Pattern 'class|def |\.gate|reader|run_gate' | ForEach-Object { $_.Line }
Write-Output 'C158 MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md'
Get-Content -Encoding UTF8 -LiteralPath 'cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md' | Select-String -Pattern '\bC51 |F3.*\[C|149_gate|cl100' | ForEach-Object { $_.Line }
Write-Output 'C285 DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md'
Get-Content -Encoding UTF8 -LiteralPath 'cl783_mtr_design_r10\DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md' | Select-String -Pattern 'CL100|cl100|CL149|cl149|\[C172\]|^C172 |cl443_wayformer_plan' | ForEach-Object { $_.Line }
Write-Output 'C259 HANDOFF_P06_CURRENT_O.md'
Get-Content -Encoding UTF8 -LiteralPath 'cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\HANDOFF_P06_CURRENT_O.md' | Select-String -Pattern '149|scorer' | ForEach-Object { $_.Line }
Write-Output 'C274 HANDOFF_P06_SOFT_N.md'
Get-Content -Encoding UTF8 -LiteralPath 'cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\HANDOFF_P06_SOFT_N.md' | Select-String -Pattern '149|scorer|cl100' | ForEach-Object { $_.Line }
