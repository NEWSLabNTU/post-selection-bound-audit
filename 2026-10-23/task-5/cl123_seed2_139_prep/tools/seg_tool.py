"""CL117 241 sandbox tool, deployed next to the rev11 entry in /mnt/evo/thsxw/cl117_dev/code/rev11_<attempt>.  Writes only inside the sandbox.

  python -B -I -S seg_tool.py frozen   PAYLOAD SHA      root-0001 frozen manifest and root record from file_list.pkl (keys only), static files
  python -B -I -S seg_tool.py config   PAYLOAD SHA IDX  the run config for GPU index IDX (bus id from the payload), checked by rev11 entry_config
  python -B       seg_tool.py envcheck PAYLOAD SHA      (target interpreter, normal site, PYTHONPATH as the launcher sets it) route imports and the
                                                        environment table, exactly as the entry evaluates them; writes nothing
Every row printed is one JSON line; the last is {"section": "done", ...}."""
import base64
import hashlib
import io
import json
import os
import pickle
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PENDING = '__PENDING_DECISION__'


def emit(section, **kw):
    print(json.dumps(dict(kw, section=section), sort_keys=True, ensure_ascii=True, default=repr), flush=True)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def sha_file(path):
    digest = hashlib.sha256()
    with open(path, 'rb') as handle:
        for block in iter(lambda: handle.read(1 << 20), b''):
            digest.update(block)
    return digest.hexdigest()


def load_payload(path, want):
    with open(path, 'rb') as handle:
        data = handle.read()
    if sha(data) != want:
        raise SystemExit('STOP: payload %s is not %s' % (path, want))
    return json.loads(data.decode('utf-8'))


def write_new(path, data, mode=0o444):
    fd = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    try:
        view = memoryview(data)
        while view:
            view = view[os.write(fd, view):]
        os.fsync(fd)
        os.fchmod(fd, mode)
    finally:
        os.close(fd)
    with open(path, 'rb') as handle:
        if handle.read() != data:
            raise SystemExit('STOP: %s reads back differently' % path)
    return sha(data)


class _Anything:
    def __init__(self, *args, **kwargs):
        pass

    def __setstate__(self, state):
        pass


class _KeysOnly(pickle.Unpickler):
    """As remote_formal_start.py: stored values become a stand-in; nothing of them runs."""

    def find_class(self, module, name):
        return _Anything


def canonical(row):
    return json.dumps(row, ensure_ascii=False, sort_keys=True, separators=(',', ':'))


def do_frozen(p):
    root, frozen = p['root'], p['deploy_dir'] + '/frozen/'
    listing = root['h5_dir'] + '/file_list.pkl'
    with open(listing, 'rb') as handle:
        data = handle.read()
    problems = []
    if sha(data) != root['file_list_sha256']:
        problems.append('file_list.pkl SHA %s, bound %s' % (sha(data), root['file_list_sha256']))
    table = _KeysOnly(io.BytesIO(data)).load()
    keys = list(table)
    pattern = re.compile(root['key_pattern'])
    if len(keys) != root['h_count'] or len(set(keys)) != len(keys) or not all(pattern.match(k) for k in keys):
        problems.append('keys %d, distinct %d, pattern misses %d; |H| %d' % (len(keys), len(set(keys)), sum(1 for k in keys if not pattern.match(k)), root['h_count']))
    opens = {v.get('h5_path') if isinstance(v, dict) else None for v in table.values()}
    source = root['h5_dir_243'] + '/0.h5'
    if opens != {source}:  # the list still names the 243 file: the entry maps it in memory (ruling 1)
        problems.append('the rows open %s, expected only %s' % (sorted(str(o) for o in opens)[:3], source))
    lines = [canonical({'root_id': root['root_id'], 'artifact_sha256': root['artifact_sha256'], 'h5_name': '0.h5', 'record_key': k}) for k in sorted(keys)]
    manifest = ''.join(x + '\n' for x in lines).encode('utf-8')
    reference = None
    try:
        with open(p['reference_frozen_manifest'], 'rb') as handle:
            ref = [x for x in handle.read().decode('utf-8').splitlines() if json.loads(x)['root_id'] == root['root_id']]
        reference = {'path': p['reference_frozen_manifest'], 'root_lines': len(ref), 'equal_to_this_manifest': ref == lines}
        if ref != lines:
            problems.append('the root-0001 lines of the CL107 frozen manifest differ from these')
    except OSError as exc:
        reference = {'path': p['reference_frozen_manifest'], 'error': repr(exc)}
    if problems:
        emit('done', ok=False, problems=problems, reference=reference)
        return 3
    record = {'schema': 'cl94-frozen-roots-v1', 'roots': [{'root_id': root['root_id'], 'artifact_sha256': root['artifact_sha256'], 'h5_name': '0.h5',
                                                          'file_list_sha256': root['file_list_sha256'], 'acceptance': {'state': root['acceptance_state'], 'basis': root['basis']}}]}
    record_bytes = (json.dumps(record, ensure_ascii=False, sort_keys=True, indent=1) + '\n').encode('utf-8')
    out = {'frozen_h_manifest.jsonl': write_new(frozen + 'frozen_h_manifest.jsonl', manifest), 'frozen_roots.json': write_new(frozen + 'frozen_roots.json', record_bytes)}
    for name, spec in sorted(p['static'].items()):
        data = base64.b64decode(spec['b64'])
        if sha(data) != spec['sha256']:
            raise SystemExit('STOP: static %s differs from its SHA' % name)
        out[name] = write_new(p['deploy_dir'] + '/' + spec['dir'] + name, data)
    emit('done', ok=True, files=out, keys=len(keys), manifest_lines=len(lines), reference=reference)
    return 0


