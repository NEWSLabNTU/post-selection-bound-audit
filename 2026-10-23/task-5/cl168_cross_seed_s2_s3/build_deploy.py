"""Build the deterministic CL168 deploy tar and fill s_launch.template.sh -> s_launch.sh."""
import base64
import hashlib
import io
import os
import tarfile

HERE = os.path.dirname(os.path.abspath(__file__))
T5 = os.path.dirname(HERE)
SRC = {
    'cl168_cross.py': os.path.join(HERE, 'cl168_cross.py'),
    'tests/test_cl168_cross.py': os.path.join(HERE, 'tests', 'test_cl168_cross.py'),
    'cl152_desc.py': os.path.join(T5, 'cl152_seed2_oracle_descriptives', 'cl152_desc.py'),
    'stat_inference.py': r'D:\Codex\NewsLab RTX5090\数据集\pretraining_readiness_2026-10-21\code\stat_inference.py',
    'cl100_f3_scorer/ego_scorer.py': os.path.join(T5, 'cl100_f3_scorer', 'ego_scorer.py'),
    'cl100_f3_scorer/reference_predictors.py': os.path.join(T5, 'cl100_f3_scorer', 'reference_predictors.py'),
}
CITY_FROM_TAR = (os.path.join(T5, 'cl152_seed2_oracle_descriptives', 'deploy_cl152.tar'), 'inputs/development_v2_full_recordings.csv')


def h(b):
    return hashlib.sha256(b).hexdigest()


def main():
    files = {k: open(v, 'rb').read() for k, v in SRC.items()}
    with tarfile.open(CITY_FROM_TAR[0]) as t:
        files[CITY_FROM_TAR[1]] = t.extractfile(CITY_FROM_TAR[1]).read()
    buf = io.BytesIO()
    with tarfile.open(fileobj=buf, mode='w', format=tarfile.USTAR_FORMAT) as t:
        for name in sorted(files):
            ti = tarfile.TarInfo(name)
            ti.size, ti.mtime, ti.mode, ti.uid, ti.gid, ti.uname, ti.gname = len(files[name]), 0, 0o644, 0, 0, '', ''
            t.addfile(ti, io.BytesIO(files[name]))
    tar = buf.getvalue()
    open(os.path.join(HERE, 'deploy_cl168.tar'), 'wb').write(tar)
    tpl = open(os.path.join(HERE, 's_launch.template.sh'), encoding='utf-8').read()
    out = (tpl.replace('__TARSHA__', h(tar)).replace('__SCRIPTSHA__', h(files['cl168_cross.py']))
           .replace('__TESTSHA__', h(files['tests/test_cl168_cross.py']))
           .replace('__B64__', base64.b64encode(tar).decode('ascii')))
    with open(os.path.join(HERE, 's_launch.sh'), 'w', encoding='utf-8', newline='\n') as f:
        f.write(out)
    for name in sorted(files):
        print(h(files[name]), name)
    print(h(tar), 'deploy_cl168.tar')


if __name__ == '__main__':
    main()
