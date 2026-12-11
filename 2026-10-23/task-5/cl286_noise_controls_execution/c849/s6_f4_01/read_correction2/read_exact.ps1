$names="__init__.py","cache_build.py","common.py","invariants.py","ledger.py","lw_report.py","model_adapter.py","native_rows.py","predictor_quality.py","scoring.py","semantics.py","speed.py"
$paths=foreach($name in $names){Join-Path "cl131_post_seed2_tools/tools/cl131" $name}
rg -n "^import |^from " -- $paths
exit $LASTEXITCODE
