D=/home/thsxw/cl131/cl1005_multiobj/womd/diag_free_v3_r2
date -Iseconds
echo "== chain"; grep -v Warn $D/run.log | grep -v '^  self' | cut -c1-9000
echo "=== state end"
