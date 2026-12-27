"""CL1085: write the D2-B reservation (access record entry 91), snapshot, unlock and authority.

Run once on the PC by the coordinator. Refuses if the access record is not the expected
bytes or if any target already exists. Prints every digest it writes.
"""
import datetime
import hashlib
import json
import sys
from pathlib import Path

T5 = Path(r'D:\Codex\2026-10-23\task-5')
HERE = T5 / 'cl1085_wf_d2b_formal_release'
LOG = T5 / 'cl149_seed2_usability_gate' / 'DEV_TRUTH_ACCESS_LOG.md'
LOG_SHA_BEFORE = '7d37f9e9b3d47fe3d852e312192a7fe8ec9c7634ec977b47c129b716ba1da444'
LOG_LEN_BEFORE = 400900
POSTFIT = T5 / 'wayformer_posttraining_ports' / 'policy31' / 'cl1025_postfit'
OUT241 = '/home/thsxw/cl788/wayformer_nuplan_postfit_cl1025'
IN241 = OUT241 + '/cl1085_release_inputs'

CONFIG_SHA = '07c8f1efc6763158d346a9b8f48118c58bc77a23fcbb12f81b0fa8db37d2c594'
HEADER_SHA = 'd6aaa008ed94494d199f7976a18825b2986e6590b538aac9b34567c21efa5568'
EXPECT = {
    POSTFIT / 'FORMAL_CONFIG_CL1083_CANDIDATE.json': CONFIG_SHA,
    POSTFIT / 'DRAFT_RUN_WF_D2B_FORMAL_CL1083.sh': '637e960117bbfad588405b0a231a958c5626209a67db67f0af70817649ff8288',
    POSTFIT / 'run_wf_d2b_claim_once_cl1083.sh': 'ac949d1ebc41725af2e31fc7381866eaaf77157ab72651e8c0ac143b3dfb081d',
    POSTFIT / 'd2_b_entry.py': '332e84f026adcbed278b69094a7de40807a0ad980d7d1e9211bd789734e7df8e',
    POSTFIT / 'd2_dayseries_b.py': '0b72c4173a2474228020a67d6c40d2221bef75eff82b4a0e8d8c7264260d4bf5',
    T5 / 'cl1019_wf31_fit_release' / 'UNLOCK_CL1019_WF31_FIT.json': '6e8d6ff60fbdb458cb90d4ef3136b52aa94908250b216846f27afc43c3450baa',
}
INSTRUCTION = HERE / 'USER_INSTRUCTION_20261213_1255_D2B_RETURNS.md'
SNAP = HERE / 'ACCESS_SNAPSHOT_CL1085_D2B.bin'
UNLOCK = HERE / 'UNLOCK_CL1085_WF_D2B.json'
AUTH = HERE / 'AUTHORITY_CL1085_WF_D2B.json'


def sha(b):
    return hashlib.sha256(b).hexdigest()


