"""The properties of release CL1058: F-1 (section 3 item 3) and Z-1 to Z-3 (section 4 item 1).  Each returns the list of violations; empty = holds."""
import check_props as C

OWN = {'seed', 'landing', 'landing_manifest_sha256', 'checkpoint', 'checkpoint_sha256', 'config', 'config_sha256', 'output', 'ledger', 'ledger_seal_sha256', 'zero_gates'}


def f1(start_step, let_go, chain, release_sha256):
    """The release file went back after the start step had ended "stopped", and the chain then ran each rest once with the launched release."""
    bad = []
    end = next((e for e in start_step if e['kind'] == 'end'), None)
    moved = [e for e in let_go if e['kind'] == 'moved_back']
    if len(moved) != 1:
        bad.append('the release file went back %d times' % len(moved))
    if end is None or end['status'] != 'stopped' or any(e['time'] < end['time'] for e in moved):
        bad.append('the release file went back although the start step had not ended "stopped"')
    return bad + C.m2(chain, release_sha256)


def z1(new, old, new_allocator, old_allocator, threshold):
    """new: the release of a seed from its ledger.  old: seed 06's released later release (its first segment is the ledger).
    threshold: dict(peak_reserved_bytes, context_mib, margin_mib) of the new seed."""
    bad = []
    if new['code_manifest_sha256'] != old['code_manifest_sha256']:
        bad.append('another code manifest')
    if len(new['segments']) != len(old['segments']) - 1:
        return bad + ['%d segments' % len(new['segments'])]
    for n, (a, b) in enumerate(zip(new['segments'], old['segments'][1:])):
        b = dict(b)
        if 'zero_gates_seal_sha256' in b:           # the zero gates are segment 1 there and segment 0 here
            b['zero_gates_seal_sha256'] = b['zero_gates_seal_sha256'].replace('SEGMENT_1', 'SEGMENT_0')
        if set(a) != set(b) or any(a[k] != b[k] for k in set(a) - OWN):
            bad.append('segment %d: order or shared parameters differ' % n)
        if any(a[k] == b[k] for k in ('seed', 'landing_manifest_sha256', 'checkpoint_sha256', 'config_sha256')):
            bad.append('segment %d: not the seed\'s own checkpoint, config and manifest' % n)
        tag = ['s%02d_' % (x['seed'] % 100) for x in (a, b)]
        if any(a[k].replace(tag[0], '') != b[k].replace(tag[1], '') or tag[0] not in a[k] for k in ('output', 'ledger', 'zero_gates') if k in a):
            bad.append('segment %d: folders not named as seed 06\'s' % n)
    t = threshold
    if new['card'] != dict(rule=old['card']['rule'], min_free_mib=(-(-t['peak_reserved_bytes'] // 2 ** 20) + t['context_mib'] + t['margin_mib'] + 15) // 16 * 16):
        bad.append('the threshold does not follow the rule')
    if not new_allocator or new_allocator != old_allocator:
        bad.append('another allocator setting')
    return bad


def z2(release, main_exit, ledger_seal_now, ledger_head):
    """Every segment names the ledger seal the main step recorded, the folder still has that seal, and the ledger is this seed's."""
    folder = release['segments'][0]['ledger']
    want = main_exit['seals'].get(folder)
    bad = []
    if main_exit['status'] != 'completed' or want is None or {p['ledger_seal_sha256'] for p in release['segments']} != {want} or {p['ledger'] for p in release['segments']} != {folder}:
        bad.append('the release does not name the ledger the main step sealed')
    if ledger_seal_now != want:
        bad.append('the ledger folder has another seal')
    if ledger_head['seed'] != release['seed']:
        bad.append('the ledger is of another seed')
    return bad


def z3(runs):
    """No segment of any seed ran twice, and no two programs of ours overlapped."""
    names = [r['name'] for r in runs]
    return ['%s ran %d times' % (n, names.count(n)) for n in sorted(set(names)) if names.count(n) > 1] + C.m3(runs)
