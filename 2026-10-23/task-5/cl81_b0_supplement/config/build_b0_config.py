"""CL v0.81 P3: stage the B-0 deployment set and derive its config (local only; DRAFT_NOT_FROZEN; not deployed).

Old (kept untouched): cl76_supplement_6_7\\ -- supplement_committed.py f7b0efb9, SUPPLEMENT_CONFIG_v1.json 81332d9c,
deploy\\task_CL76_supplement_v1\\ (16 files).
New (this folder): supplement_committed.py (B-0), config\\SUPPLEMENT_CONFIG_v1_B0.json = the old config with exactly one
value recomputed, code_sha256['supplement_committed.py']; same serialisation as the old builder (sort_keys, indent 1,
ensure_ascii False; the old bytes round-trip, asserted); deploy\\task_CL76_supplement_v1\\ = the 15 unchanged files
(byte copies, SHA asserted against the old staging set and the v4 PAYLOAD_MANIFEST 2afe0f9f) + the B-0 tool;
PAYLOAD_MANIFEST_B0.json; SHA_MAP_OLD_TO_NEW.json.  The server code_dir stays /…/code/task_CL76_supplement_v1: only one of
the two versions can be deployed there, chosen by a separate approval.  Writes only inside cl81_b0_supplement ('xb')."""
import hashlib
import json
from pathlib import Path

T5 = Path(r'D:\Codex\2026-10-23\task-5')
HERE = Path(__file__).resolve().parent
B0 = HERE.parent
OLD = T5 / 'cl76_supplement_6_7'
OLD_TOOL_SHA = 'f7b0efb9ddc98b4b7e9109e99c4a3baf43816f048a52957de2a96de70febd610'
OLD_CFG_SHA = '81332d9c14c3bd275cf0386e0c6f69c8184a895c292ba965a6a68b651ae580fd'
V4_MANIFEST = (T5 / r'cl75_driver_v4\stage_b\evidence\PAYLOAD_MANIFEST.json', '2afe0f9f1a9a1cceaf9e9bf6567891aa98169cdd7a3835ecfe0089c28ba3df2f')
DEPLOY_NAME = 'task_CL76_supplement_v1'


def sha(b):
    return hashlib.sha256(b).hexdigest()


def write_new(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, 'xb') as h:
        h.write(data)


