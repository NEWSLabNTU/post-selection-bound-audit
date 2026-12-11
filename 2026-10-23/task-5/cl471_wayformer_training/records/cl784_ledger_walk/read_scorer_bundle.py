"""Read only the two identified CL100 scorer source members of the CL168 code bundle."""
import hashlib
from pathlib import Path
import tarfile

ROOT = Path(__file__).resolve().parents[3]
ARCHIVE = ROOT / 'cl168_cross_seed_s2_s3/deploy_cl168.tar'
MEMBERS = ('cl100_f3_scorer/ego_scorer.py', 'cl100_f3_scorer/reference_predictors.py')
with tarfile.open(ARCHIVE, 'r:') as tar:
    for name in MEMBERS:
        member = tar.getmember(name)
        if not member.isfile() or member.size > 2 ** 20:
            raise ValueError('unexpected source member')
        with tar.extractfile(member) as f:
            source = f.read()
        print('MEMBER', ARCHIVE.relative_to(ROOT), name, 'SHA256', hashlib.sha256(source).hexdigest())
        for n, line in enumerate(source.decode('utf-8-sig').splitlines(), 1):
            print(f'{n}: {line}')
