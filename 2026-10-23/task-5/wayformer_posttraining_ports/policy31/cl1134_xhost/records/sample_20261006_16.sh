nvidia-smi --query-gpu=index --format=csv >&2
set -e
nice -n 19 python3 -IBS - <<'PY'
import hashlib,base64,sys,io,zipfile
from pathlib import Path
d=Path('/home/thsxw/cl812_s06_rehearsal_01/ledgers/formal')
assert d.resolve()==d
f=io.BytesIO()
with zipfile.ZipFile(f,'w') as z:
 for w,h in [('ab284eab9e61241da72912f600f5a214620a12c8c45fc67e6769df09ab2644dc', 'efd9cd0991d92a9ed0e15edaec0305fd20a46fd78778d14555d910bbd566fd1e'), ('5d5954465755c5204b82bd84806f5212d797c4c3f1aadeb7ccfd3451db03b719', 'f7aca658da6710ddea17da385c64541313df00af4f5050ffeb3f9297304c22e4'), ('32f048d31ccc9a8fca9d9ea97063104b84b9359787feae01f36384b43138de32', '64d2158acfcd2961cf61aae24f25e680e11a07644e72429d338cd48414dd256a'), ('6c427cf8c12b79fe62f634b51d7f58fcfc272d9763766769b99fe64da93cc93a', 'd1607eccf0a87e5b19cf4ce53484e3063c212210b6b6c3fd53c0288fcf873add'), ('3701ffec31c0d8dde8712fd1dd0845c93344655299e7bbf0b93ac08a4e9f9280', '4e2c2e5fa03a54a38d0c81b154e57d2f5be111aab147b568195c2ead712bfa87'), ('7f0c1258f3693ce9540a077f9be89e1a3cd23eca826e80a5fbfe209e2ccd31ea', '2c9e2b547f663ef995ecb237b9ccb8b0ee12826c3d77d90d2727b4e40bc81fb1'), ('68b10dae15cf5678f940932ec9ae68cff96a09316af45fd177b8761f81a350c9', 'e32c44befaab16a2a46924c04f89e9f05e40b20563097f57d6302e9b257e92d4'), ('535f76ad235330df8f5ce487c2bb2f7d594ea2ab12c4c045744220ffc3daf463', '8e64e54bf8a24881c2fdb18e8795660faa7ffa9fd59246d1cfafcad8676f338c')]:
  p=d/(w+'.npz')
  assert p.resolve()==p
  b=p.read_bytes()
  assert hashlib.sha256(b).hexdigest()==h
  z.writestr(p.name,b)
print('DATA',hashlib.sha256(f.getbuffer()).hexdigest(),flush=True)
f.seek(0)
for b in iter(lambda:f.read(98304),b''):sys.stdout.buffer.write(base64.b64encode(b)+b'\n')
PY
