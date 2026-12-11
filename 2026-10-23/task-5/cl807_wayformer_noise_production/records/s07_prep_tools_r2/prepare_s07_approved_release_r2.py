"""CL807 seed 07: bind the owner's signature (records/OWNER_SIGNATURE_S07_RELEASE_R2_20261207_1353.txt) to release r2.

Writes, each exclusively, beside r2's staged files in records/s07_production_prep_r2:
- APPROVAL_RECORD_CL807_S07_RELEASE_R2.txt: the owner's message copied byte for byte from the signing archive, the
  sentence the owner asked to add to the approval record, and the bindings (candidate, gate record, signing archive,
  continuation wrapper in the r2 folder, order).
- PRODUCTION_RELEASE_APPROVED_CL807_S07_r2.json: candidate r2 with status, approval_record and
  approval_record_sha256 set and nothing else changed (seed 06's form, records/prepare_s06_record_release.py).
and records/upload_s07_approved_r2_142.batch (two puts into /tmp3/thsxw_wf/cl807/s07_production_prep_r2).
Checks: the entry's own validate_release(execute=True) accepts the approved release and refuses the candidate.
usage: python -I -B prepare_s07_approved_release_r2.py
"""
from hashlib import sha256
import importlib.util
import json
from pathlib import Path
import sys

TASK = Path(__file__).resolve().parents[2]
PREP = TASK / 'records/s07_production_prep_r2'
REMOTE = '/tmp3/thsxw_wf/cl807/s07_production_prep_r2'
CANDIDATE = PREP / 'PRODUCTION_RELEASE_CANDIDATE_CL807_S07_r2.json'
CANDIDATE_SHA = '5569ad7d1aa4566a3ee9523fdeface2364fd87c609158d4c559e462e3e174308'
GATE = TASK / 'GATE_CL807_S07_RELEASE_R2_20261207.md'
GATE_SHA = 'f097bc3e6170a62a5d8d10c722dcb50648548586982ef72f2eac95f5160e9d23'
SIGNATURE = TASK / 'records/OWNER_SIGNATURE_S07_RELEASE_R2_20261207_1353.txt'
ENTRY = PREP / 'run_cl807_production_nas_r4.py'
ENTRY_SHA = '05750714f248d6a2151b5498112c9aae3fe1dd2b6d4df9f141db0ae84d058f0c'
WRAPPER = PREP / 'run_cl807_resume_memory_v5.py'
WRAPPER_SHA = 'b950112a8ddbb647c97f3714f54aa47a6036867a5325f98e6e57bc241ab42408'
APPROVAL = PREP / 'APPROVAL_RECORD_CL807_S07_RELEASE_R2.txt'
APPROVED = PREP / 'PRODUCTION_RELEASE_APPROVED_CL807_S07_r2.json'
BATCH = TASK / 'records/upload_s07_approved_r2_142.batch'
BEGIN = '----- owner\'s message, verbatim -----\n'
END = '----- end of verbatim message -----\n'
ADDED_PREFIX = '批准记录加写一句：'


def digest(path, want=None):
    got = sha256(path.read_bytes()).hexdigest()
    if want is not None and got != want:
        raise SystemExit(f'STOP {path.name} sha256 {got} differs from {want}')
    return got


def write_new(path, text):
    with path.open('x', encoding='utf-8', newline='\n') as f:
        f.write(text)
    return digest(path)


