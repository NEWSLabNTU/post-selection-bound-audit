N=/home/thsxw/cl131/cl449_blindfit
cp $N/rehearsal_v5r2/REHEARSAL_COMPARE.json $N/rehearsal_v5r2/queue.log $N/evidence_v5r2/ && cd $N && tar --exclude='evidence_v5r2/fixtures/data' --exclude='evidence_v5r2/fixtures/runs' \
  --exclude='evidence_v5r2/fixtures_rerun14/data' --exclude='evidence_v5r2/fixtures_rerun14/runs' --exclude='evidence_v5r2/fixtures_rerun14b/data' \
  --exclude='evidence_v5r2/fixtures_rerun14b/runs' --exclude='evidence_v5r2/strace/data' --exclude='evidence_v5r2/strace/run' \
  --exclude='evidence_v5r2/strace/reader' --exclude='evidence_v5r2/code_rerun14' \
  --sort=name --mtime='2026-11-21 00:00Z' --owner=0 --group=0 --numeric-owner \
  -czf /home/thsxw/cl131/cl449_blindfit/cl449_evidence_v5r2.tgz evidence_v5r2 && sha256sum /home/thsxw/cl131/cl449_blindfit/cl449_evidence_v5r2.tgz 1>&2 && base64 -w0 /home/thsxw/cl131/cl449_blindfit/cl449_evidence_v5r2.tgz && rm -f /home/thsxw/cl131/cl449_blindfit/cl449_evidence_v5r2.tgz
