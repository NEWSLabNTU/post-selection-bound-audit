N=/home/thsxw/cl131/cl449_blindfit
cd $N && tar --exclude='evidence_v2/fixtures/data' --exclude='evidence_v2/fixtures/runs' --exclude='evidence_v2/strace/data' \
  --exclude='evidence_v2/strace/run' --sort=name --mtime='2026-11-21 00:00Z' --owner=0 --group=0 --numeric-owner \
  -czf /tmp/cl449_evidence_v2.tgz evidence_v2 && sha256sum /tmp/cl449_evidence_v2.tgz 1>&2 && base64 -w0 /tmp/cl449_evidence_v2.tgz && rm -f /tmp/cl449_evidence_v2.tgz
