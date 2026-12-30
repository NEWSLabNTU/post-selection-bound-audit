"""29N source provenance only. No execution of target sources or station access."""
from pathlib import Path
import hashlib
import re

ROOT = Path(__file__).resolve().parents[4]
U = ROOT/'cl_mainline_coord_resume_20261226/takeover'
B = ROOT/'cl1332_mtr_nuplan_118'
H = B/'primary_29a/env_29h'
I = H/'29i'
K = I/'29k'
R = I/'29l/control_list_r2'
N = U/'PRIMARY_BIND_AND_PREP_29N.md'
P = U/'P06_P09_ORIGIN_29K.md'
L = ROOT/'cl131_post_seed2_tools/SHA256SUMS_CL131_A.txt'
F = {N:'74f6c68806aef20d0b156072a22fe2eb3b953e4fc5bde1fd975dc8b6c3727287',
     P:'1c499e9671f60f26cbda58f5e810cf26cc6a15fb1a7e8a86b7d69baaf863976d',
     L:'ec6f69150165caed2d30b78da4d294148d351ed0a305ef3af8638aff8a8a3dbd',
     K/'P06_BASE_29K.sh':'e39495d184dab9764d5fab7cf427ca0f93f65e50f0bb2b23f9293abfdea5bde7',
     K/'bind29k.py':'2df5f3238662ef0346817e91a0c9e31c581e05e7a1a246fb9f493a5519037066',
     I/'29j/load29j.py':'4b6904cefb17ace292db3bffccfb18981b280dabe7b4c392b669e2200bb185fd',
     R/'P06_DEPLOY_DELTA_29L_r2.sh':'e0bad52faca36a30b4c92c1b71a5508461badb1e32e58743692fccf646d60b1a',
     B/'primary_29a/collect_29f/runtime06.py':'82a2600cdd9e562fb755a11b36c5f234e5835507311df95969ea694b270d5996'}
def eq(label,actual,want):
    print(label,'observed',actual,'expected',want,flush=True)
    if actual != want:
        raise AssertionError(label)
for doc in (N,P):
    receipt = doc.with_name('CLAIMS_'+doc.stem+'.txt')
    lines = receipt.read_text(encoding='utf8').splitlines()
    eq(doc.name+' receipt',lines[1].split()[-1],F[doc])
    eq(doc.name+' result',lines[-1],'RESULT: PASS')
for path,h in F.items():
    eq(path.name,hashlib.sha256(path.read_bytes()).hexdigest(),h)

def indicators(paths):
    """Surface relevant references for independent inspection, never approve a release."""
    tags = ('cl149_gate.py','3.10.22','3.16.0','2.2.6','conda-meta/',
            '.whl','.conda','.tar.bz2','patchlevel.h','deployment_sha256')
    return {t:[i for i,s in enumerate(paths,1) if t in s.lower()] for t in tags}

eq('artificial source found',indicators(['f  ./cl149_gate.py'])['cl149_gate.py'],[1])
eq('unrelated scoring test rejected',indicators(['f  ./tests/test_scoring_gate.py'])['cl149_gate.py'],[])
eq('artificial wheel name',indicators(['f  ./numpy-2.2.6.whl'])['.whl'],[1])
eq('metadata alone is not wheel',indicators(['f  ./numpy-2.2.6.dist-info/METADATA'])['.whl'],[])
# Explicit local admin and software paths only. No directory traversal.
docs = [
    N,P,L,H/'HANDOFF_P06_29H.md',I/'HANDOFF_P06_29I.md',I/'HANDOFF_P06_COMPONENTS_29I.md',
    I/'outer_29i/HANDOFF_P06_OUTER_29I.md',I/'29j/HANDOFF_P06_29J.md',I/'29j/P06_FIRST_29J.md',
    I/'29j/load29j.py',K/'P06_BASE_29K.sh',K/'bind29k.py', K/'HANDOFF_P06_29K.md',
    K/'HANDOFF_P06_BASE_29L.md',R/'HANDOFF_P06_ORIGIN_29L.md',R/'HANDOFF_P06_DEPLOY_29L.md',
    R/'P06_DEPLOY_DELTA_29L_r2.sh',U/'static_outer_29i.py',U/'P06_BASE_ONLY_29L.md',
    U/'P06_DEPLOY_READ_29L.md',U/'P06_OUTER_ORDER_29I.md',U/'P06_SOFTWARE_ORDER_29I_r2.md',
    B/'exec/WALK_MTR_NUPLAN_DEV_SCORING_0607_20261225_r2.md',
    B/'exec/EVIDENCE_MTR_NUPLAN_DEV_SCORING_0607_20261225_r2.md',
    B/'exec/site241/make_deploy_r2.py',B/'exec/dev0607_gate26_pc01/HANDOFF_DEV0607_PC26.md',
    B/'primary_29a/collect_29f/runtime06.py',B/'primary_29a/collect_29f/HANDOFF_P06_29F.md',
    B/'primary_29a/admin_29d/HANDOFF_P06_29D.md',B/'primary_29a/HANDOFF_P06_29A_r2.md']
for n,path in enumerate(docs,1):
    data = path.read_bytes()
    lines = data.decode('utf8').splitlines()
    print('SOURCE',n,path.relative_to(ROOT).as_posix(),hashlib.sha256(data).hexdigest(),
          {k:v for k,v in indicators(lines).items() if v})
    if path==L:
        print('MANIFEST line count',len(lines),'gate paths',
              [(i,s[66:]) for i,s in enumerate(lines,1) if 'gate' in s.lower()])
print('INDEXED',len(docs),'NO_RELEASE_DECISION')
