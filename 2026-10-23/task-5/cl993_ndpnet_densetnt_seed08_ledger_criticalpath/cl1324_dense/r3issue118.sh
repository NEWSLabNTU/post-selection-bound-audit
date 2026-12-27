set -eu
umask 077
ulimit -c 0
export CUDA_VISIBLE_DEVICES='' OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1
date -Is
/usr/bin/python3 -I -B - <<'PY'
import sys,os,hashlib,pwd,socket,stat,json,base64,subprocess
from pathlib import Path
host,op,kit,pins,payload,raw=('118', 'issue', {'AB.sha256': 'dc464252458fc69766e3397cb2f4cff56d9eb732f1a60d9e74ccbf35302debd6', 'AB_inputs22.py': 'e0f4db68ef6a8f561d0b12629912867290168413f7d84c4507031c6d5b981292', 'code/binding14.py': '9cfcd079be015ff97795220c03e40fbba371dcc2a4057078064ebce23d3ebaa7', 'code/bridge/admission.py': '82d759cadb365d07d2d09c7d5037902a4354fa6f73319a66690203570a0dfa46', 'code/bridge/anchors22.py': '3557cd679d76de6b6e1f08c8b6f524d5c7f2527f324f6cfa3525b1ff29d0d8b3', 'code/bridge/channel.py': 'aeac180263aadd614aa2b5d3f227f3efcaa9b5630525c3c250ec84f3f29fef89', 'code/bridge/controller.py': '14fc3671093c6df04b74b88115990542005daeca1358e4cf802bc67863e9b0c3', 'code/bridge/downstream.py': 'deb77c63bf49c364a755ec4d510fdfe2190b64ccbdc510695a9db9765b3900b5', 'code/bridge/lineage22.py': '299398b0c25b1a2fb08f7cc42291fe8f2e505da0897acb77821586bb70242472', 'code/bridge/open22.py': '4753c0f470f4b8aedddfc33b8545934dcf6e3d7ca24742368791e419e2a3149d', 'code/bridge/origin.py': '2873e3a08ccb307328e2b990359eb58d81da197db349fa3c692d9153d8d01cdc', 'code/bridge/origin23.py': '4826b66c027907d26ef7bb26ac709af82f455d1596e3070c7df6647cc0745276', 'code/bridge/plan07.py': 'c632f934654941521dd3d8ba9ffeac75cffaeb92bf567501da73d164a97fcd59', 'code/bridge/reader.py': 'ec58a42e842a779864bcb555623e467d5ec3ad5befd86d060495182b99f5e277', 'code/bridge/routes.py': '8a381b48b0247744ca58ea540821832af25b4cdc05c60e15caba1e43f42c4614', 'code/bridge/source22.py': 'cc97a152a1452ad7185150053150ef6f2e57b68b2476e9023abd9241a3dc9b71', 'code/bridge/transfer.py': 'c6f495a0544599765f84f6566cd7a3ea15f15c0362549d9ce944a3e08b9e15d4', 'code/capacity_ab.py': 'beef9335b30356e96ff9678ce1bdef90dc8cd9ad0623b6b19d85f2929a6cd34d', 'code/cl1306_keyan10/dense/b12.py': '77782cd9c89bc153ab6e7001336997184daa9f86c966315fb1a6b7dc45992411', 'code/cl1306_keyan10/dense/b3.py': 'bbbc584f310ec84c2f025b97e9f5d1b8d4a40c9bb3b30f402e211c5a734d0878', 'code/cl1306_keyan10/dense/receive.py': '853657b23a442e9c8e44accf237057177c944f708aad89343103764a6a77c649', 'code/cl1306_keyan10/dense/storage.py': '6e2fa831e03899bc2ac5ee53cb49c222f12d961cf3cc83685a300a9f6cd536c8', 'code/cl1306_keyan10/dense/stream.py': 'd62f44af4ae979e129f93975d45523364a1d1f66a58995907a180e4d7a50d666', 'code/dense_drive.py': '45fb2e3ad09c573c60ccde3b24ea9bc5cc0ded7241dfce24c220aaed2025cccf', 'code/entry_ab.py': '285d79b3f3dcab6d677ca0f28ac0d724a2d50e1d45223771d245a06e39b261cc', 'code/operator_ab.py': '59b35df75e7211dbc97c084b7d82c5a30a2749a9728add1fa79e90156dc11850', 'code/pair_admin.py': '6623965e790a04c4dc97a8d3558da4b0df88bcad2905030cea54c2468afc3a74', 'code/parent14.py': '996205095f028398ef984d3320423db53b97d53144caad49379a70071994607a', 'code/primitives.py': 'dc1d4e3e00c6c16630af6f109266d9063ad707f03efe3262d1db48801ecf7bbb', 'code/profile13.py': '7e2a62c21d3559ee6a1bf79651bfa61d341d7b6cfcf745dff5cdf6e67812e2e7', 'code/r9_input.py': 'f1f19dbf0a33db89cd7f1d5eeb80161b122938149b7c5f2b7e4d281552782bb1', 'code/registry_ab.py': '6dc180509351f897b320e4c61f011b11602f27858684b83b1cb25032ad3f285c', 'code/sealed.py': 'f980ac9584bff4c93a1bb6a5872a42f582503f3c6681aa747589ec10766edf93', 'code/shared_actions.py': '36419fc0410243d129e1d4e4256e21ac088d70d78f62f9b28cf83f298ec7ab1a', 'code/site_parent.py': '8f51f7cd34c4073757eed7ae18b169c1cf2e4b5d31fe82ebe45e94b52ac09df7', 'code/vault.py': '77861ee14def26a0a3111f4598248f4af94592f70d7134edeecebd1ed23f56e1', 'entry24.py': '3e140845d7cff35f3100ce026040c6190499059e07e641bfc909bd0acc4082c9', 'producer24.py': '7242eda45994d4294153e4e87331638d7701b1af53291f77806ea5ff301233ac', 'site22.py': 'ab58f49469f51700a13235503ed41d339db9be2d34b32249fa9858b7fa6f3f04'}, {'driver.py': 'a3f56a46025a6401356e00b33d7bbe1ee23237e328e3ae02ce9642880f2dfa64', 'outer.sh': 'bd93c03f78abf05dd9027466f9e013f96e73d677f9de96fdd234d1745474846d'}, {}, '{"command": "ce8ea6804d402254bead8912edc5eb558c8809c8e2bc748b3c5178fca9214eba", "dossier": "674bf3ce38e2fde5282cc3436d7ee5b564659f7f94bdf6b30cad247bb047df3a", "outer": 2491718, "pair": "a59295af704e99fd7f3d0b16ad7b0cf27c182ce315e209fc84c667aebd14f200", "pane": "%0", "parent": "bbaa077218f3442ce92b6775069df966fc073e1125792a6c37748733877a3676", "permit": "bd811f57a37eac680fe482ad40278f68e9c79f56cb8a7666ee9c5137e66f08be", "pid": 2491722, "plan": "e4dcd630aef411a75e281348a69df8b8d2837352456608de39eb1ab2ad671347", "release": "1153b21d1b94963a742c55aa76e04eeb33c13e4f32575bfa27bfea04c2dc8e61", "role": "B3-source"}')

