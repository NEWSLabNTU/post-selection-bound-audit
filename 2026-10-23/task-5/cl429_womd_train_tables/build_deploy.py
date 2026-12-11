"""CL429 deterministic deploy tar + 241 scripts.  usage: python build_deploy.py"""
import base64
import hashlib
import io
import os
import tarfile

HERE = os.path.dirname(os.path.abspath(__file__))
T5 = os.path.dirname(HERE)
SRC = {  # deployed name -> (local path, expected SHA-256 or None for new code)
    'cl240_core.py': ('cl254_training_split_bias/code/cl240_core.py', '00ddbf7367f935c97ba439d2f36a9a82341636ab2982a99c7040cc7191f7af40'),
    'cl243_core.py': ('cl243_stratum_prior_lower_bound/code/cl243_core.py', '5ed1a8ced612c8a7ef084bb52cdd61ee7c212a1c4aae3bfa2472a72baf6616e8'),
    'cl244_core.py': ('cl254_training_split_bias/code/cl244_core.py', '97c93bf403e65397d1938591bb2b6a3fe36ab38d8d1b371629cdcd05decdb04c'),
    'cl247_core.py': ('cl254_training_split_bias/code/cl247_core.py', '4234d407a9d2a1a5632e5a5c21efb92f440e7ce5d563216a3a700adf1b65a4db'),
    'cl254_core.py': ('cl254_training_split_bias/code/cl254_core.py', 'e1457b229ba90e058362e79421c04207270e4c36fcec9d8fe7c874f270171ec0'),
    'cl245_core.py': ('cl253_swap_information_final_and_cg_f1/code/cl245_core.py', 'd41f915f55ff9bc309a9167ade3752531f64e6c3bbfeb4adee79f5b35df482fb'),
    'cl248_core.py': ('cl253_swap_information_final_and_cg_f1/code/cl248_core.py', '2257ac4fc40d351ac1c8ae4bb7da608f974f12f911ec6fc911658e13c09097de'),
    'cl253_core.py': ('cl253_swap_information_final_and_cg_f1/code/cl253_core.py', 'e04ffb3f232609ebbd24c65346b313816028de9789edaed4accb54ccb8e0b9b2'),
    'analysis_core.py': ('cl279_womd_analysis_port/port/analysis_core.py', '7f1d6e0349f81cf6af88cc50285bd141653e4ee1f1f3b572018a802ecba66267'),
    'cl429_tables.py': ('cl429_womd_train_tables/code/cl429_tables.py', None),
    'cl429_recompute.py': ('cl429_womd_train_tables/code/cl429_recompute.py', None),
    'cl429_ctcheck.py': ('cl429_womd_train_tables/code/cl429_ctcheck.py', None),
    'cl429_synth.py': ('cl429_womd_train_tables/code/cl429_synth.py', None),
}
files = {}
for name, (rel, want) in sorted(SRC.items()):
    b = open(os.path.join(T5, rel), 'rb').read()
    got = hashlib.sha256(b).hexdigest()
    assert want is None or got == want, name
    assert b'\r\n' not in b or want is not None, name
    files['code/' + name] = b
buf = io.BytesIO()
with tarfile.open(fileobj=buf, mode='w', format=tarfile.PAX_FORMAT) as tf:
    for n in sorted(files):
        ti = tarfile.TarInfo(n)
        ti.size, ti.mtime, ti.mode, ti.uid, ti.gid, ti.uname, ti.gname = len(files[n]), 0, 0o600, 0, 0, '', ''
        tf.addfile(ti, io.BytesIO(files[n]))
tar = buf.getvalue()
tsha = hashlib.sha256(tar).hexdigest()
open(os.path.join(HERE, 'deploy_cl429.tar'), 'wb').write(tar)
sums = ''.join('%s  %s\n' % (hashlib.sha256(files[n]).hexdigest(), n) for n in sorted(files))
open(os.path.join(HERE, 'deploy_cl429.sha256'), 'w', newline='\n').write(sums + '%s  deploy.tar\n' % tsha)
tpl = open(os.path.join(HERE, 'remote', 's1_deploy_synth.template.sh'), encoding='utf-8').read()
out = tpl.replace('__TARSHA__', tsha).replace('__SUMS__', sums.rstrip('\n')).replace('__B64__', base64.b64encode(tar).decode())
open(os.path.join(HERE, 'remote', 's1_deploy_synth.sh'), 'w', newline='\n').write(out)
print(tsha)
print(sums)
