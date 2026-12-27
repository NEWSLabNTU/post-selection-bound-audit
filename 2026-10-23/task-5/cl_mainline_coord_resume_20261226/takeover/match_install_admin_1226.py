"""Check transmitted bytes and the installer linkage, never execute any of them."""
import hashlib, json, sys, zlib, base64
from pathlib import Path
root=Path(__file__).resolve().parents[2]
pins=json.loads(r'''{"C01":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\run1_1226_pc\\deploy.sh","c91e1263c337818036b0e5b2528964294fe937d683507433e250763d8087381e"],"C02":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\run1_1226_pc\\install_body.py","835fc1378501d72dda08fe68c5f1b5f7e8bd3fc38c3bd4caed9a5f57a28ba027"],"C03":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\run1_1226_pc\\pack.py","a7494baa9dd68ab55105e25139b1a9072791133df22f06f00db55ff4e8d304be"],"C04":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\run1_1226_pc\\test_install.py","b831d270ba99f3d55840f0132bb5674385ed528e98b69c52464f09c6abfa704a"],"C05":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\run1_1226_pc\\records\\test_install.txt","71d21775e033813b651da6d7f8829a01bb8222dcd724c620c494aeb3c6a4c728"],"C06":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\run1_1226_pc\\records\\pack.txt","4a047be1585629075714488f8f478a832faa6fe7ccbe30f882c0ea10da4ff886"],"C07":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\run1_1226_pc\\data.z","5e9c904de07290b0ecee85fa83f531a106a0363ad57ca47db0b9e7fc566572f3"],"C08":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\run1_1226_pc\\contents.json","94a234927aef49aa4ca6a43de484ddb6b3e8a1a4fd95a837a33158d04bdbcb20"],"C12":["cl131_post_seed2_tools\\phase_b\\ssh_log.py","a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"],"C16":["cl_mainline_owner_mtr_womd_20261226\\OWNER_RULING_MTR_WOMD_20261226_1421.md","c5caedf78d3e2904652a3628f27b8c6345491725d2b07675220ef6374dc6b1f3"],"C20":["cl_mainline_mtr_correction_20261225\\CORRECTION_SCIENCE_LOCK_MTR_WOMD_20261225.md","b0fa36a346192385139e420d2ecefbf25c1aa9f05e32ab2ec5924ddda44c2be0"],"C21":["cl_mainline_mtr_first_read_20261224\\SCIENCE_LOCK_RELEASE_MTR_WOMD_FIRST_READ_20261224.md","cc4bfe90daa3f26d1d4c3de72cfb3f1a9ef857b61fbb12710b215a8c89bfc3c9"],"C25":["cl1335_mtr_womd_s7_registration\\REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md","6d87b6c79d0abfd6946aeecab82b5e5f86642babc92edeec12beca97ce697c95"],"C26":["cl1340_signatures_womd_pages\\SIGNATURE_RECORD_MTR_NDPNET_WOMD_20261223.md","082df4f1d2ed953b91dde31d87a3d3c74a3e02881118ac74601e908eedbfca8b"],"C28":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\PROGRAMS_MTR_WOMD_20261225_r3.json","43617e0aa5526aa4e2aac70c4983e4dda2680128eb083edad3904737a9491533"],"C29":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\watch\\look41.py","3f10cc3920c6a44b0ecee43ec3f4d73b1045ae4f52e31da0a6a37efb4c48d4f1"],"C30":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\watch\\answer41.py","c64d02a4929464b79d094e636ee1d9d5628f8527c9aaca35a7e92687d6796ce6"],"C92":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\run1_1226_pc\\RELEASE.json","c03926121d22c94164fa4a17975b1982fde2dbefec9bd0f6593d9dd0c54f30c9"]}''')
def sha(b):return hashlib.sha256(b).hexdigest()
def check(k,a,b):
    print(k,'observed',a,'expected',b)
    if a!=b:raise ValueError(k)
check('self',sha(Path(__file__).read_bytes()),sys.argv[1])
v={}
for k,(p,h) in pins.items():
    v[k]=(root/p).read_bytes()
    check(k,sha(v[k]),h)
extra={('watch/' if k in ['C29','C30'] else 'signed/')+Path(pins[k][0]).name:pins[k][1] for k in ('C29','C30','C16','C21','C25','C26')}
release=json.loads(v['C92'])
manifest={'code/'+p:h for p,h in release['code'].items()}
manifest.update(extra)
manifest['RELEASE.json']=pins['C92'][1]
payload=json.loads(zlib.decompress(v['C07']))
check('members',len(payload),88)
check('matching names',sorted(manifest)==sorted(payload),True)
check('hash table',manifest==json.loads(v['C08']),True)
for key,h in manifest.items():
    check(key,sha(base64.b64decode(payload[key],validate=True)),h)
prefix="""nvidia-smi --help >/dev/null || exit 70
set -eu
umask 077
export CUDA_VISIBLE_DEVICES=''
/usr/bin/python3 -IBS - <<'MTR_PC_INSTALL'
"""
body=v['C02'].decode('utf-8')
hexed=v['C07'].hex()
block='\n'.join(hexed[i:i+160] for i in range(0,len(hexed),160))
script=prefix+body+'\nSUPPLEMENT='+repr(extra)+'\nidentity()\nSEAL='+repr(pins['C07'][1])+"\nDATA=bytes.fromhex('''\n"+block+"\n''')\ninstall(unpack(DATA,SEAL),RUN,KIT,SPARE)\nMTR_PC_INSTALL\n"
check('reconstructed request bytes',len(script.encode()),len(v['C01']))
check('reconstructed request',sha(script.encode()),pins['C01'][1])
check('correction',release['science_lock']['sha256'],pins['C20'][1])
check('excluded old file','signed/'+Path(pins['C20'][0]).name in manifest,False)
print('Only local installation files and receipts inspected.')
