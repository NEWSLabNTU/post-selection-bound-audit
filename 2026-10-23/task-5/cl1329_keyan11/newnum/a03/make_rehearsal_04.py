"""Research 11, CL1329. PC-only: writes the script that installs one build of the K6 new-number kit into
a NEW folder of my own on a host and runs rehearse_a03_01.py there. Sends nothing itself.
Usage: python -I -B make_rehearsal_01.py <T5 root> <build> <118|241> <remote folder (new)> <output .sh (new)> <verdict file name>
"""
import base64, hashlib, importlib.util, json, sys, zlib
from pathlib import Path

T5 = Path(sys.argv[1]).resolve()
build, host, remote, dst = sys.argv[2], sys.argv[3], sys.argv[4], Path(sys.argv[5])
HOME = T5 / 'cl1329_keyan11/newnum/a03'
K = HOME / build
NUM, ORA, KIT = K / 'numeric_a03', K / 'oracle_a03', K / 'e9_a03'
PY = {'118': '/home/thsxw/cl820/cl823/venv/bin/python',
      '241': '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'}
AB = {'118': '/mnt/renegade/thsxw/DenseTNT_CL1312_AB', '241': '/home/thsxw/womd_recv_v1/DenseTNT_CL1312_AB'}
PRE = 'cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35'


def sha(b):
    return hashlib.sha256(b).hexdigest()


def wire(x):
    return json.dumps(x, sort_keys=True, ensure_ascii=False, allow_nan=False).encode()


assert sys.flags.isolated and remote.startswith('/home/thsxw/k11_') and "'" not in remote and not dst.exists()
info = json.loads((K / 'BUILD.json').read_bytes())
spec = importlib.util.spec_from_file_location('pc24', KIT / 'pc24.py')
pc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pc)
verdict = K / sys.argv[6]
pc.u = dict(info['bind'], bundle=info['bundle'], review=sha(verdict.read_bytes()), verdict=verdict.name, seconds=7200,
            issue_by=1, handoff_by=2, terminal_by=3,
            pairs={s: sha(('walk-only pair %s %s' % (build, s)).encode()) for s in ('20261006', '20261007', '20261008')})
code = pc.verify()
files = {'code/' + n: b for n, b in code.items()}
files.update({'numeric/' + p.relative_to(NUM).as_posix(): p.read_bytes() for p in NUM.rglob('*') if p.is_file()})
files.update({'oracle/' + p.relative_to(ORA).as_posix(): p.read_bytes() for p in ORA.rglob('*') if p.is_file()})
files['KIT24.json'] = (pc.X / 'KIT24.json').read_bytes()
files['rehearse.py'] = (HOME / 'rehearse_a03_03.py').read_bytes()
files['code_check.py'] = (T5 / 'cl1329_keyan11/newnum/code_check_01.py').read_bytes()
so = files['numeric/' + PRE + '/cl298/menu28.so']
files['expect.json'] = wire(dict(ab=AB, bind=info['bind'], code=sha(code['FILES.json']), so=sha(so), build=build))
payload = base64.b32encode(zlib.compress(wire({n: base64.b64encode(b).decode() for n, b in files.items()}), 9)).decode()
text = r"""# Research 11, K6 new number (a03), build %(build)s: no-study-data rehearsal on %(host)s in a NEW folder of my own.
# Installs %(count)d files there (kit, numeric tree, coverage file, rehearsal script) and runs the rehearsal once,
# single thread, lowest priority, no GPU. Reads the closed AB folder for digests only. Starts no session, no run.
set -u
umask 077
D='%(remote)s'
date '+%%Y-%%m-%%d %%H:%%M:%%S %%z'; hostname; cat /proc/loadavg
test -e "$D" && { echo "exists already: $D"; exit 3; }
/usr/bin/python3 -I - "$D" <<'PY' || exit 4
import base64, hashlib, json, os, sys, zlib
payload='%(payload)s'
assert hashlib.sha256(payload.encode()).hexdigest()=='%(pin)s'
data=json.loads(zlib.decompress(base64.b32decode(payload)))
root=sys.argv[1]
os.makedirs(os.path.dirname(root),mode=0o700,exist_ok=True)
os.mkdir(root,0o700)
assert os.path.realpath(root)==root
for name,value in sorted(data.items()):
    path=os.path.join(root,name)
    os.makedirs(os.path.dirname(path),mode=0o700,exist_ok=True)
    fd=os.open(path,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600)
    with os.fdopen(fd,'wb') as f:f.write(base64.b64decode(value,validate=True))
print('installed',len(data),'files into',root)
PY
cd "$D" || exit 5
ulimit -c 0
run() { env -i PATH=/usr/bin:/bin LANG=C.UTF-8 HOME=/home/thsxw CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 nice -n 19 '%(py)s' -IB "$@" 2>&1; }
echo "== rehearsal"
run "$D/rehearse.py" %(host)s "$D" "$D/expect.json" | cut -c1-600
echo "== one-byte variants at the entry's own digest gate (each must be refused)"
cp -r numeric numeric_x; printf '\0' >> 'numeric_x/%(pre)s/cl298/menu28.so'
cp -r numeric numeric_z; printf '\n' >> 'numeric_z/%(pre)s/womdr/draws.py'
cp -r numeric numeric_c; printf '\n' >> 'numeric_c/%(pre)s/cl298/cl240_core.py'
for t in numeric numeric_x numeric_z numeric_c; do run "$D/code_check.py" "$D/$t" | head -n 1 | cut -c1-300; done
echo "variants: x = one byte added to menu28.so, z = one byte added to draws.py, c = one byte added to cl240_core.py"
cat /proc/loadavg; date '+%%Y-%%m-%%d %%H:%%M:%%S %%z'
""" % dict(build=build, host=host, count=len(files), remote=remote, payload=payload, pin=sha(payload.encode()),
           py=PY[host], pre=PRE)
sys.path.insert(0, str(pc.L.parent))
import ssh_log
hit = ssh_log.DENY.search(text)
assert not hit and not ssh_log.RM.findall(text), ('word filter', hit)
with dst.open('x', encoding='utf-8', newline='\n') as f:
    f.write(text)
print(dst.name, len(text), 'bytes', sha(text.encode()), '|', len(files), 'files | rehearse.py', sha(files['rehearse.py'])[:16])
