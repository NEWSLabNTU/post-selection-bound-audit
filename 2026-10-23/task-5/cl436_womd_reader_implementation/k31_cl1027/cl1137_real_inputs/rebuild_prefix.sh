set -eu
umask 077
cd /mnt/evo/thsxw/cl1137_reader_real_inputs
export TMPDIR=$PWD CUDA_VISIBLE_DEVICES=''
nice -n 15 ionice -c3 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B - <<'PY'
from pathlib import Path
import datetime,shutil,hashlib
src=Path('inputs/native_history_stream_v1.tar')
bad=src.with_suffix('.tar.partial02')
free=shutil.disk_usage('.').free
print(datetime.datetime.now().astimezone(),'free',free,'need 81 GiB')
assert free>=81*2**30
size=48*2**20
assert src.is_file() and not src.is_symlink() and src.stat().st_size==53*size and not bad.exists() and not bad.is_symlink()
hashes=["0bcc8cf7f2774727dd892ca101cf7580a75176aeb196a72e672873b84adeb77f","7916178d088008ed9141b11b8b3004b33390425c98ed6f2546cf46b1cd0a474d","fefba22da9f84d32580780af95d1e5bc50becb5fbfd25682734541c918c54063","c46471d529750645ae0289e1d472c34f9d565699cb2421244b37e9698393c9db","1852cbc6655e7e7b53c2db986fcabf19da0c2aea5165d8aab51fc4f7d8bb894b","9734f1831a19940aabc80a25cf6c80e94f1bb7d0df7cb17bc06a3844233b3a2a","2f44a8ba417c620747769384ce296458b7070c23f9c8670054a23b41e9a87976","6579d7ee8b2a67d7347dc16f47e074f2326a0820a1c3e11326ec47f2073f12b5","3aecf33e7c8a3f2c5457204f9ec9a8dfaff5861a59aa946b5cfd456c72cef2d1","9d16f1edf23efff4aa2930f3c2a8a1358ca18c10b0193e7293eba7961bba0204","22a52b2fd8b5c099806c682072afec505d005b6c0aa4a3e9641b69a44caef61c","bef0453c58006c0287e2738315a509bc3a390660b419821693d5fda10cf3e1f7","4456300586a81006c3e458cce47a40d0c5c09ced3e933e218a4bb3e11fc1096e","8ad0fa56308855d628a9f69fbbbd79bcf5e9dda6205c3a828150acf3ec90251a","5c7ee55bcb92982c99a4939ef367f11599c095972569eed7fdbbc1191e49c13a","307509e3a3b6b3597fbd18a3b420b229c78f901be004383217205d513ccd97c7","90193c33176f39b08068919e180005fdab0d23eeff723e87c57c98c3434c9255","225b01f337ecab13bd91698c87aa3335f14c8280604543bde7d69acc031e609e","bfda687fb3f8881257cfd9b2e8f2a432550dc81cb0095d31e7c7eea0c81000de","c57555377d1a2ef74f6fb2ae66a42d8d27aefab3391c729a5b97d16d1845a068","971a3302081fc6cbc551b8fb02740dba45bc3ff30fb31104005094fa3322cabe","44cb79e2a7f9cbd0369e24c7bb59aa618c494c2479f9477220ffd28beddedd0b","c508cec4ad934270c0ac29d64a69c5d9b28a76fd7fcd46c5add9b97275fe8f95","c644a4e681250c145ed24481640132e9f16a6236032e6b2939bb20db3eef37b6","af8c58aae2febd1e743590e8ac2c7c3b3cb9549160f4787dda10575f46d5a081","cad6f8566cabc749f98498e1a9fa85dd85e773aa4390949f25b8f47625639126","603f0b58862253751effb953330f148ef0bb568acc737ffe1fcd148a0d7ee3b2","4a6e8a5b17b6fee6590ebf82a51fd203e0a051a81fc5bf3141e373ee973843d0","21784e9d0f7734bfb3c22925c8783570657eb71602bf461a7e3132c68cee5a98","619bdc48aef55346a0c2c6b1ca377b0724b9694e76c2c73fa7e21597857428bc","e192d4a63660fd28d2c347a5d62b31a07dc0122db8cbb5e6c9850254a717e89e","871b0febe01bbb2bab647c7ebd3903c2aa4565c1e65a43210ee725751bfeb003"]
assert len(hashes)==32
print('retaining incomplete transfer',src,src.stat().st_size,bad)
src.rename(bad)
with bad.open('rb') as f,src.open('xb') as g:
    f.seek(21*size)
    for i,h in enumerate(hashes):
        b=f.read(size)
        assert len(b)==size and hashlib.sha256(b).hexdigest()==h
        assert g.write(b)==size
    assert not f.read(1)
print('prefix bytes',src.stat().st_size,'expected',32*size)
assert src.stat().st_size==32*size
PY