source=host=='118'
assert socket.gethostname()==('newslab-118-server' if source else 'newslab-server-241')
assert os.getuid()==1000090 and pwd.getpwuid(os.getuid()).pw_name=='thsxw'
r='B3-source' if source else 'B3-intake'
J=Path('/mnt/renegade/thsxw' if source else '/home/thsxw/womd_recv_v1')/'DenseTNT_CL1312_AB'
D=J/'admit24r3'
def folder(p):
    st=p.lstat()
    assert p.resolve(strict=True)==p and stat.S_ISDIR(st.st_mode) and st.st_uid==os.getuid() and stat.S_IMODE(st.st_mode)==0o700
def match(p,h):
    st=p.lstat()
    assert p.resolve(strict=True)==p and stat.S_ISREG(st.st_mode) and st.st_nlink==1 and st.st_uid==os.getuid()
    assert hashlib.sha256(p.read_bytes()).hexdigest()==h
folder(J)
for n,h in kit.items():match(J/n,h)
names=set(os.listdir(J))
holds={n for n in names if n.startswith('hold24-')}
assert not names.intersection(('draft24','summary24','prepared24','go24','authorized24','halt24'))
assert ('closed24' in names)==(op in ('close','accept'))
assert 'DenseTNT-LAB-A-accepted' not in names
if source:
    assert holds=={'hold24-prepared'}
    match(J/'hold24-prepared','056e3841f7eb91839550bdf7ab7664124c9d2753cd2e4a9a15c78c6e4807e709')
else:assert not holds
if op in ('stage','issue'):
    assert not any(n.startswith('DenseTNT-LAB-'+r+'-') or n in ('DenseTNT-CL1312-'+r,'DenseTNT-LAB-A-accepted') for n in names)
if op=='stage':
    D.mkdir(mode=0o700)
    for n,v in payload.items():
        with (D/n).open('xb') as f:
            f.write(base64.b64decode(v,validate=True))
            f.flush();os.fsync(f.fileno())
    match(D/'permit',hashlib.sha256(raw.encode()).hexdigest())
folder(D)
for n,h in pins.items():match(D/n,h)
assert not any(p.name.startswith('fault-') for p in D.iterdir())
if op=='stage':
    argv=['/usr/bin/tmux','-S',str(D/'ctl'),'-f','/dev/null','new-session','-d','-P','-F','#{pane_id} #{pane_pid}',
          '-s','dense_admit24','-c',str(D),'/bin/bash','--noprofile','--norc',str(D/'outer.sh'),str(J),r]
    print('argv_sha',hashlib.sha256(b''.join(os.fsencode(v)+b'\0' for v in argv)).hexdigest(),flush=True)
    subprocess.run(argv,check=True,stdin=subprocess.DEVNULL)
    op='prepared'
sys.stdout.flush()
rc=subprocess.run(['/usr/bin/python3','-I','-B',str(D/'driver.py'),op,r,raw],stdin=subprocess.DEVNULL).returncode
if rc:
    print('HOLD',rc,sorted(p.name for p in D.iterdir() if p.name in ('outer.start','entered','assembled','prepared','outer.exited','authorized')))
    if (D/'outer.exited').is_dir():print('outer_rc',int((D/'outer.rc').read_text().split()[0]))
    if (D/'fault-admission').is_file():print('normalized',json.loads((D/'fault-admission').read_text()))
sys.exit(rc)
PY
date -Is
