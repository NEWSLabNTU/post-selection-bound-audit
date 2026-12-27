# read only: wait for the end of the pre-label program, then its log, digests and summary
R=/home/thsxw/cl131/cl1005_multiobj/heldout/prelabel
for i in $(seq 1 54); do grep -q "^rc=" $R/a1.log && break; sleep 10; done
date -Iseconds; tail -5 $R/a1.log; ls -la $R/a1; sha256sum $R/a1.log $R/a1/*.npz $R/a1/*.json; echo "=== SUMMARY"; cat $R/a1/SUMMARY.json; echo "=== MANIFEST"; cat $R/a1/MANIFEST.json
