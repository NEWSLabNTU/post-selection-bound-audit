"""Assemble the 142 deployment tree for the nuPlan throughput measurement, its manifest, a deterministic tar and
the base32 deploy script; also a local rehearsal tree (deploy tree + the cl649 motion_utils.py that C05's synthetic
stand-in loads).  Sources are copied byte for byte; every file is listed with its source and SHA-256.

Uppercase base32 is used because the ssh142 wrapper refuses lowercase words such as `su` anywhere in the script
text, which a base64 stream can contain between '+' or '/' characters.
"""
import base64
import hashlib
import io
import json
import shutil
import sys
import tarfile
from pathlib import Path

T5 = Path(r'D:\Codex\2026-10-23\task-5')
HERE = Path(__file__).resolve().parents[1]
DERIVED = HERE / 'derived_r3'
LFE = T5 / 'cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry'
REMOTE_ROOT = '/tmp3/thsxw_mtr_formal/throughput06_20261206'

FILES = [  # (path inside tree, source)
    ('label_free_entry/work/entry.py', LFE / 'work/entry.py'),
    ('label_free_entry/work/mtr_adapter.py', LFE / 'work/mtr_adapter.py'),
    ('label_free_entry/work/editor.py', LFE / 'work/editor.py'),
    ('label_free_entry/throughput/entry_tp.py', DERIVED / 'entry_tp.py'),
    ('label_free_entry/throughput/mtr_adapter_tp.py', DERIVED / 'mtr_adapter_tp.py'),
    ('label_free_entry/throughput/noise_tp.py', DERIVED / 'noise_tp.py'),
    ('label_free_entry/throughput/formal_model_tp.py', DERIVED / 'formal_model_tp.py'),
    ('label_free_entry/throughput/readback_tp.py', DERIVED / 'readback_tp.py'),
    ('label_free_entry/throughput/dry_tp.py', DERIVED / 'dry_tp.py'),
    ('cl722_mtr_trial_dispatch/trial_eval.py', T5 / 'cl722_mtr_trial_dispatch/trial_eval.py'),
    ('cl722_mtr_trial_dispatch/trial_stats.py', T5 / 'cl722_mtr_trial_dispatch/trial_stats.py'),
    ('input/INPUT.json', LFE / 'real_window/mtr_source_readback/raw_run_01/input/INPUT.json'),
    ('input/history.npz', LFE / 'real_window/mtr_source_readback/raw_run_01/input/history.npz'),
    ('plan/PLAN_TP_REAL.json', DERIVED / 'PLAN_TP_REAL.json'),
]
CL131 = T5 / 'cl131_post_seed2_tools/tools/cl131'
FILES += [('cl131_post_seed2_tools/tools/cl131/' + p.name, p) for p in sorted(CL131.glob('*.py'))]
REHEARSAL_EXTRA = [
    ('cl649_three_model_tech_survey/repos/UniTraj/unitraj/models/mtr/motion_utils.py',
     T5 / 'cl649_three_model_tech_survey/repos/UniTraj/unitraj/models/mtr/motion_utils.py'),
    ('plan/PLAN_TP_REHEARSAL_R1.json', DERIVED / 'PLAN_TP_REHEARSAL_R1.json'),
    ('plan/PLAN_TP_REHEARSAL_R2.json', DERIVED / 'PLAN_TP_REHEARSAL_R2.json'),
]


def sha(data):
    return hashlib.sha256(data).hexdigest()


def write_tree(dest, items):
    if dest.exists():
        raise SystemExit('refusing to overwrite %s' % dest)
    rows = []
    for rel, src in items:
        data = src.read_bytes()
        out = dest / rel
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_bytes(data)
        rows.append({'path': rel, 'sha256': sha(data), 'bytes': len(data), 'source': str(src)})
    manifest = ''.join('%s  %s\n' % (r['sha256'], r['path']) for r in sorted(rows, key=lambda r: r['path']))
    (dest / 'MANIFEST.sha256').write_bytes(manifest.encode('ascii'))
    return rows


def det_tar(tree):
    buf = io.BytesIO()
    with tarfile.open(fileobj=buf, mode='w', format=tarfile.USTAR_FORMAT) as tar:
        paths = sorted(p for p in tree.rglob('*'))
        for p in paths:
            rel = p.relative_to(tree).as_posix()
            info = tarfile.TarInfo(rel)
            info.mtime, info.uid, info.gid, info.uname, info.gname = 0, 0, 0, '', ''
            if p.is_dir():
                info.type, info.mode = tarfile.DIRTYPE, 0o755
                tar.addfile(info)
            else:
                data = p.read_bytes()
                info.size, info.mode = len(data), 0o644
                tar.addfile(info, io.BytesIO(data))
    return buf.getvalue()


def main(tag):
    deploy = HERE / ('deploy_' + tag)
    rows = write_tree(deploy / 'tree', FILES)
    tar_bytes = det_tar(deploy / 'tree')
    (deploy / 'tree.tar').write_bytes(tar_bytes)
    tar_sha = sha(tar_bytes)
    b32 = base64.b32encode(tar_bytes).decode('ascii')
    lines = '\n'.join(b32[i:i + 76] for i in range(0, len(b32), 76))
    script = '\n'.join([
        'nvidia-smi',
        'set -eu',
        'R=%s' % REMOTE_ROOT,
        'df -B1 /tmp3',
        'AVAIL=$(df -B1 --output=avail /tmp3 | tail -1)',
        'test "$AVAIL" -ge 53687091200',
        'test ! -e "$R/tree_' + tag + '"',
        'mkdir -p "$R"',
        'chmod 700 "$R"',
        'cd "$R"',
        "base32 -d > tree_" + tag + ".tar <<'B32END'",
        lines,
        'B32END',
        'echo "%s  tree_%s.tar" | sha256sum -c -' % (tar_sha, tag),
        'mkdir tree_' + tag,
        'tar -xf tree_' + tag + '.tar -C tree_' + tag,
        'cd tree_' + tag,
        'sha256sum -c MANIFEST.sha256',
        'find . -type f | wc -l',
        'echo DEPLOY_DONE',
        '',
    ])
    (DERIVED / ('deploy_tp_' + tag + '.sh')).write_bytes(script.encode('ascii'))
    rehearsal = HERE / ('rehearsal_' + tag)
    write_tree(rehearsal / 'tree', FILES + REHEARSAL_EXTRA)
    record = {'files': rows, 'tar_sha256': tar_sha, 'tar_bytes': len(tar_bytes), 'b32_chars': len(b32),
              'deploy_script_sha256': sha(script.encode('ascii')), 'remote_root': REMOTE_ROOT,
              'rehearsal_extra': [{'path': r, 'source': str(s), 'sha256': sha(s.read_bytes())} for r, s in REHEARSAL_EXTRA]}
    (HERE / 'records' / ('PACKAGE_' + tag + '.json')).write_text(json.dumps(record, indent=1), encoding='utf-8')
    for r in rows:
        print('%s %s %d %s' % (r['sha256'], r['path'], r['bytes'], r['source']))
    print('TAR sha256=%s bytes=%d b32_chars=%d' % (tar_sha, len(tar_bytes), len(b32)))
    print('DEPLOY_SCRIPT sha256=%s' % record['deploy_script_sha256'])
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1]))
