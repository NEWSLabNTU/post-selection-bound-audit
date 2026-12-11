import socket,zipfile,hashlib
from pathlib import Path
assert socket.gethostname()=='autodl-container-cf62499659-e84c6e05'
N=Path('/root/autodl-tmp/autobot_train_v1');p=N/'source/local_code_archive.zip'
assert hashlib.sha256(p.read_bytes()).hexdigest()=='ea64623ca2b5c0da24e07d4abc0799aee3654c2481e3bdd2bbf548aa7b5c7731'
with zipfile.ZipFile(p) as z:
 for e in z.infolist():
  target=(N/e.filename).resolve();assert target.is_relative_to((N/'code').resolve())
 z.extractall(N)
print('AUXILIARY_CODE_ARCHIVED')
