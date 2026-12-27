nvidia-smi --query-gpu=index --format=csv >&2
set -e
nice -n 19 python3 -IBS - <<'PY'
import hashlib,base64,sys,io,zipfile
from pathlib import Path
d=Path('/home/thsxw/cl812_s07_rehearsal_01/ledgers/formal')
assert d.resolve()==d
f=io.BytesIO()
with zipfile.ZipFile(f,'w') as z:
 for w,h in [('ab284eab9e61241da72912f600f5a214620a12c8c45fc67e6769df09ab2644dc', '0a2a139f44c32c36a3c0dc9c6a73c7800702aa76f86fd32809a5b82b8349075a'), ('5d5954465755c5204b82bd84806f5212d797c4c3f1aadeb7ccfd3451db03b719', 'c279a940e76f5333e1d73cb46a6f797f9066feb3924d214a05cf567b90c91dac'), ('32f048d31ccc9a8fca9d9ea97063104b84b9359787feae01f36384b43138de32', 'da7eda4166416c05612a9d8a13355b7360255ec0a7a438030d324cbaea5b7643'), ('6c427cf8c12b79fe62f634b51d7f58fcfc272d9763766769b99fe64da93cc93a', 'b78ebe928b45d41d4378817d083ec0e07eb4cc4db41b98f4a5a7ad1b8285bd94'), ('3701ffec31c0d8dde8712fd1dd0845c93344655299e7bbf0b93ac08a4e9f9280', 'a3d25a0731b0f00962dbd957ff322ef62da88db70c60d875fe611e41f09476b8'), ('7f0c1258f3693ce9540a077f9be89e1a3cd23eca826e80a5fbfe209e2ccd31ea', '63d231f0f0f7410fd8a17e36453fc61e3cff25e100648457a9300244d0bfed7d'), ('68b10dae15cf5678f940932ec9ae68cff96a09316af45fd177b8761f81a350c9', '0eb25dd2bf2ff3c264a73344952443e7b34a601d5e280ba4b43b52fe5757b366'), ('535f76ad235330df8f5ce487c2bb2f7d594ea2ab12c4c045744220ffc3daf463', '3ea622e5cae51d9284b0841c222dd703e8bd77666df8ff0f75cc15a551301e3f')]:
  p=d/(w+'.npz')
  assert p.resolve()==p
  b=p.read_bytes()
  assert hashlib.sha256(b).hexdigest()==h
  z.writestr(p.name,b)
print('DATA',hashlib.sha256(f.getbuffer()).hexdigest(),flush=True)
f.seek(0)
for b in iter(lambda:f.read(98304),b''):sys.stdout.buffer.write(base64.b64encode(b)+b'\n')
PY
