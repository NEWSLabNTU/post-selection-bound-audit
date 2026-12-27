nvidia-smi --query-gpu=index --format=csv >&2
set -e
nice -n 19 python3 -IBS - <<'PY'
import hashlib,base64,sys,io,zipfile
from pathlib import Path
d=Path('/home/thsxw/cl812_s08_rehearsal_01/ledgers/formal')
assert d.resolve()==d
f=io.BytesIO()
with zipfile.ZipFile(f,'w') as z:
 for w,h in [('ab284eab9e61241da72912f600f5a214620a12c8c45fc67e6769df09ab2644dc', 'ade27e94d9b16d64a865ea9dfe2e82d8f2cc916eaa2f11bafb4579f777b7a9a7'), ('5d5954465755c5204b82bd84806f5212d797c4c3f1aadeb7ccfd3451db03b719', '23308815866da3907efe32887b86cfec616a9f0331624d9574267821818bbcb6'), ('32f048d31ccc9a8fca9d9ea97063104b84b9359787feae01f36384b43138de32', '51b173825aeef85fe834e31a994ddb1d3b401d6225ebcc1cdf4402c12d323e62'), ('6c427cf8c12b79fe62f634b51d7f58fcfc272d9763766769b99fe64da93cc93a', '04a8f0c0bb7205b628a7f59003b57443436724cb6ecfa30fa1d39af3564bc5cf'), ('3701ffec31c0d8dde8712fd1dd0845c93344655299e7bbf0b93ac08a4e9f9280', '4f79588ec31c5e7932194e19624ddb83394da2ea8f3a1db59da161edda6478ed'), ('7f0c1258f3693ce9540a077f9be89e1a3cd23eca826e80a5fbfe209e2ccd31ea', '579a4625b6bb5ae9faca62bc812134dba524b804df5e9fa9c62b4293ac48bab8'), ('68b10dae15cf5678f940932ec9ae68cff96a09316af45fd177b8761f81a350c9', '0341eaa60389c47891ee50dfb92f1a2786eb22d680e56f5cd35baf804e19b925'), ('535f76ad235330df8f5ce487c2bb2f7d594ea2ab12c4c045744220ffc3daf463', 'af7ccdce6d58d39b6bbcfd52463929d3975685d93895dc0777fca344c2bf76c0')]:
  p=d/(w+'.npz')
  assert p.resolve()==p
  b=p.read_bytes()
  assert hashlib.sha256(b).hexdigest()==h
  z.writestr(p.name,b)
print('DATA',hashlib.sha256(f.getbuffer()).hexdigest(),flush=True)
f.seek(0)
for b in iter(lambda:f.read(98304),b''):sys.stdout.buffer.write(base64.b64encode(b)+b'\n')
PY
