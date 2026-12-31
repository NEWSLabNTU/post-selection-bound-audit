"""08 development C5 production preparation, inside the authorized 241 process only.
Use the original verified imports. No CLI, approvals, writes, H5 or F3 calls.
All buffers, paths and identities returned here stay in the same custody domain.
"""
import csv
import gzip
import io
from types import SimpleNamespace

import support_08_c5 as support
from software_08 import GATE, canon, digest, h, load, pinned, require

# Common r3 manifest member. Only the provenance reference applies here.
DEV_BINDINGS = '426ff289fa7094ebc193e9f20a1f9eea62a775cc5ffcdb801a84338066bd45ec'


def sources08(s03, dev_bindings):
    """Use the common dev sources of plan v2 §2, not a prior model's A1 or formal."""
    shared = pinned(s03, support.DEV_SOURCE, 'common development inputs')
    files = shared['files']
    require(files['cl149'] == [GATE, '3233149544f42ee7047c720ef71b353b2bee778d127dec928b7281f836de45f8'],
            'production gate')
    prov = pinned(dev_bindings, DEV_BINDINGS, 'development bindings')['provenance']
    return {k:files[k] for k in support.FIVE}, prov


def _rows(raw, pair, kind, gate):
    # Same pre-dictionary checks as 30N03, on the original registration buffers.
    path, version = pair
    require(h(raw) == version, 'registration ' + kind)
    data = gzip.decompress(raw) if path.endswith('.gz') else raw
    reader = csv.DictReader(io.StringIO(data.decode('utf-8-sig' if kind == 'matched' else 'utf-8'),
                                        newline=''))
    names = reader.fieldnames
    required = {'recording_id','vehicle_day'}
    if kind == 'windows':
        required.update(('actual_anchor_timestamp_us','model_timestamps_sha256'))
    require(names and len(names) == len(set(names)) and required <= set(names), 'table header')
    seen = set()
    for row in reader:
        require(None not in row and None not in row.values(), 'table shape')
        rec = row['recording_id']
        vehicle, date = gate.split_vehicle_day(row['vehicle_day'])
        require(all(s and s == s.strip() for s in (rec, vehicle, date)), 'identifier')
        key = rec
        if kind == 'windows':
            anchor = row['actual_anchor_timestamp_us']
            require(anchor.isascii() and anchor.isdecimal(), 'anchor')
            digest(row['model_timestamps_sha256'])
            key = gate.wid_of(row)
        require(key not in seen, 'repeated ' + kind)
        seen.add(key)
        yield row
    require(seen, 'empty ' + kind)


def assemble08(*, s03, dev_bindings, windows_raw, matched_raw, manifest_raw,
               provenance, formal_dir, cache, registered_text, approved_files):
    """After original software identification and scope approval, before any label access.
    provenance is (authenticated path, bytes). formal_dir is the I01 formal index directory.
    approved_files is the five-role mapping adopted for 08 by the original holder.
    The immutable upstream pair is independent of the ledger and of the A1 result.
    """
    from f3_inputs import assemble, gate, canonical_json
    from dev08_entry import metadata_only, scope
    from preconditions import ledger_from

    t = support.TARGET
    support.scope(t)
    require(registered_text == support.TEXT and gate.__file__ == GATE
            and gate.canonical_json is canonical_json, 'original registration and gate')
    files, prov = sources08(s03, dev_bindings)
    require(files == approved_files, '08 common source scope')
    require(h(manifest_raw) == files['scene_manifest'][1], 'development manifest')
    path, provenance_raw = provenance
    require(path == prov['path'] and h(provenance_raw) == prov['sha256'], 'group provenance')

    windows = list(_rows(windows_raw, files['windows'], 'windows', gate))
    matched = {r['recording_id']:r['vehicle_day']
               for r in _rows(matched_raw, files['matched'], 'matched', gate)}
    n, inputs = support.prior08(s03, approved_files=approved_files, windows=windows,
                                matched=matched, gate=gate)
    formal = ledger_from(dict(path=formal_dir, sha256=t['formal_index']), 'formal')
    require(scope(formal) == support.common(t)
            and formal.header['cache_sha256'] == t['cache_index']
            and formal.header['source_header_sha256'] == support.I01['header']
            and formal.header['ledger_jsonl_sha256'] == support.I01['ledger']
            and len(formal.windows) == t['formal_count'], 'I01 formal')
    require(metadata_only(formal, windows, matched, gate, canonical_json) ==
            (n, n, inputs['a1']), 'registered support vs 08 formal')

    # Unmodified 08 assembler independently pins and reads all five production files.
    es, eligibility, asm, wid_map = assemble(formal, cache, inputs, rehearsal_list=False)
    require(len(asm['eval_list']) == len(wid_map) == n
            and asm['identities_sha256'] == inputs['a1'], '08 assembled support')
    a1 = gate.rehearse(es, eligibility, asm)
    require(type(a1['eval_windows']) is int and a1['eval_windows'] == n
            and a1['identities_sha256'] == inputs['a1'], '08 A1')
    del asm

    groups = _groups08(formal, manifest_raw, provenance_raw)
    raw = dict(f3_inputs=canon(inputs)+b'\n', a1=canon(a1)+b'\n', groups=canon(groups)+b'\n',
               scene_manifest=manifest_raw, provenance=provenance_raw)
    original = SimpleNamespace(metadata_only=metadata_only, windows=windows, matched=matched,
                               gate=gate, canonical_json=canonical_json)
    # Existing support.prepare consumes raw + original together with the holder's
    # independent origin pins and the actual request. This call cannot issue them.
    return dict(raw=raw, original=original, registered_count=n,
                identities_sha256=inputs['a1'])


def _groups08(formal, manifest_raw, provenance_raw):
    lookup, scenes, joined = {}, {}, {}
    for r in load(manifest_raw)['scenes']:
        pair = (r['recording_id'], int(r['actual_anchor_timestamp_us']))
        sid = str(r['scenario_id'])
        require(scenes.setdefault(pair,sid)==sid, 'ambiguous scene')
    for row in provenance_raw.splitlines():
        if not row.strip():
            continue
        r = load(row)
        key = str(r['scenario_id']),str(r['center_objects_id'])
        require(lookup.setdefault(key,r['group_name'])==r['group_name'], 'ambiguous group')
    for row in formal.windows:
        key = row['key']
        pair = key['recording_id'],key['anchor_us']
        require(pair in scenes and (scenes[pair],key['center_id']) in lookup, 'coverage')
        joined[row['window_id']] = lookup[scenes[pair],key['center_id']]
    require(len(joined) == len(formal.windows) == len(set(joined.values())), '08 group coverage')
    return joined
