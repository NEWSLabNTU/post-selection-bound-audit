V=/home/thsxw/cl131/policy_pipeline_v1_2_cl224
date -Iseconds; uptime; cat $V/run.rc 2>/dev/null; for r in own additive loso_mean; do echo "-- $r"; tail -1 $V/logs/$r.stderr; done
