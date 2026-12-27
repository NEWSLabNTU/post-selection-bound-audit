"""Seed-08 on 139, before the launch: the checks production_s08.py makes before its first write, writing nothing.

Run in the 08 runtime folder with the launcher's environment:
  "$S07/runtime/bin/python" -B preflight_s08.py "$S07/full_inputs" CHECKPOINT_NAME
Mirrors production_s08.py main() up to the S4b check (inputs, run config, environment, shared paths, anchors,
Torch/CUDA, bound entry package, checkpoint digest and identity, model build, S4b). No labels, no ledger.
"""
import json
import os
import sys
from pathlib import Path

import production_s08 as p

b = p.b


def main():
    inputs, name = Path(sys.argv[1]), sys.argv[2]
    manifest, chosen, digests = p.load_inputs(inputs)
    print('PF_INPUTS', len(chosen), digests[0], digests[1], flush=True)
    cfg = p.RUNTIME / ('config_s08_%s.json' % b.RUN_IDENTITY.rsplit('-', 1)[1])
    _, values, _ = b.load_run_config(str(cfg), p.RUN_SHA)
    expected = {k: v for k, v in values['required_process_env'].items() if k != 'CUDA_VISIBLE_DEVICES'}
    observed = {k: os.environ.get(k) for k in expected}
    print('PF_ENV', json.dumps({'expected': expected, 'observed': observed}, sort_keys=True), flush=True)
    if observed != expected:
        raise b.Refused('production environment differs')
    shared = p.S07 / 'shared'
    old = Path(values['unitraj_root'])
    values['unitraj_root'] = str(shared / 'src')
    for key in ('upstream_config_yaml', 'method_yaml'):
        x = values[key]
        x['path'] = str(shared / 'src' / Path(x['path']).relative_to(old))
    values['mtr']['anchors']['path'] = str(shared / 'intention_A.pkl')
    if b.sha256_file(values['mtr']['anchors']['path']) != values['mtr']['anchors']['sha256']:
        raise b.Refused('anchor digest differs')
    if (b.torch.__version__, b.torch.version.cuda) != ('2.11.0+cu128', '12.8'):
        raise b.Refused('production Torch or CUDA differs')
    mods, entry_code = b.import_entry_package(str(shared / 'entry_evo'), values)
    path = p.RUNTIME / (name + '.replica')
    receipt_path = path.with_name(path.name + '.tensor_digests.json')
    receipt = json.loads(receipt_path.read_bytes())
    observed_ckpt = b.sha256_file(str(path))
    print('PF_CKPT', observed_ckpt, p.CKPT_SHA, receipt['identity'], b.REGISTERED_IDENTITY, flush=True)
    if observed_ckpt != p.CKPT_SHA or receipt['identity'] != b.REGISTERED_IDENTITY:
        raise b.Refused('checkpoint digest or seed identity differs')
    model, nms, info = b.build_route_model(mods, values, str(path), receipt)
    b.torch.cuda.set_device('cuda:0')
    ident = {'seed': b.SEED, 'mode': 'real', 'device': 'cuda:0', 'run_identity': b.RUN_IDENTITY}
    adapter = b.mtr_adapter.Adapter(model, nms, b.mtr_predictions, ident, 'cuda:0')
    m, a, _, _ = b.load_window(inputs, manifest['windows'][0])
    s4b = b.s4b_check(adapter, m, a)
    print('PF_S4B', s4b.get('verdict'), flush=True)
    if s4b['verdict'] != 'pass':
        raise b.Refused('existing S4b equivalence check did not pass')
    print('PF_PASS', b.RUN_IDENTITY, p.CKPT_SHA, p.RUN_SHA, flush=True)


if __name__ == '__main__':
    main()
