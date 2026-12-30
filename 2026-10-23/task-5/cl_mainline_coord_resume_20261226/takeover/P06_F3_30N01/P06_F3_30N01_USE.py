"""Private 241 in-process 01_s06_f3 operations. No module-level business I/O."""
import json
from pathlib import Path


def send_use(g, event, *, maker, evidence, fetch, approved_gate_ref,
             issue_pin, reviewed_site_body, reviewed_site_pin):
    """Consume the pending use event of this same C9243 generator, once."""
    kind, choice = event
    maker.need(kind == 'use' and choice['primary'] in ('home', 'evo'), 'use event')
    common = maker.checked_module('common', evidence['common'])
    entry = maker.checked_module('entry', evidence['entry'])
    # Software comes from the original cached provider. No separate request or pair.
    join = entry.load_join(fetch)
    q = json.loads(join.source(fetch, 1215))['UNISSUED_TEMPLATE']
    bound = json.loads(join.source(fetch, 1216))
    fixed = bound['fixed']
    maker.need(bound['step'] == '01_s06_f3' and fixed['seed'] == 20261006
               and q['split'] == 'dev' and q['formal'] == fixed['formal'], '06 selection')
    a1 = fixed['full'] + '/A1.primary/A1.json'
    groups = fixed['full'] + '/groups.json'
    maker.need((a1, groups) == (q['a1']['path'], q['groups']['path']), '06 pair')

    def take(name, pin):
        raw = common.read_bytes(name)
        actual = maker.digest(raw)
        maker.need(actual == pin, '06 original')
        return raw, actual

    s03path = q['f3_inputs']['path']
    members = fixed['members']
    maker.need(q['f3_inputs']['sha256'] == members['S03_INPUTS.json'], '06 S03')
    s03, _ = take(s03path, members['S03_INPUTS.json'])
    dev, _ = take(str(Path(s03path).with_name('dev_bindings.json')), members['dev_bindings.json'])
    manifest_path, manifest_pin = json.loads(s03)['files']['scene_manifest']
    prov = json.loads(dev)['provenance']

    # Read the bound INDEX itself. No header, shard, full input loader or H5.
    formal_path = fixed['formal']['path']
    index, index_pin = take(str(Path(formal_path) / 'INDEX.json'), fixed['formal']['sha256'])
    keys = ('recording_id', 'anchor_us', 'center_id')
    windows = [dict(window_id=w['window_id'], key={k:w['key'][k] for k in keys})
               for w in json.loads(index)['windows']]
    del index
    # Same key conversion as cl131.cache_build.read_manifest, on the hashed bytes.
    scene_bytes, scene_pin = take(manifest_path, manifest_pin)
    scenes = {(s['recording_id'], int(s['actual_anchor_timestamp_us'])):
              dict(scenario_id=s['scenario_id']) for s in json.loads(scene_bytes)['scenes']}
    del scene_bytes
    provenance, _ = take(prov['path'], prov['sha256'])
    verified = dict(a1=(a1, common.read_bytes(a1)), groups=(groups, common.read_bytes(groups)),
                    formal=(formal_path, index_pin, windows),
                    manifest=(manifest_path, scene_pin, scenes),
                    provenance=(prov['path'], provenance), s03=s03, dev_bindings=dev)
    return g.send(dict(verified_buffers=verified, approved_gate_ref=approved_gate_ref,
                       issue_pin=issue_pin, reviewed_site_body=reviewed_site_body,
                       reviewed_site_pin=reviewed_site_pin))