def main():
    old_cfg_raw = (OLD / r'config\SUPPLEMENT_CONFIG_v1.json').read_bytes()
    assert sha(old_cfg_raw) == OLD_CFG_SHA
    assert sha((OLD / 'supplement_committed.py').read_bytes()) == OLD_TOOL_SHA
    old_cfg = json.loads(old_cfg_raw)
    assert json.dumps(old_cfg, sort_keys=True, indent=1, ensure_ascii=False).encode('utf-8') == old_cfg_raw
    m_raw = V4_MANIFEST[0].read_bytes()
    assert sha(m_raw) == V4_MANIFEST[1]
    v4 = json.loads(m_raw)
    want15 = {**v4['code_files'], **{'inputs/' + n: s for n, s in v4['inputs'].items()}}
    tool = (B0 / 'supplement_committed.py').read_bytes()
    new_tool_sha = sha(tool)
    old_dep = OLD / 'deploy' / DEPLOY_NAME
    new_dep = B0 / 'deploy' / DEPLOY_NAME
    old_files = {p.relative_to(old_dep).as_posix(): sha(p.read_bytes()) for p in sorted(old_dep.rglob('*')) if p.is_file()}
    assert len(old_files) == 16 and old_files['supplement_committed.py'] == OLD_TOOL_SHA
    assert {k: v for k, v in old_files.items() if k != 'supplement_committed.py'} == want15
    new_files = {}
    for rel, digest in sorted(old_files.items()):
        data = tool if rel == 'supplement_committed.py' else (old_dep / rel).read_bytes()
        if rel != 'supplement_committed.py':
            assert sha(data) == digest
        write_new(new_dep / rel, data)
        new_files[rel] = sha((new_dep / rel).read_bytes())
    new_cfg = json.loads(old_cfg_raw)
    new_cfg['code_sha256']['supplement_committed.py'] = new_tool_sha
    new_raw = json.dumps(new_cfg, sort_keys=True, indent=1, ensure_ascii=False).encode('utf-8')
    write_new(HERE / 'SUPPLEMENT_CONFIG_v1_B0.json', new_raw)
    diff = [k for k in sorted(set(old_cfg) | set(new_cfg)) if old_cfg.get(k) != new_cfg.get(k)]
    code_diff = [k for k in sorted(set(old_cfg['code_sha256']) | set(new_cfg['code_sha256']))
                 if old_cfg['code_sha256'].get(k) != new_cfg['code_sha256'].get(k)]
    assert diff == ['code_sha256'] and code_diff == ['supplement_committed.py']
    assert new_cfg['code_sha256'] == {k: v for k, v in new_files.items() if not k.startswith('inputs/')}
    manifest = {'schema': 'cl81-b0-payload-manifest-v1', 'status': 'DRAFT_NOT_FROZEN (local staging; not deployed)',
                'server_code_dir': new_cfg['code_dir'], 'local_staging_dir': str(new_dep),
                'files': new_files, 'file_count': len(new_files),
                'config': {'name': 'SUPPLEMENT_CONFIG_v1_B0.json', 'sha256': sha(new_raw)},
                'base': {'v4_payload_manifest_sha256': V4_MANIFEST[1], 'old_config_sha256': OLD_CFG_SHA,
                         'old_tool_sha256': OLD_TOOL_SHA}}
    mraw = json.dumps(manifest, sort_keys=True, indent=1, ensure_ascii=False).encode('utf-8')
    write_new(B0 / 'PAYLOAD_MANIFEST_B0.json', mraw)
    rows = [{'file': 'deploy/%s/%s' % (DEPLOY_NAME, rel), 'old_sha256': old_files[rel], 'new_sha256': new_files[rel],
             'changed': old_files[rel] != new_files[rel]} for rel in sorted(old_files)]
    rows += [{'file': 'supplement_committed.py (tool, top level)', 'old_sha256': OLD_TOOL_SHA, 'new_sha256': new_tool_sha, 'changed': True},
             {'file': 'config/SUPPLEMENT_CONFIG_v1.json -> config/SUPPLEMENT_CONFIG_v1_B0.json', 'old_sha256': OLD_CFG_SHA,
              'new_sha256': sha(new_raw), 'changed': True},
             {'file': 'local_ledgers_supplement.py (local register, not deployed; copied for the tests)',
              'old_sha256': sha((OLD / 'local_ledgers_supplement.py').read_bytes()),
              'new_sha256': sha((B0 / 'local_ledgers_supplement.py').read_bytes()),
              'changed': sha((OLD / 'local_ledgers_supplement.py').read_bytes()) != sha((B0 / 'local_ledgers_supplement.py').read_bytes())}]
    smap = {'schema': 'cl81-b0-sha-map-v1', 'status': 'DRAFT_NOT_FROZEN', 'old_root': str(OLD), 'new_root': str(B0),
            'rows': rows, 'changed_count': sum(r['changed'] for r in rows),
            'payload_manifest_b0_sha256': sha(mraw)}
    sraw = json.dumps(smap, sort_keys=True, indent=1, ensure_ascii=False).encode('utf-8')
    write_new(B0 / 'SHA_MAP_OLD_TO_NEW.json', sraw)
    print(json.dumps({'tool_sha256': new_tool_sha, 'config_sha256': sha(new_raw), 'payload_manifest_sha256': sha(mraw),
                      'sha_map_sha256': sha(sraw), 'config_diff': diff, 'code_sha256_diff': code_diff,
                      'deploy_files': len(new_files), 'changed': [r['file'] for r in rows if r['changed']]}, indent=1))


if __name__ == '__main__':
    main()
