"""PC only. Research 11 acting as the HP07-a05 acceptance side (owner ruling 2026-12-19, question 3).
Build the one a05 dispatch. Method = research 10's a04/dispatch29.py, applied a04 -> a05. No HP data.
Run from T5:
  python -I -B cl1329_keyan11/hp07/a05/accept/dispatch05.py <review05.txt sha256> <install record> <first precheck record>
"""
from pathlib import Path
import sys, hashlib, json, base64, time

D = Path('cl1329_keyan11/hp07/a05/accept')
R = Path('cl1329_keyan11/hp07/a05/origin')
A = Path('cl131_post_seed2_tools/phase_b/ssh_log')


def sha(b): return hashlib.sha256(b).hexdigest()
def wire(o): return json.dumps(o, sort_keys=True, separators=(',', ':'), allow_nan=False).encode('ascii')


def need(x):
    if not x:
        raise RuntimeError('retain records')


def read(n):
    p = A / (str(n) + '_10.4.42.241')
    a = (p / 'stdout.txt').read_bytes()
    m = json.loads((p / 'meta.json').read_bytes())
    need(m['host'] == '10.4.42.241' and m['rc'] == 0 and m['stdout_sha256'] == sha(a))
    return a


def build():
    review, install, precheck = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    b = {k: (D / k).read_bytes() for k in ('schedule29.py', 'parent29.py', 'receive29.py')}
    b.update({k: (R / k).read_bytes() for k in ('origin29.py', 'inputs29.py', 'holder29.json', 'offer29.json', 'device29_r2.json',
                                               'inputs_evidence29_r2.json', 'environment29_r2.json')})
    b.update({'FILES.tsv': (D / 'hp29/FILES.tsv').read_bytes(), 'a01': read(9715), 'a02': read(9820)})
    pins = {'FILES.tsv': '8e134597f23bb414c95318a0dc54c3932a84fea16a5e46d0d5303db1fc886f32',
            'parent29.py': 'cbc7ff44a287f728b0a62d966555d6ceb243d0559073d1bdc31992ffef47a7bf',
            'schedule29.py': '2160cdc11329c8f826d1d5785b1681b20cff485f18e16ceea515c4227c1a528a',
            'receive29.py': '5c93cef48ccc416bb4791362d2bf24a227c46e4ba709403be0a97e333c225483',
            'holder29.json': '8683a90767152f58ade7b97d4b146f31d0eebfdd4c9bda2e5e71e93d11800955',
            'origin29.py': '74998817814d72b5c151ed1d1bd0daaf0e9a48c1b12869496f0db9d2ced9ade0',
            'inputs29.py': 'f02ffc559cf27346d9359aec8181275f0e988889c08fd31bbee7d2d1111ef224'}
    for k, v in pins.items():
        need(sha(b[k]) == v)
    h = json.loads(b['holder29.json'])
    o = json.loads(b['offer29.json'])
    need(sha(b['offer29.json']) == h['offer'] and [sha(b[n]) for n in ('a01', 'a02')] == o['k6_originals'])
    need(h['known_reported_source_conflicts'] == 0 and o['admin9833'] == sha(read(9833)))
    for k, n in zip(('device', 'environment', 'inputs'), ('device29', 'environment29', 'inputs_evidence29')):
        row = b[n + '_r2.json']
        need(sha(row) == h['common'][k] and json.loads(row)['ruling'] == o['ruling'])
    need(sha(read(9834)) == json.loads(b['device29_r2.json'])['admin9834'])
    v = sha((D / 'review05.txt').read_bytes())
    need(v == review)
    b['OWNER.txt'] = (D / 'OWNER.txt').read_bytes()
    need(sha(b['OWNER.txt']) == h['successor_approval'] == '0b4e0e47b8ce3954847cb97e57fbfb92e7c5b9c9f8ff861f400090dc8c91f27c')
    need(sha(read(9877)) == h['predecessor_failure'] == '48e9c9dd5a3e1262e946032c7b5283ad29d4c4cf2d728f5bfe7a34dd987769e6')
    chain = (R / 'lock_chain05.json').read_bytes()
    need(sha(chain) == h['prior_lock_chain'] == 'dbb78b93d4773cbc2d1b0b11ce9b0fe463d73fab92bcf51240354fd679be34af')
    prior = json.loads(chain)
    need(prior['approval'] == sha(b['OWNER.txt']) and prior['terms'] == sha((D / 'TERMS_A05.txt').read_bytes()) == h['successor_terms'])
    need(all(sha(read(int(n))) == x for n, x in prior['prior_receipts'].items()))
    need(prior['prior']['HP07-a04']['counts'] == json.loads(read(9877))['counts'])
    need(sha(read(9840)) == 'b8db54d437ef4e79db9d78c86e878a411e8bb19313313b2cd6f901b5f76e9ed8')
    need(b'guest hello ack ok' in read(9841))
    installed = read(install)
    need(installed.splitlines()[0].decode().endswith(pins['FILES.tsv']) and installed.splitlines()[1:] == b['FILES.tsv'].splitlines())
    need(sha((D / 'one29.src').read_bytes()) == '361d1cf144a9fc393da3a708f324ce3f3578d6f4fd134eea3330923e4b0d82d3')
    need(sha(Path('cl_mainline_next_keyan11_k6_20261219/NEXT_KEYAN11_K6_MTR_HP07_20261219_r2.md').read_bytes()) == o['ruling'])
    b['clearance'] = (D / 'PRIORITY.txt').read_bytes()
    need(sha(b['clearance']) == prior['priority'])
    need(prior['limits'] == dict(H_already_each=3, H_this_run_each=1, H_total_each=4, weights_already_each=0, weights_total_each=1))
    hand = sha(Path('cl1329_keyan10/HP07_A04_FAILED_HANDBACK29.md').read_bytes())
    need(hand == 'b3ff53f3af27b24166812ebafb216ca5c2410538208f50e258fb705a18d4c614')
    pre = read(precheck)
    need(b"'k6': 0" in pre and b'disk ' in pre)
    t = time.time_ns()
    flags = ('mtr06_resource_clear gpu0_released complete_lifetime available_inodes descriptor_capacity private_output original_identity '
             'trusted_imports isolation_ready readonly_sharing weights_deferred external_custody effective_limits peak_bounds_supported '
             'no_unresolved_attempt').split()
    d = dict(clearance=sha(b['clearance']), handback=hand, clearance_from=t - 60 * 10**9, clearance_by=t + 1800 * 10**9, precheck=sha(pre),
             predecessor_reconciled=sha(read(9878)), successor=h['successor_approval'], failure=h['predecessor_failure'], prior_chain=sha(chain),
             predecessor_outer=sha(read(9876)), predecessor_guest=sha(read(9877)), empty_handshake=sha(read(9841)), authority=o['authority'],
             admit='HP07-a05', run='HP07-a05', holder=h['holder'], boot=o['boot'],
             valid_from=t - 60 * 10**9, issue_by=t + 1800 * 10**9, valid_until=t + 74 * 3600 * 10**9, ruling=o['ruling'],
             runtime=h['common']['environment'], domain=sha(installed), source_conflicts=h['known_reported_source_conflicts'],
             controls=dict.fromkeys(flags, True),
             evidence=dict(technical_review=v, origin_admission=pins['holder29.json'], original_domain=json.loads(b['inputs_evidence29_r2.json'])['bound']),
             disk_extra=dict(shared_and_placement=2**40, receipts_and_admin=2**30), disk_remaining=dict(project_after_all_costs=104 * 2**30),
             scope='Research 11 carries acceptance, origin and reconciliation for HP07-a05 on 241 under the owner ruling in successor, one session, '
                   'not independent ones. No Q6. Conditional on both live checks, original isolation, terminal handback, restricted output and '
                   'existing per-source verification.',
             schedule='Owner priority over unstarted work (K6 a03 waits). One HP assignment. 72h plus 1h entry from server admission. Exclude all new '
                      'K6, WF, MTR and other competing project production until actual handback on close or failure. No external GPU booking. '
                      'No preemption.',
             assessment='108 GiB job allocation incl 8 GiB including 72 MiB OpenBLAS stacks added to 30 GiB operating budget, another 4 GiB shared '
                        'growth apart from current use. 27 GiB GPU net incl reserve. Private project net disk capped 104 GiB (projection save at most '
                        '96 GiB) after 1 TiB shared reserve, 1 GiB metadata and exclusive slot fragment. Endpoint, namespace, process and runtime '
                        'checks remain mandatory. Budgets, not measured peaks.',
             findings='MTR science pending. Matched device, driver, separate authorized inputs, no known reported source conflicts or linked fault, '
                      'original HP runtime with one named cache folder variable. Kernel fault history unavailable. No assertion of zero Xid. '
                      'Recheck actual loads.')
    b['decision.json'] = wire(d)
    b['files.json'] = wire({k: sha(x) for k, x in b.items()})
    return b


if __name__ == '__main__':
    b = build()
    for k in ('decision.json', 'files.json'):
        with (D / k).open('xb') as f:
            f.write(b[k])
    src = (D / 'one29.src').read_text(encoding='utf-8')
    for name, value in [('FILES', sha(b['files.json'])), ('PARENT', sha(b['parent29.py'])),
                        ('DATA', base64.b64encode(wire({k: base64.b64encode(x).decode() for k, x in b.items()})).decode())]:
        need('@' + name + '@' in src)
        src = src.replace('@' + name + '@', value)
    with (D / 'one29.sh').open('xb') as f:
        f.write(src.encode())
    print('HP07', sha(b['decision.json']), sha(b['files.json']), sha(src.encode()))
