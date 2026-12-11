# -*- coding: utf-8 -*-
"""CL107: run_formal_v3.py from cl99_formal/run_formal.py (943b-bound delivery, e99be98b) by a fixed list of text edits, each
of which must apply exactly once; writes DIFF_run_formal_v2_to_v3.diff beside it.  The v2 file is read only.  Rerun after
T8_ROOTS_V3.json changes: the roots SHA line is filled from the current table.  usage: python -B make_run_formal_v3.py"""
import difflib
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
T5 = os.path.dirname(HERE)
SRC = os.path.join(T5, 'cl98_server_test_d0_tools', 'cl99_formal', 'run_formal.py')
SRC_SHA = 'e99be98b1b6ebdfdc239c391d49a0f1e21a0f0adb8d217a016e92ad1ecfb2fbb'
OUT = os.path.join(HERE, 'run_formal_v3.py')
ROOTS_V3 = os.path.join(HERE, 'T8_ROOTS_V3.json')


def sha(data):
    return hashlib.sha256(data).hexdigest()


def edits(roots_sha):
    """(old text, new text, reason); every reason is a field or binding the CL107 ruling allows."""
    return [
        ('"""CL v0.99 formal run, the start runner:',
         '"""CL107 formal run v3 (cl99_formal/run_formal.py with the ruled edits of make_run_formal_v3.py; ruling B.2 a), the start runner:',
         'docstring'),
        ("sys.path.insert(0, str(HERE.parent))\n",
         "sys.path.insert(0, str(HERE.parent / 'cl98_server_test_d0_tools'))  # CL107: this copy lives in cl107_formal_v3\n",
         'import path of runner_common_cl98 from the new directory'),
        ("APPROVAL_LINE = '批准 CL v0.99：正式运行等卡脱离启动'",
         "APPROVAL_LINE = '批准 CL107：正式运行 v3 等卡脱离启动'  # CL107: the v2 line must not start v3",
         'run identity: its own approval line'),
        ("EXPECTED_STDIN_SHA = '91fcfb1f49a43fe131254f76ae60b9abf6760385acbde95c712401e3384cfdbd'  # stdin binding for the 2026-11-04 formal application",
         "EXPECTED_STDIN_SHA = 'PENDING'  # CL107: no stdin until T8_ROOTS_V3.json has every root and the signed addendum",
         'derived: stdin SHA'),
        ("    'load_num_workers': 2,              # 2026-11-04: WK r2 selection",
         "    'load_num_workers': 4,              # 2026-11-07 10:16 user: 2 -> 4, measured by the CL107 prerun first",
         'decisions.load_num_workers 2 -> 4'),
        ("ROOTS_REL = T8_REL + '/T8_ROOTS_FINAL.json'\nROOTS_SHA = '8b6c1a8ad9ce68eb6e216540193e2c8782286b1a6facf4fe9f67251c971a0f67'  # T8 delivery, verified 340/340 (tpack_t8r2)",
         "ROOTS_REL = 'cl107_formal_v3/T8_ROOTS_V3.json'  # CL107 ruling B.2 a; T8_ROOTS_FINAL.json stays as it is\nROOTS_SHA = '%s'  # filled by make_run_formal_v3.py from the current table" % roots_sha,
         'roots table path and SHA (ruling B.2 a)'),
        ("'deploy_dir': P + '/code/task_CL99_formal',\n         'write_domain': P + '/runtime/task_CL99_formal',",
         "'deploy_dir': P + '/code/task_CL107_formal_v3',\n         'write_domain': P + '/runtime/task_CL107_formal_v3',",
         'output paths: new deploy dir and write domain'),
        ("EXP_NAME = 'cl99-formal-s20261006'\nRUN_ID = 'formal-s20261006-main'",
         "EXP_NAME = 'cl107-formal-v3-s20261006'  # ruling B.2\nRUN_ID = 'formal-s20261006-v3'",
         'exp_name (ruling) and run identity'),
        ("    static = {'formal_application.json': (json_bytes(application(paths, decisions)), 'frozen/'), 'job_payload.json': (job_bytes, '')}\n",
         "    static = {'formal_application.json': (json_bytes(application(paths, decisions)), 'frozen/'), 'job_payload.json': (job_bytes, '')}\n"
         "    static[ADDENDUM_NAME] = (signed_addendum(roots), 'frozen/')  # CL107 ruling B.2 a: the acceptance basis, written 0444 by the start\n",
         'acceptance basis deployed read-only, path and SHA bound by the roots table'),
        ("def binding_checks(root, doc, decisions):",
         "ADDENDUM_NAME = 'FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md'\n"
         "ADDENDUM_LOCAL = HERE / ADDENDUM_NAME  # the user-signed copy; absent until it is signed\n\n\n"
         "def signed_addendum(roots):\n"
         "    \"\"\"CL107: the signed addendum's bytes; every root's basis must name its deployed path and its SHA, or no payload is made.\"\"\"\n"
         "    data = ADDENDUM_LOCAL.read_bytes()\n"
         "    want = {'path': PATHS['deploy_dir'] + '/frozen/' + ADDENDUM_NAME, 'sha256': C.sha(data)}\n"
         "    bad = [r['root_id'] for r in roots if r.get('basis') != want]\n"
         "    if bad:\n"
         "        raise ValueError('acceptance basis is not the signed addendum %s for %s' % (want, bad))\n"
         "    return data\n\n\n"
         "def binding_checks(root, doc, decisions):",
         'acceptance basis check'),
        ("GATE = C.Gate('formal', APPROVAL_LINE, HERE / 'remote_formal_start.py',",
         "GATE = C.Gate('formal', APPROVAL_LINE, HERE.parent / TOOL_REL / 'remote_formal_start.py',",
         'the v2 remote file, unchanged, from its own directory'),
    ]


def main():
    with open(SRC, 'rb') as fh:
        data = fh.read()
    if sha(data) != SRC_SHA:
        raise SystemExit('run_formal.py SHA %s, expected %s' % (sha(data), SRC_SHA))
    with open(ROOTS_V3, 'rb') as fh:
        roots_sha = sha(fh.read())
    text = data.decode('utf-8')
    for old, new, why in edits(roots_sha):
        n = text.count(old)
        if n != 1:
            raise SystemExit('edit %r applies %d times' % (why, n))
        text = text.replace(old, new)
    out = text.encode('utf-8')
    with open(OUT, 'wb') as fh:
        fh.write(out)
    diff = ''.join(difflib.unified_diff(data.decode('utf-8').splitlines(True), text.splitlines(True), 'cl99_formal/run_formal.py', 'cl107_formal_v3/run_formal_v3.py'))
    with open(os.path.join(HERE, 'DIFF_run_formal_v2_to_v3.diff'), 'wb') as fh:
        fh.write(diff.encode('utf-8'))
    print('run_formal_v3.py', sha(out), 'roots', roots_sha)


if __name__ == '__main__':
    sys.exit(main())
