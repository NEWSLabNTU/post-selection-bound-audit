W=/home/thsxw/cl131/cl307_womd_recompute/rehearsal/work_v7
for f in $W/STAND-IN_coverage_supervisor.json $W/phases/adjudicator/home/STAND-IN_coverage_adjudicator.json $W/phases/fixtures/home/STAND-IN_coverage_fixtures.json $W/phases/reference/home/STAND-IN_coverage_reference.json; do echo "### $(basename $f)"; cat $f; echo; done
