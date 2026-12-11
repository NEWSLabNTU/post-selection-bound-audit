N=/home/thsxw/cl131/cl449_blindfit
cd $N && cp $N/rehearsal_v4/REHEARSAL_COMPARE.json $N/rehearsal_v4/queue.log $N/evidence_v4/ && tar --exclude='evidence_v4/fixtures/data' --exclude='evidence_v4/fixtures/runs' --exclude='evidence_v4/strace/data' \
  --exclude='evidence_v4/strace/run' --exclude='evidence_v4/fixtures_rerun/runs' --exclude='evidence_v4/fixtures_rerun/data' --sort=name --mtime='2026-11-21 00:00Z' --owner=0 --group=0 --numeric-owner \
  -czf /home/thsxw/cl131/cl449_blindfit/cl449_evidence_v4.tgz evidence_v4 && sha256sum /home/thsxw/cl131/cl449_blindfit/cl449_evidence_v4.tgz 1>&2 && base64 -w0 /home/thsxw/cl131/cl449_blindfit/cl449_evidence_v4.tgz && rm -f /home/thsxw/cl131/cl449_blindfit/cl449_evidence_v4.tgz
