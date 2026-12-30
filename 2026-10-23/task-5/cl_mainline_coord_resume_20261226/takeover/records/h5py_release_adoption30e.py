"""Independent release comparison. Treat wheel as bytes, never load it."""
from pathlib import Path
from zipfile import ZipFile
from io import BytesIO
from hashlib import sha256
import sys,json
pins={"hwheel":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/official.whl","8975273c2c5921c25700193b408e28d6bdd0111c37468b2d4e25dcec4cd1d84d"],"hrel":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/records/release.json","acf09e71f9b25db02081a260399e4e9020da7bec56d291d1f597d01b52f4b760"],"hroles":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/ROLES_E.json","800942eb15304bfc1cafb6165662515753f806327c0a9a9f2906923621707508"],"href":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/REFERENCE_E.json","22020d0df36f2d83f8925f6db9c13bf94e3f5208794b930b83f15fccdf277543"],"hint":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/INTERSECTION_E.json","7990e2082dfca8788804a9914a07f9c039bf5946e15aafae01031ac6d722383e"],"sal75":["cl131_post_seed2_tools/phase_b/ssh_log/12875_10.4.42.241/stdout.txt","f31eed2f374de2b444ee1cb38eebba91124f2827a05862fbfc83031d412fd65e"],"mte0":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/HANDOFF_H5PY_30E.md","90a413a0fe20690eaec6cd12d5de49a90878f3ed30bf44570a430ff19685f52b"],"mte1":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/CLAIMS_HANDOFF_H5PY_30E.txt","9fabe0c44b8b5dcffe28d2c48ce1177f3029be209d7675b3006bc027eec3d053"]}
def digest(b):
 return sha256(b).hexdigest()
def proof(k):
 f,h=pins[k];b=Path(f).read_bytes()
 assert digest(b)==h
 return b
assert __debug__ and digest(Path(__file__).read_bytes())==sys.argv[1]
m=json.loads(proof("hrel"))
name="h5py-3.16.0-cp310-cp310-manylinux_2_28_x86_64.whl"
one,=[obj for obj in m['urls'] if obj['filename']==name]
assert one['url'].startswith("https://files.pythonhosted.org/") and not one["yanked"]
wheel=proof('hwheel')
assert one["digests"]["sha256"]==digest(wheel) and one["size"]==len(wheel)
base={"h5py/__init__.py","h5py-3.16.0.dist-info/METADATA","h5py-3.16.0.dist-info/WHEEL"}
with ZipFile(BytesIO(wheel)) as z:
 files=z.namelist()
 assert len(files)==len(set(files))
 libs={n for n in files if n.startswith('h5py/') and n.endswith('.so')}
 assert len(libs)==25 and base<=set(files)
 bound={n:[digest(z.read(n)),z.getinfo(n).file_size] for n in sorted(libs|base)}
 roles=json.loads(proof('hroles'))['available']
 assert set(roles)=={n.split('.')[0].replace('/','.') for n in libs}
 for n in libs:
  r=roles[n.split('.')[0].replace('/','.')]
  assert r['sha256']==bound[n][0] and r['path'].endswith('/'+n) and r['real']==r['path']
assert json.loads(proof('sal75'))['h5py']['declared']==bound
assert proof('mte1').splitlines()[-1]==b'RESULT: PASS' and digest(proof('mte0')).encode() in proof('mte1')
print('Release accepted for path and digest allowlist only.',name,digest(wheel),len(wheel))
print('cp310 x86_64 library',len(libs),'metadata 2 entry 1. Verified published wheel members against #12875 declarations.')
print('Roles',digest(proof('hroles')),'source',digest(proof('href')),'comparison',digest(proof('hint')))
print('Only loaded subset admissible on site. Actual load, runtime, permission and entry checks remain separate.')
