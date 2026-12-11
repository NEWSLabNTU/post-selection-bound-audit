$roots = @(
    'cl965_heldout7b_apply_entry',
    'cl968_heldout7b_cl965_supp01',
    'cl133_dev_to_241_and_783',
    'cl82_dev_v1_evidence',
    'cl131_post_seed2_tools/tools/cl131',
    'cl162_policy_pipeline_code/code',
    'cl949_heldout_v1_1_scripts/exec_r2'
)
$names = @('eligibility_v1_0_1.py', 'cl78_window_counts_v2.py')
foreach ($name in $names) {
    $found = @(rg --files --hidden --no-ignore @roots -g $name)
    $status = $LASTEXITCODE
    if ($status -gt 1) { exit $status }
    Write-Output "$name expected_in_scope=1_or_more observed=$($found.Length) rg_exit=$status"
    $found | Write-Output
}
