"""CL123: resolve each 139 payload's run config with the unchanged rev11 entry_config, locally, the way seg_tool.build_config does
(the frozen-file SHAs are stand-ins here; the server tool fills the real ones).  Read-only; prints one line per payload.
  python -B tools/precheck_configs_local.py payloads/p_s1_139.json ..."""
import json
import os
import sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), 'cl117_port_entry', 'rev11', 'src'))
import entry_config  # noqa: E402


def main(paths):
    for path in paths:
        p = json.load(open(path, encoding='utf-8'))
        values = dict(p['fields'])
        frozen = p['deploy_dir'] + '/frozen/'
        values.update(required_process_env=dict(p['run_env'], CUDA_VISIBLE_DEVICES='0'), gpu_bus_id=p['gpu_selection']['bus_ids']['0'],
                      frozen_h_manifest={'path': frozen + 'frozen_h_manifest.jsonl', 'sha256': '0' * 64},
                      frozen_root_record={'path': frozen + 'frozen_roots.json', 'sha256': '0' * 64})
        doc = json.loads(json.dumps(p['template']))
        doc['status'] = 'CL123_PRECHECK'
        for name, value in values.items():
            doc['fields'][name]['value'] = value
        try:
            entry_config.resolve(doc, 'segment')
            entry_config.check_flow(entry_config.resolve(doc, 'segment'), 'segment', 'segment')
            print('%s ACCEPTED' % os.path.basename(path))
        except entry_config.ConfigRefused as exc:
            print('%s REFUSED %s' % (os.path.basename(path), json.dumps(getattr(exc, 'problems', None) or str(exc), ensure_ascii=False)))


if __name__ == '__main__':
    main(sys.argv[1:])
