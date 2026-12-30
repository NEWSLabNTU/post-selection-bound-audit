# The first read probe stopped at the PowerShell parser: a foreach statement cannot feed a pipe directly.
# Collect the same observations before formatting. The administrative source and filenames are unchanged.
$p = 'cl893_autobot_rehearsal_result_review/GATE_CL436_FORMAL_EVO_LOCAL.md'
rg -n '^C0[1-9] \|' $p
$d = 'cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr'
$observations = foreach ($name in 'inputs.py', 'arms.py', 'seed_main.py', 'writers.py', 'store.py', 'phase1.py') {
    $path = Join-Path $d $name
    [pscustomobject]@{ path = $path; exists = (Test-Path -LiteralPath $path -PathType Leaf) }
}
$observations | Format-Table -Wrap -AutoSize | Out-String
