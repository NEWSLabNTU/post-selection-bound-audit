"""CL v0.88.1 section 1: every bound input re-read in full and its full SHA-256 compared (read only).
Writes evidence/inputs_check.json (only file written).  Exit 0 = all equal; 1 = any mismatch (the task stops).
Covers: the v0.88.1 governing files, the v0.88 files and blocked draft, the old dev-v1 record and its two sources,
v0.88 prompt section 1 (driver, original config, payload manifest, 10 code files, v0.83.4 tools, run and forensics
files, the 156 old evidence files, CL87 attempt_01, the 15-line progress baseline, the 0002 committed identity, the
old 0003 registration)."""
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent          # cl88_1_c2r_tools
T5 = HERE.parent
OUT = HERE / 'evidence' / 'inputs_check.json'


def sha(b):
    return hashlib.sha256(b).hexdigest()


FILES = {
    # v0.88.1 (this round)
    'cl88_1_c2r_tools/APPROVAL_NOTE_CL_v0_88_1.md': '96b4d6fafd1a60431232f62065cb1900c60b499b7df046be25dc0a26d1b5d38a',
    'cl88_1_c2r_tools/RULING_2026-10-30_1519_dev_exception_rebind.md': 'e32b7f16e3bf5bd79170e9076ae9820b694db72f5b83b7fc4400ba5022697ee3',
    'cl88_1_c2r_tools/PROMPT_CL_v0_88_1_c2_recovery_local.md': 'e2c1d50ca51d54cee0c33802b2c100a1fd883451d0903041ed828e72a5c5890a',
    # v0.88 (still in force)
    'cl88_c2r_tools/PROMPT_CL_v0_88_c2_recovery_local.md': '4b5b00ed33873153a54c14dd710be8f23609f3b1259c2a78928b36ca6d5d9aa4',
    'cl88_c2r_tools/RULING_2026-10-30_1451_recovery_scope.md': 'af50be48017feba2e86bcf38c3d9f75a2ef2114a3d5c865d19f334df5e540666',
    'cl88_c2r_tools/APPROVAL_NOTE_CL_v0_88.md': '787106a18777f29c20713c0fbe726bda45b3d1c8479cb7f6c5f2c4cbec47b621',
    # v0.88 blocked draft (read only)
    'cl88_c2r_tools/REPORT.md': '39ab0053341046abb60eb222e3f37e96efd81a2e1500dc0ac87eb0563ba49792',
    'cl88_c2r_tools/config/SERIAL_CONFIG_C2R_v4_1_DRAFT.json': '71ad35172bf79a0ec8cc0ed5c3a8237fff205a0691682a395ba4c0618d43fd0c',
    'cl88_c2r_tools/config/check_c2r_config.py': 'bd1fb0fa173170117686a64c09973560dc48c928dfe0740ed2e804f08cb77fcd',
    'cl88_c2r_tools/evidence/check_c2r_config.json': 'c294b30ec5c3bd9bbcdf4a8c58b356e491becb4da392ac1d339cd21adb041f4a',
    'cl88_c2r_tools/config/build_c2r_config.py': '310fdc5d810ccbc77066e82fcfe0b43159b8c6a69fc56dfd9625c226e06c89a5',
    # old dev-v1 record and its sources (local copies)
    'cl83_driver_v4_1/ruling/RESUME_EXCEPTION_RULING_dev-v1.json': '790968edfb041654115b2aabc2b6454abe0a433ecac21092aa5b7db2ced12d87',
    'cl83_driver_v4_1/APPROVAL_NOTE_CL_v0_83.md': '6e37ea53d586446378b633a08251c3e27aa600d288e5cb510aad7ee1baea87f8',
    'cl83_driver_v4_1/PROMPT_CL_v0_83_driver_v4_1_local.md': 'de68bee7da311f307cc97d652b82852cc0f00fb2e342ef4664e3640a9411c152',
    # v0.88 prompt section 1
    'cl83_driver_v4_1/serial_driver.py': '4ef75682df94664a36b240d25438eba19868f3da462b02ad60da1b2997d4fd70',
    'cl83_driver_v4_1/config/SERIAL_CONFIG_C2_v4_1_DRAFT.json': 'b8515647266b414ea9187e349760f9d7c1661baf90eb123cac81ebe6e58c451f',
    'cl83_driver_v4_1/PAYLOAD_MANIFEST_v4_1_DRAFT.json': '4e340c5c3054299192ab6f12d4dc059add9c1387ae8a56e6f38562283ca6ca79',
    'cl83_4_c2_tools/remote_c2_v4_1.py': 'f5b7dc5f3660a08d0b71839d8bb6fed42387ed2d38b6a00860c14ced719f8b5f',
    'cl83_4_c2_tools/run_c2_v4_1.py': 'fd62e9aba6fd92d8b70eba86043442e02d120fbadf80fcc06c95c72da0208e7c',
    'cl83_4_c2_tools/poll_c2.py': '543a7eb793450c89c6c57826b65354ed21c69e79167597482c7e1d540a6c0d21',
    'cl83_4_c2_tools/REPORT.md': '37d7f214c5b7d99e31be7d002c8bbd27eb14e30e63a9cde2d1d588282896abca',
    'cl83_4_c2_tools/APPROVAL_NOTE_CL_v0_83_4.md': '3d07b2147dceb6acb920419aa48a150896d0bbfec4b52183b70ad9daf4ad69ba',
    'cl83_4_preflight/APPROVAL_NOTE_CL_v0_83_4_preflight.md': '7b684d8cda700d0d7aa7ced223b222e0c6c166d9ba19fec8faa09047df99a94b',
    'cl83_4_stage_c/APPROVAL_NOTE_CL_v0_83_4_stage_C.md': '3ec50e4da6c2292557e0cbbe7ffbb644dc84b83c408add45c3ed8a4fd3f72ae7',
    'cl83_4_stage_c/STAGE_C_RUN_REPORT.md': '6e5210989a692d939cc519d3f822418311fc9e8348d7aa817fdb172f19a50279',
    'cl87_c2_0003_readonly_check/CL87_REPORT.md': '235272e45c57d3c0ff53baa91b6c54188196186f850f0f004aa094e905e44c0d',
    'cl87_c2_0003_readonly_check/evidence/check/attempt_01/stdout.jsonl': '79c378e37487081e9e47f1769d811ad8502110ca7952ace47db1900c4d930f9d',
    'cl87_c2_0003_readonly_check/evidence/decoded_from_attempt_01/BATCH_RECEIPT.json': '9af605d4580b977043d7dc200d2f4f20b50b3c68da20d610a1b36abc128c957f',
    'cl87_c2_0003_readonly_check/evidence/old_evidence/AFTER_SSH.sha256': '584103793af33e5750bbd8aa9a06d3bd6be0bf6b5d4eb439cd1f55197b27c35b',
    'cl75_driver_v4/stage_c/evidence/receipt_reads/progress.jsonl.server': '074964ee202192bac5ab7e54b964793cbbdf4e1b7b2f2b250930880c276f72f0',
}
CL87_ATTEMPT = T5 / 'cl87_c2_0003_readonly_check/evidence/check/attempt_01'
CL87_ATTEMPT_N = 6
PROGRESS_SHA, PROGRESS_SIZE, PROGRESS_LINES = 'c892f9afc9099a1efbe1c1e218d54883a36ecfd09ba6eb677ced3b27a841898c', 17451, 15
B0002 = {'token': '5e3dbde305b14ebca3652c817aadcb1c', 'run_tag': 'run-1793324090858532204', 'status': 'COMMITTED',
         'receipt_path': '/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0002/run-1793324090858532204/BATCH_RECEIPT.json',
         'receipt_sha256': 'c00634d7fbbc63f2f3a421389f4fc10ae40bcb1ab4ad060b985be9d8faa96de2'}
