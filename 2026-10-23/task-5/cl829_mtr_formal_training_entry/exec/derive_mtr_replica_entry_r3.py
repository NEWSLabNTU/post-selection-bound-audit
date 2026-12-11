"""Derive an additional, recorded checkpoint transport strategy from the unchanged r2 bundle."""

import difflib
import hashlib
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
BASE = HERE / 'entry_r2'
OUTPUT = HERE / 'entry_r3'
BASE_SHA = '87212251ba0ff0d1f0d130d912ff5c7586e592cd7586dc154a44d2899e11fd4a'
PROTOCOL_SHA = 'd1bd99c4a08fb1856fe87b773843551fe3f9c2b3dcaf228a167d1a156c903c9f'


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def once(text, old, new):
    if text.count(old) != 1:
        raise ValueError('Replica derivation anchor is not unique')
    return text.replace(old, new, 1)


def main():
    inventory = (BASE / 'entry_derivation.json').read_bytes()
    protocol = (HERE / 'replica_protocol.py').read_bytes()
    if sha(inventory) != BASE_SHA or sha(protocol) != PROTOCOL_SHA:
        raise ValueError('The r2 package or new protocol source differs')
    originals = json.loads(inventory)
    source = {}
    for item in originals:
        raw = (BASE / item['file']).read_bytes()
        if sha(raw) != item['entry_sha256']:
            raise ValueError('A previously bound r2 module changed')
        source[item['file']] = raw
    old = source['mtr_runtime.py'].decode('utf-8')
    replacement = """    replica = options.get('replica')
    if not isinstance(replica, dict):
        raise ValueError('MTR needs an explicit checkpoint replica strategy')
    mode = replica.get('mode', 'mounted')
    if mode == 'attached_pc_archive':
        import replica_protocol
        replica_protocol.validate(values, options)
    elif mode != 'mounted':
        raise ValueError('Unknown MTR checkpoint replica strategy')
    return options


def verify_model_config"""
    revised = once(old, '    return options\n\n\ndef verify_model_config', replacement)
    revised = once(revised, "    options = ctx.mtr\n    registration = options['registered_identity']",
                   "    options = ctx.mtr\n    if options['replica'].get('mode', 'mounted') == 'attached_pc_archive':\n        import replica_protocol\n        return replica_protocol.publish(checkpoint, ctx, component_digests)\n    registration = options['registered_identity']")
    source['mtr_runtime.py'] = revised.encode('utf-8')
    source['replica_protocol.py'] = protocol
    for name, raw in source.items():
        compile(raw, name, 'exec')
    OUTPUT.mkdir()
    result = []
    original_by_name = {item['file']: item for item in originals}
    for name, raw in sorted(source.items()):
        with (OUTPUT / name).open('xb') as handle:
            handle.write(raw)
        prior = original_by_name.get(name, {})
        result.append({**prior, 'file': name, 'r2_entry_sha256': prior.get('entry_sha256'),
                       'entry_sha256': sha(raw), 'change_from_r2': name in ('mtr_runtime.py', 'replica_protocol.py')})
    with (OUTPUT / 'entry_derivation.json').open('x', encoding='utf-8') as handle:
        json.dump(result, handle, sort_keys=True, indent=2)
        handle.write('\n')
    patch = ''.join(difflib.unified_diff(old.splitlines(keepends=True), revised.splitlines(keepends=True),
                                       fromfile='entry_r2/mtr_runtime.py', tofile='entry_r3/mtr_runtime.py'))
    with (OUTPUT / 'ENTRY_R2_TO_R3.diff').open('x', encoding='utf-8', newline='\n') as handle:
        handle.write(patch)
    receipt = {'base_inventory_sha256': BASE_SHA, 'protocol_source_sha256': PROTOCOL_SHA,
               'module_count': len(result), 'changed_existing_modules': ['mtr_runtime.py'],
               'added_modules': ['replica_protocol.py'], 'inventory_sha256': sha((OUTPUT / 'entry_derivation.json').read_bytes()),
               'diff_sha256': sha((OUTPUT / 'ENTRY_R2_TO_R3.diff').read_bytes()),
               'train_entry_sha256': sha(source['train_entry.py'])}
    with (OUTPUT / 'replica_derivation.json').open('x', encoding='utf-8') as handle:
        json.dump(receipt, handle, sort_keys=True, indent=2)
        handle.write('\n')
    print(json.dumps(receipt, sort_keys=True))


if __name__ == '__main__':
    main()
