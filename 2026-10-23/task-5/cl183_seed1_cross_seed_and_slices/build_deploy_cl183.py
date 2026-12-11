"""Build the deterministic CL183 deploy tar (T5-relative mirror under src/) and fill s_launch.template.sh -> s_launch.sh."""
import base64, hashlib, io, os, tarfile
HERE = os.path.dirname(os.path.abspath(__file__)); T5 = os.path.dirname(HERE)
FILES = [
 'cl189_cross_seed_wrappers/wrap_cl168.py', 'cl189_cross_seed_wrappers/wrap_cl176.py',
 'cl168_cross_seed_s2_s3/cl168_cross.py', 'cl168_cross_seed_s2_s3/SHA256SUMS_CL168.txt',
 'cl176_cross_seed_additivity/cl176_cross.py',
 'cl172_additivity_and_cheap_estimators/cl172_analysis.py', 'cl172_additivity_and_cheap_estimators/cl172_sampler.py',
 'cl172_additivity_and_cheap_estimators/cl172_run.py', 'cl172_additivity_and_cheap_estimators/SHA256SUMS_CL172.txt',
 'cl152_seed2_oracle_descriptives/SHA256SUMS_CL152.txt', 'cl152_seed2_oracle_descriptives/results/out/T1_B1.csv',
 'cl167_seed3_scoring_and_descriptives/SHA256SUMS_CL167.txt', 'cl167_seed3_scoring_and_descriptives/results/out/T1_B1.csv',
 'cl151_seed2_dev_scoring/SHA256SUMS_CL151.txt',
 'cl169_seed3_posthoc_replication/SHA256SUMS_CL169.txt', 'cl169_seed3_posthoc_replication/results/t1/cl155_wrap.json',
 'cl169_seed3_posthoc_replication/results/s3/cl155_A.wrap.json', 'cl169_seed3_posthoc_replication/results/store/store_s2.sha256',
 'cl169_seed3_posthoc_replication/results/store/store_s3.sha256',
 'cl182_seed1_scoring_store_b6/SHA256SUMS_CL182.txt', 'cl182_seed1_scoring_store_b6/results/desc_fetch/desc/out/T1_B1.csv',
 'cl183_seed1_cross_seed_and_slices/cl183_jdiff.py', 'cl183_seed1_cross_seed_and_slices/cl183_driver.py',
]
def h(b): return hashlib.sha256(b).hexdigest()
data = {f: open(os.path.join(T5, *f.split('/')), 'rb').read() for f in FILES}
buf = io.BytesIO()
with tarfile.open(fileobj=buf, mode='w', format=tarfile.USTAR_FORMAT) as t:
    for name in sorted(data):
        ti = tarfile.TarInfo(name); ti.size, ti.mtime, ti.mode, ti.uid, ti.gid, ti.uname, ti.gname = len(data[name]), 0, 0o644, 0, 0, '', ''
        t.addfile(ti, io.BytesIO(data[name]))
tar = buf.getvalue(); open(os.path.join(HERE, 'deploy_cl183.tar'), 'wb').write(tar)
manifest = ''.join('%s  %s\n' % (h(data[f]), f) for f in sorted(data))
open(os.path.join(HERE, 'deploy_manifest.sha256'), 'w', encoding='utf-8', newline='\n').write(manifest)
tpl = open(os.path.join(HERE, 's_launch.template.sh'), encoding='utf-8').read()
out = tpl.replace('__TARSHA__', h(tar)).replace('__MANIFEST__', manifest.rstrip('\n')).replace('__B64__', base64.b64encode(tar).decode())
open(os.path.join(HERE, 's_launch.sh'), 'w', encoding='utf-8', newline='\n').write(out)
print(manifest + h(tar) + '  deploy_cl183.tar')
