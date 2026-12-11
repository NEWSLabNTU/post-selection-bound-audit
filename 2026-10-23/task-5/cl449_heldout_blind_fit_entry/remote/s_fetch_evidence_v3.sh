N=/home/thsxw/cl131/cl449_blindfit
cd $N && cp $N/rehearsal_v3/REHEARSAL_COMPARE.json $N/rehearsal_v3/queue.log $N/evidence_v3/ && tar --exclude='evidence_v3/fixtures/data' --exclude='evidence_v3/fixtures/runs' --exclude='evidence_v3/strace/data' \
  --exclude='evidence_v3/strace/run' --sort=name --mtime='2026-11-21 00:00Z' --owner=0 --group=0 --numeric-owner \
  -czf /home/thsxw/cl131/cl449_blindfit/cl449_evidence_v3.tgz evidence_v3 && sha256sum /home/thsxw/cl131/cl449_blindfit/cl449_evidence_v3.tgz 1>&2 && base64 -w0 /home/thsxw/cl131/cl449_blindfit/cl449_evidence_v3.tgz && rm -f /home/thsxw/cl131/cl449_blindfit/cl449_evidence_v3.tgz