B0003 = {'token': '611e9a08aea748da82d08b5ffd6a941d', 'run_tag': 'run-1793324090858532204', 'status': 'FAILED_HELD_CLOSED',
         'ledger_state': 'CLOSED_RESIDUAL',
         'receipt_path': '/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL75_h5_serial/train-s02-batch-0003/run-1793324090858532204/BATCH_RECEIPT.json',
         'receipt_sha256': '9af605d4580b977043d7dc200d2f4f20b50b3c68da20d610a1b36abc128c957f'}
CLOSE_0003 = {'tree_state_sha256': '9631bc5d3c3a90d87fea1ad34752fee4708d6cc6d5987c1c94a3979df3164ae7',
              'committed_residual_bytes': 25492054016, 'artifact_id': '7556a083028048c9a066986af7d16b82',
              'file_count': 7, 'entry_count': 8}


def main():
    out = {'files': {}, 'problems': []}
    for rel, want in FILES.items():
        p = T5 / rel
        got = sha(p.read_bytes()) if p.is_file() else None
        out['files'][rel] = {'expected': want, 'got': got, 'bytes': p.stat().st_size if p.is_file() else None, 'equal': got == want}
        if got != want:
            out['problems'].append('%s: %s != %s' % (rel, got, want))

    # 10 code files (+ the driver) against the payload manifest; local copies in the CL76 deploy dir
    man = json.loads((T5 / 'cl83_driver_v4_1/PAYLOAD_MANIFEST_v4_1_DRAFT.json').read_bytes())
    dep = T5 / 'cl76_supplement_6_7/deploy/task_CL76_supplement_v1'
    code = {}
    for name, want in sorted(man['code_files'].items()):
        p = T5 / 'cl83_driver_v4_1/serial_driver.py' if name == 'serial_driver.py' else dep / name
        got = sha(p.read_bytes())
        code[name] = {'path': str(p.relative_to(T5)), 'got': got, 'equal': got == want}
        if got != want:
            out['problems'].append('code file %s: %s != %s' % (name, got, want))
    out['code_files'] = code
    out['code_files_count'] = len(code)
    rul = {}
    for rel, want in sorted(man['ruling_files'].items()):
        src = T5 / 'cl83_driver_v4_1' / ('ruling/' + Path(rel).name if rel.endswith('.json') else Path(rel).name)
        got = sha(src.read_bytes())
        rul[rel] = {'source': str(src.relative_to(T5)), 'got': got, 'equal': got == want}
        if got != want:
            out['problems'].append('ruling file %s' % rel)
    out['ruling_files'] = rul

    # 156 old evidence files
    lines = (T5 / 'cl87_c2_0003_readonly_check/evidence/old_evidence/AFTER_SSH.sha256').read_text(encoding='utf-8').splitlines()
    listed = {}
    for line in lines:
        digest, rel = line.split('  ', 1)
        listed[rel] = digest
    bad = [rel for rel, d in listed.items() if not (T5 / rel).is_file() or sha((T5 / rel).read_bytes()) != d]
    present = sorted(p.relative_to(T5).as_posix() for d in ('cl83_2_c2_tools/evidence', 'cl83_3_c2_tools/evidence', 'cl83_4_c2_tools/evidence')
                     for p in (T5 / d).rglob('*') if p.is_file())
    extra, missing = sorted(set(present) - set(listed)), sorted(set(listed) - set(present))
    out['old_evidence'] = {'listed': len(listed), 'present': len(present), 'mismatch': bad, 'extra': extra, 'missing': missing}
    if len(listed) != 156 or bad or extra or missing:
        out['problems'].append('old evidence: listed %d, mismatch %s, extra %s, missing %s' % (len(listed), bad, extra, missing))

    # CL87 attempt_01: the 6 files, each listed with its SHA (stderr.txt is empty)
    att = {p.name: sha(p.read_bytes()) for p in sorted(CL87_ATTEMPT.iterdir()) if p.is_file()}
    out['cl87_attempt_01'] = att
    if len(att) != CL87_ATTEMPT_N or [p.name for p in CL87_ATTEMPT.iterdir() if not p.is_file()]:
        out['problems'].append('CL87 attempt_01 is not exactly 6 files')

    # progress baseline: 13-line local copy + CL87 stdout line_14 / line_15
    rows = [json.loads(l) for l in (CL87_ATTEMPT / 'stdout.jsonl').read_text(encoding='utf-8').splitlines() if l.startswith('{')]
    prog = next(r for r in rows if r.get('item') == 'progress.jsonl')
    base = (T5 / 'cl75_driver_v4/stage_c/evidence/receipt_reads/progress.jsonl.server').read_bytes()
    full = base + (prog['line_14'] + '\n').encode('utf-8') + (prog['line_15'] + '\n').encode('utf-8')
    out['progress_baseline'] = {'sha256': sha(full), 'bytes': len(full), 'lines': full.count(b'\n'),
                                'server_reading': {k: prog.get(k) for k in ('sha256_retrieved', 'size', 'total_lines')}}
    if (sha(full), len(full), full.count(b'\n')) != (PROGRESS_SHA, PROGRESS_SIZE, PROGRESS_LINES) or prog['sha256_retrieved'] != PROGRESS_SHA:
        out['problems'].append('progress baseline differs')
    l14, l15 = json.loads(prog['line_14']), json.loads(prog['line_15'])
    out['progress_line_fields'] = sorted(l15)
    out['progress_has_output_root'] = 'output_root' in l15
    for label, row, want in (('0002', l14, B0002), ('0003', l15, B0003)):
        diff = {k: row.get(k) for k, v in want.items() if row.get(k) != v}
        out['line_%s_vs_registered' % label] = diff or 'equal'
        if diff:
            out['problems'].append('progress line for %s differs: %s' % (label, diff))

    # old 0003 close_held (decoded receipt, CL87)
    rx = json.loads((T5 / 'cl87_c2_0003_readonly_check/evidence/decoded_from_attempt_01/BATCH_RECEIPT.json').read_bytes())
    close = next(s for s in rx['steps'] if s['step'] == 'close_held')['result']
    got = {'tree_state_sha256': close['residual']['tree_state_sha256'], 'committed_residual_bytes': close['committed_residual_bytes'],
           'artifact_id': close['artifact_id'], 'file_count': close['residual']['file_count'], 'entry_count': close['residual']['entry_count']}
    out['old_0003_close_held'] = got
    if got != CLOSE_0003 or rx.get('token') != B0003['token'] or rx.get('status') != B0003['status']:
        out['problems'].append('old 0003 receipt differs from the registration: %s' % got)
    out['ok'] = not out['problems']
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_bytes(json.dumps(out, indent=1, sort_keys=True, ensure_ascii=False).encode('utf-8'))
    print(json.dumps({'ok': out['ok'], 'problems': out['problems']}, ensure_ascii=False))
    return 0 if out['ok'] else 1


if __name__ == '__main__':
    sys.exit(main())
