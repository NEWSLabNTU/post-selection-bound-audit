"""Full registered synthetic shape on local Linux storage, archived back into the task."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tarfile
from datetime import datetime

TEST=Path(__file__).resolve().parent;TASK=TEST.parents[1]
stamp=datetime.now().strftime('%Y%m%dT%H%M%S')
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path('/tmp/cl286_amendment04_tests')/('fullscale_'+stamp)
out=TASK/('amendment04_work/final/fullscale_ext4_verified' if len(sys.argv)>1 else 'amendment04_work/final/fullscale_ext4');out.mkdir(parents=True,exist_ok=False)
env=dict(os.environ,OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1',CL286_TEST_TRACE=str(root/'trace'))
if len(sys.argv)>1:env['CL286_TEST_REUSE_SETUP']='1'
argv=[sys.executable,'-S','-B',str(TEST/'lifecycle04.py'),str(root),'fullscale_disconnect']
(out/'launch.json').write_text(json.dumps(dict(at=datetime.now().astimezone().isoformat(),argv=argv,local_only=True),indent=2)+'\n')
with (out/'stdout.txt').open('xb') as stdout,(out/'stderr.txt').open('xb') as stderr:
    result=subprocess.run(argv,env=env,stdout=stdout,stderr=stderr)
if (root/'results.json').exists():shutil.copyfile(root/'results.json',out/'results.json')
if (root/'trace').exists():shutil.copytree(root/'trace',out/'trace')
# Keep complete synthetic inputs and outputs as one archive, avoiding slow small-file copies.
archive=out/'FULLSCALE_LOCAL_EVIDENCE.tar.gz'
with tarfile.open(archive,'w:gz',compresslevel=1) as bundle:bundle.add(root,arcname=root.name)
h=hashlib.sha256()
with archive.open('rb') as stream:
    for chunk in iter(lambda:stream.read(8*1024*1024),b''):h.update(chunk)
(out/'completion.json').write_text(json.dumps(dict(at=datetime.now().astimezone().isoformat(),rc=result.returncode,
    scratch=str(root),archive=str(archive),sha256=h.hexdigest(),bytes=archive.stat().st_size),indent=2)+'\n')
print('Full-scale local fixture exit',result.returncode,'archive SHA',h.hexdigest(),flush=True)
raise SystemExit(result.returncode)
