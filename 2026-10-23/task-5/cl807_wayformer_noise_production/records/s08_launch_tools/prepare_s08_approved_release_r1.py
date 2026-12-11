"""CL807 seed 08: bind the owner's signature (records/OWNER_SIGNATURE_S08_RELEASE_R1_20261207_2128.txt) to release r1.

Seed 07's tool (records/s07_prep_tools_r2/prepare_s07_approved_release_r2.py, 23c531ee) with seed 08's names and the
owner's 08 message form: the message names the candidate by file name and the prefix 5d2771ac, and the text to add
is the line that follows the line ending in "批准记录加写：".
Writes, each exclusively, beside r1's staged files in records/s08_production_prep_r1:
- APPROVAL_RECORD_CL807_S08_RELEASE_R1.txt: the owner's message copied byte for byte from the signing archive, the
  text the owner asked to add to the approval record, and the bindings (candidate, gate record, signing archive,
  continuation wrapper in the s08_production_prep_r1 folder, entry).
- PRODUCTION_RELEASE_APPROVED_CL807_S08_r1.json: candidate r1 with status, approval_record and
  approval_record_sha256 set and nothing else changed.
and records/upload_s08_approved_r1_142.batch (two puts into /tmp3/thsxw_wf/cl807/s08_production_prep_r1).
Checks: the entry's own validate_release(execute=True) accepts the approved release and refuses the candidate.
usage: python -I -B prepare_s08_approved_release_r1.py
"""
from hashlib import sha256
import importlib.util
import json
from pathlib import Path
import sys

