A=/home/thsxw/cl131/cl307_womd_recompute/work_v7/artifacts
cd $A && tar -cf - STAND-IN_verdict.json STAND-IN_resources.json STAND-IN_preflight.json STAND-IN_denial.json STAND-IN_estimate.json STAND-IN_TIMING_C.json STAND-IN_reductions.json STAND-IN_array_checks.json STAND-IN_coverage.json STAND-IN_sample.json STAND-IN_supervisor.log STAND-IN_adjudicator.log | base64 -w0
echo
sha256sum STAND-IN_verdict.json STAND-IN_resources.json STAND-IN_preflight.json STAND-IN_denial.json STAND-IN_estimate.json STAND-IN_TIMING_C.json STAND-IN_reductions.json STAND-IN_array_checks.json STAND-IN_coverage.json STAND-IN_sample.json STAND-IN_supervisor.log STAND-IN_adjudicator.log 1>&2