def build_config(p, index):
    sys.path.insert(0, HERE)
    import entry_config
    bus = p['gpu_selection']['bus_ids'][str(index)]
    frozen = p['deploy_dir'] + '/frozen/'
    values = dict(p['fields'])
    values.update(required_process_env=dict(p['run_env'], CUDA_VISIBLE_DEVICES=str(index)), gpu_bus_id=bus,
                  frozen_h_manifest={'path': frozen + 'frozen_h_manifest.jsonl', 'sha256': sha_file(frozen + 'frozen_h_manifest.jsonl')},
                  frozen_root_record={'path': frozen + 'frozen_roots.json', 'sha256': sha_file(frozen + 'frozen_roots.json')})
    doc = json.loads(json.dumps(p['template']))
    doc['status'] = 'CL117_SEGMENT_RUN_CONFIG'
    doc['notice'] = 'Generated by seg_tool.py from p_seg_241 for one sandbox segment run on 241; approves nothing else.'
    for name, value in values.items():
        doc['fields'][name]['value'] = value
    resolved = entry_config.resolve(doc, 'segment')
    entry_config.check_flow(resolved, 'segment', 'segment')
    return doc


def do_config(p, index):
    doc = build_config(p, index)
    data = (json.dumps(doc, sort_keys=True, ensure_ascii=False, indent=1) + '\n').encode('utf-8')
    path = '%s/configs/%s_gpu%d.json' % (p['deploy_dir'], doc['fields']['run_identity']['value'], index)
    digest = write_new(path, data)
    emit('done', ok=True, config=path, config_sha256=digest, gpu_index=index, gpu_bus_id=doc['fields']['gpu_bus_id']['value'])
    return 0


def do_envcheck(p):
    """The route and the import report as the entry builds them; nothing is reserved or written."""
    sys.path.insert(0, HERE)
    import entry_env
    import train_entry
    values = dict(p['fields'])
    rt = train_entry.load_runtime(values)
    shas = train_entry.check_bound_sources(values)
    report = entry_env.import_report(sys.modules, values['bound_import_sha256'], values['site_pth_bindings']['purelib'], values['unitraj_root'], rt.torch, False, [])
    env = entry_env.evaluate_environment(report['issues'], values['approved_environment_exceptions'])
    emit('envcheck', modules=report['modules'], sha_problems=report['sha_problems'], issues=report['issues'],
         matched=len(env['matched']), unmatched=env['unmatched'], unused=env['unused_approved_entries'], bound_sources=len(shas), route=rt.route_record.get('loaded'))
    ok = not report['sha_problems'] and not env['unmatched'] and not env['unused_approved_entries']
    emit('done', ok=ok)
    return 0 if ok else 3


def main(argv):
    mode, path, want = argv[:3]
    p = load_payload(path, want)
    if mode == 'frozen':
        return do_frozen(p)
    if mode == 'config':
        return do_config(p, int(argv[3]))
    if mode == 'envcheck':
        return do_envcheck(p)
    raise SystemExit('unknown mode %s' % mode)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