def main():
    sys.stdout.reconfigure(errors='backslashreplace')
    for path in (APPROVAL, APPROVED, BATCH):
        if path.exists():
            raise SystemExit(f'STOP output exists: {path.name}')
    raw = CANDIDATE.read_bytes()
    digest(CANDIDATE, CANDIDATE_SHA)
    digest(GATE, GATE_SHA)
    digest(ENTRY, ENTRY_SHA)
    digest(WRAPPER, WRAPPER_SHA)
    signature_sha = digest(SIGNATURE)
    archive = SIGNATURE.read_text(encoding='utf-8')
    if archive.count(BEGIN) != 1 or archive.count(END) != 1:
        raise SystemExit('STOP signing archive markers differ')
    message = archive.split(BEGIN, 1)[1].split(END, 1)[0]
    lines = message.splitlines()
    if not lines[0].startswith('我签字：CL807 种子 07 生产放行单 r2') or CANDIDATE_SHA not in message or GATE_SHA not in message:
        raise SystemExit('STOP signing archive does not name candidate r2 and the gate record')
    added = [l for l in lines if l.startswith(ADDED_PREFIX)]
    if len(added) != 1:
        raise SystemExit('STOP added sentence not found exactly once')
    added_sentence = added[0][len(ADDED_PREFIX):]

    doc = json.loads(raw)
    if json.dumps(doc, sort_keys=True, indent=2) + '\n' != raw.decode('utf-8'):
        raise SystemExit('STOP candidate bytes are not the canonical form; the approved release would differ beyond its keys')
    if doc['status'] != 'DRAFT_NOT_RELEASED' or doc.get('approval_record') is not None or doc.get('approval_record_sha256') is not None:
        raise SystemExit('STOP candidate is not an unsigned draft')

    approval_text = ''.join([
        'CL807 seed 07 production release r2: approval record.\n',
        'Signed by the owner in session 「CL462 接续」 on 2026-12-07; signing archive ', SIGNATURE.name,
        ' sha256 ', signature_sha, '.\n',
        'Candidate signed: ', REMOTE, '/', CANDIDATE.name, ' sha256 ', CANDIDATE_SHA, '.\n',
        'Basis named by the owner: reviewer (6) gate record ', GATE.name, ' sha256 ', GATE_SHA, '.\n',
        'Approved release built from the candidate with status, approval_record and approval_record_sha256 set: ',
        REMOTE, '/', APPROVED.name, '.\n',
        'Continuation wrapper, as the owner directs (the wrapper in the r2 folder): ', REMOTE, '/', WRAPPER.name,
        ' sha256 ', WRAPPER_SHA, '; entry ', REMOTE, '/', ENTRY.name, ' sha256 ', ENTRY_SHA, '.\n',
        '\n',
        'Sentence the owner added to this approval record (owner\'s words):\n',
        added_sentence, '\n',
        '\n',
        BEGIN, message, END,
    ])
    approval_sha = write_new(APPROVAL, approval_text)

    signed = dict(doc, status='approved', approval_record=REMOTE + '/' + APPROVAL.name, approval_record_sha256=approval_sha)
    changed = sorted(k for k in set(doc) | set(signed) if doc.get(k) != signed.get(k))
    if changed != ['approval_record', 'approval_record_sha256', 'status']:
        raise SystemExit(f'STOP changed keys differ: {changed}')
    approved_sha = write_new(APPROVED, json.dumps(signed, sort_keys=True, indent=2) + '\n')

    spec = importlib.util.spec_from_file_location('s07_entry_r2', ENTRY)
    entry = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(entry)
    entry.validate_release(json.loads(APPROVED.read_bytes()), ENTRY_SHA, execute=True)
    print('VALIDATE approved execute=True PASS')
    try:
        entry.validate_release(doc, ENTRY_SHA, execute=True)
    except ValueError as exc:
        print('VALIDATE candidate execute=True REFUSED', exc)
        if str(exc) != 'separate production approval is required':
            raise SystemExit('STOP candidate refused for another reason')
    else:
        raise SystemExit('STOP candidate accepted for execution')

    batch_sha = write_new(BATCH, ''.join('put "' + p.as_posix() + '" ' + REMOTE + '/' + p.name + '\n' for p in (APPROVAL, APPROVED)))
    print('SIGNATURE_ARCHIVE', SIGNATURE.name, signature_sha)
    print('ADDED_SENTENCE_CHARS', len(added_sentence))
    print('APPROVAL_RECORD', APPROVAL.name, approval_sha)
    print('APPROVED_RELEASE', APPROVED.name, approved_sha, 'changed', changed)
    print('UPLOAD_BATCH', BATCH.name, batch_sha)
    print('PREPARE_APPROVED_RESULT PASS')


if __name__ == '__main__':
    main()