TASK = Path(__file__).resolve().parents[2]
PREP = TASK / 'records/s08_production_prep_r1'
REMOTE = '/tmp3/thsxw_wf/cl807/s08_production_prep_r1'
CANDIDATE = PREP / 'PRODUCTION_RELEASE_CANDIDATE_CL807_S08_r1.json'
CANDIDATE_SHA = '5d2771acc39cb069fc12be0439a6155965069c257fda01a4addcbc45226bad84'
GATE = TASK / 'GATE_CL807_S08_STEP6_RELEASE_R1_20261207.md'
GATE_SHA = '2f09aad60d7c44f9a943733c69c9c836c2c28b4aea948f46f8e72e5f85b97540'
SIGNATURE = TASK / 'records/OWNER_SIGNATURE_S08_RELEASE_R1_20261207_2128.txt'
SIGNATURE_SHA = 'b45015c1fdc6f99ea7da1f1275835b2fd649402c1ac366a2b03b3795228bac51'
ENTRY = PREP / 'run_cl807_production_nas_r4.py'
ENTRY_SHA = '5bfba2c2e961f794bff8d90d86496081f15468511c5feefac5d325a8012244ab'
WRAPPER = PREP / 'run_cl807_resume_memory_v5.py'
WRAPPER_SHA = 'b596d01ac9a36bc6390b39f61ec4fbb86d241060f9a09adfb35362b1d8c9d489'
APPROVAL = PREP / 'APPROVAL_RECORD_CL807_S08_RELEASE_R1.txt'
APPROVED = PREP / 'PRODUCTION_RELEASE_APPROVED_CL807_S08_r1.json'
BATCH = TASK / 'records/upload_s08_approved_r1_142.batch'
BEGIN = '----- owner\'s message, verbatim -----\n'
END = '----- end of verbatim message -----\n'
ADD_MARK = '批准记录加写：'
ADDED_START = '11:03 第 4 条延伸到 08：'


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
    digest(SIGNATURE, SIGNATURE_SHA)
    digest(ENTRY, ENTRY_SHA)
    digest(WRAPPER, WRAPPER_SHA)
    archive = SIGNATURE.read_text(encoding='utf-8')
    if archive.count(BEGIN) != 1 or archive.count(END) != 1:
        raise SystemExit('STOP signing archive markers differ')
    message = archive.split(BEGIN, 1)[1].split(END, 1)[0]
    lines = message.splitlines()
    if (not lines[0].startswith('负责人签 CL807 08 生产放行单 r1') or CANDIDATE.name not in lines[0]
            or CANDIDATE_SHA[:8] not in lines[0] or GATE.name not in lines[0] or GATE_SHA not in lines[0]):
        raise SystemExit('STOP signing archive does not name candidate r1 and the gate record')
    marks = [i for i, l in enumerate(lines) if l.endswith(ADD_MARK)]
    if len(marks) != 1 or marks[0] + 1 >= len(lines):
        raise SystemExit('STOP added-text marker not found exactly once with a following line')
    added = lines[marks[0] + 1]
    if not added.startswith(ADDED_START) or WRAPPER_SHA[:8] not in added or 's08_production_prep_r1' not in added:
        raise SystemExit('STOP added text does not extend ruling 4 to 08 with the s08 wrapper')
    print('ADDED_TEXT_LINE', marks[0] + 2, 'of', len(lines), 'chars', len(added))

    doc = json.loads(raw)
    if json.dumps(doc, sort_keys=True, indent=2) + '\n' != raw.decode('utf-8'):
        raise SystemExit('STOP candidate bytes are not the canonical form; the approved release would differ beyond its keys')
    if doc['status'] != 'DRAFT_NOT_RELEASED' or doc.get('approval_record') is not None or doc.get('approval_record_sha256') is not None:
        raise SystemExit('STOP candidate is not an unsigned draft')

    approval_text = ''.join([
        'CL807 seed 08 production release r1: approval record.\n',
        'Signed by the owner in session 「CL462 接续」 on 2026-12-07; signing archive ', SIGNATURE.name,
        ' sha256 ', SIGNATURE_SHA, '.\n',
        'Candidate signed: ', REMOTE, '/', CANDIDATE.name, ' sha256 ', CANDIDATE_SHA,
        ' (the owner\'s message names it by file name and the prefix ', CANDIDATE_SHA[:8], ').\n',
        'Basis named by the owner: reviewer (6) gate record ', GATE.name, ' sha256 ', GATE_SHA, '.\n',
        'Approved release built from the candidate with status, approval_record and approval_record_sha256 set: ',
        REMOTE, '/', APPROVED.name, '.\n',
        'Continuation wrapper, as the owner directs (the wrapper in the s08_production_prep_r1 folder): ', REMOTE, '/',
        WRAPPER.name, ' sha256 ', WRAPPER_SHA, '; entry ', REMOTE, '/', ENTRY.name, ' sha256 ', ENTRY_SHA, '.\n',
        '\n',
        'Text the owner added to this approval record (owner\'s words):\n',
        added, '\n',
        '\n',
        BEGIN, message, END,
    ])
    approval_sha = write_new(APPROVAL, approval_text)

    signed = dict(doc, status='approved', approval_record=REMOTE + '/' + APPROVAL.name, approval_record_sha256=approval_sha)
    changed = sorted(k for k in set(doc) | set(signed) if doc.get(k) != signed.get(k))
    if changed != ['approval_record', 'approval_record_sha256', 'status']:
        raise SystemExit(f'STOP changed keys differ: {changed}')
    approved_sha = write_new(APPROVED, json.dumps(signed, sort_keys=True, indent=2) + '\n')

    spec = importlib.util.spec_from_file_location('s08_entry_r1', ENTRY)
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
    print('SIGNATURE_ARCHIVE', SIGNATURE.name, SIGNATURE_SHA)
    print('APPROVAL_RECORD', APPROVAL.name, approval_sha)
    print('APPROVED_RELEASE', APPROVED.name, approved_sha, 'changed', changed)
    print('UPLOAD_BATCH', BATCH.name, batch_sha)
    print('PREPARE_APPROVED_RESULT PASS')


if __name__ == '__main__':
    main()
