"""Fetch only this replay's completed output, preserving exact file bytes."""
import hashlib
import io
import json
from pathlib import Path
import subprocess
import tarfile

HERE = Path(__file__).resolve().parent
REMOTE = '/home/thsxw/cl131/wayformer_autobot_replay_20261205_r1/wayformer_posttraining_ports/autobot_replay/output'
ssh = ['ssh', '-oBatchMode=yes', '-oStrictHostKeyChecking=yes', '-oConnectTimeout=15', 'thsxw@10.4.42.241']
result = subprocess.run(ssh + [f'test -f {REMOTE}/SUMMARY.json && tar -czf - -C {REMOTE} .'], stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=True)
destination = HERE / 'results'
destination.mkdir(exist_ok=False)
manifest = {}
with tarfile.open(fileobj=io.BytesIO(result.stdout), mode='r:gz') as archive:
    for member in archive.getmembers():
        if not member.isfile():
            continue
        target = (destination / member.name).resolve()
        target.relative_to(destination.resolve())
        content = archive.extractfile(member).read()
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(content)
        manifest[str(target.relative_to(destination)).replace('\\', '/')] = hashlib.sha256(content).hexdigest()
(HERE / 'RETRIEVED_SHA256.json').write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf-8')
print(json.dumps({'files': len(manifest), 'compressed_bytes': len(result.stdout)}))