def main():
    for p, want in EXPECT.items():
        got = sha(p.read_bytes())
        print('BOUND', p.name, 'expected', want, 'observed', got, 'MATCH' if got == want else 'MISMATCH')
        if got != want:
            return 2
    for p in (SNAP, UNLOCK, AUTH):
        if p.exists():
            print('REFUSE target exists', p)
            return 2
    before = LOG.read_bytes()
    print('LOG before len', len(before), 'expected', LOG_LEN_BEFORE, 'sha', sha(before), 'expected', LOG_SHA_BEFORE)
    if len(before) != LOG_LEN_BEFORE or sha(before) != LOG_SHA_BEFORE or not before.endswith(b'\n'):
        print('REFUSE access record differs from the bytes read at 13:0x')
        return 2
    if b'\xe7\xac\xac 91 \xe6\x9d\xa1' in before:
        print('REFUSE an entry 91 already exists')
        return 2
    unlock_bytes = (T5 / 'cl1019_wf31_fit_release' / 'UNLOCK_CL1019_WF31_FIT.json').read_bytes()
    instr_sha = sha(INSTRUCTION.read_bytes())
    now = datetime.datetime.now().astimezone().isoformat()
    entry = {
        'attempt_rule': 'one launch; a stop with no OPEN_BOUNDARY.json in the output dir did not open the table and may be relaunched only under a new authority written by the coordinator; with OPEN_BOUNDARY.json present, stop and report',
        'claim_wrapper_sha256': EXPECT[POSTFIT / 'run_wf_d2b_claim_once_cl1083.sh'],
        'config_sha256': CONFIG_SHA,
        'entry_sha256': EXPECT[POSTFIT / 'd2_b_entry.py'],
        'event': 'reserved_before_open',
        'f1_output_dir': OUT241 + '/cl1083_formal_day_01_f1',
        'instruction_record_sha256': instr_sha,
        'label_header_sha256': HEADER_SHA,
        'launcher_sha256': EXPECT[POSTFIT / 'DRAFT_RUN_WF_D2B_FORMAL_CL1083.sh'],
        'mode': 'formal',
        'number': 91,
        'output_dir': OUT241 + '/cl1083_formal_day_01',
        'purpose': 'wayformer_nuplan_d2_b',
        'reader_sha256': EXPECT[POSTFIT / 'd2_dayseries_b.py'],
        'server': '241 CPU only',
        'split': 'dev',
        'task': 'CL1085 Wayformer nuPlan D2-B formal read; opens the assembled dev label table once (valid only when the owner forwards RELEASE_CL1085_WF_D2B_FORMAL.md)',
        'timestamp': now,
        'unlock_sha256': sha(unlock_bytes),
    }
    record = json.dumps(entry, sort_keys=True, ensure_ascii=False).encode('utf-8')
    head = '\n## 第 91 条（CL1085，wayformer_nuplan_d2_b）\n'.encode('utf-8')
    add = head + record + b'\n'
    with LOG.open('ab') as f:
        f.write(add)
    after = LOG.read_bytes()
    if after[:len(before)] != before or after[len(before):] != add:
        print('STOP append did not land as written')
        return 3
    off = len(before) + len(head)
    if after[off:off + len(record)] != record:
        print('STOP record offset wrong')
        return 3
    SNAP.write_bytes(after)
    UNLOCK.write_bytes(unlock_bytes)
    authority = {
        'access_snapshot_bytes': len(after),
        'access_snapshot_sha256': sha(after),
        'approved': True,
        'attempt': 1,
        'config_sha256': CONFIG_SHA,
        'instruction_record_sha256': instr_sha,
        'label_header_sha256': HEADER_SHA,
        'launcher_sha256': EXPECT[POSTFIT / 'DRAFT_RUN_WF_D2B_FORMAL_CL1083.sh'],
        'note': 'CL1085 D2-B authority, written by coordinator 科研（8）; it takes effect only when the owner forwards RELEASE_CL1085_WF_D2B_FORMAL.md, and forwarding that release counts as his signature',
        'output_dir': OUT241 + '/cl1083_formal_day_01',
        'reservation': {'byte_count': len(record), 'byte_offset': off, 'record_sha256': sha(record)},
        'reservation_number': 91,
        'stage': 'wayformer_d2_b',
        'unlock': IN241 + '/UNLOCK_CL1085_WF_D2B.json',
        'unlock_sha256': sha(unlock_bytes),
    }
    AUTH.write_bytes((json.dumps(authority, sort_keys=True, ensure_ascii=False) + '\n').encode('utf-8'))
    print('ENTRY timestamp', now)
    print('LOG after len', len(after), 'sha', sha(after), 'prefix_unchanged True')
    print('RESERVATION offset', off, 'count', len(record), 'sha', sha(record))
    for p in (SNAP, UNLOCK, AUTH, INSTRUCTION):
        print('WROTE' if p != INSTRUCTION else 'BOUND', p.name, len(p.read_bytes()), sha(p.read_bytes()))
    # the entry's own formal-branch arithmetic, replayed on the files just written
    a = json.loads(AUTH.read_bytes())
    with SNAP.open('rb') as f:
        f.seek(a['reservation']['byte_offset'])
        b = f.read(a['reservation']['byte_count'])
    ok = (sha(SNAP.read_bytes()) == a['access_snapshot_sha256'] and sha(UNLOCK.read_bytes()) == a['unlock_sha256']
          and sha(b) == a['reservation']['record_sha256'] and 0 < a['reservation']['byte_count'] <= 65536
          and a['stage'] == 'wayformer_d2_b' and a['approved'] is True and a['config_sha256'] == CONFIG_SHA
          and a['label_header_sha256'] == json.loads((POSTFIT / 'FORMAL_CONFIG_CL1083_CANDIDATE.json').read_bytes())['files']['label/HEADER.json'])
    print('REPLAY of d2_b_entry.py lines 111-123 on these files:', 'PASS' if ok else 'FAIL')
    return 0 if ok else 4


if __name__ == '__main__':
    sys.exit(main())
