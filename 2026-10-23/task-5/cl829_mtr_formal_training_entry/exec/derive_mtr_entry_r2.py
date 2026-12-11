"""Derive CL829 from the 13 byte-matched, deployed Wayformer entry files."""

import argparse
import difflib
import hashlib
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
T5 = HERE.parent.parent
BASE = T5 / 'cl471_wayformer_training/entry'
RECORD = HERE / 'records/step1_142_retry/ssh_log/0001_10.2.15.142/stdout.txt'


def digest(data):
    return hashlib.sha256(data).hexdigest()


class Changes:
    def __init__(self, name, text):
        self.name, self.original, self.text = name, text, text
        self.items = []

    def replace(self, label, old, new):
        hits = self.text.count(old)
        if hits != 1:
            raise ValueError(f'{self.name} [{label}] expected one occurrence, observed {hits}')
        self.text = self.text.replace(old, new, 1)
        self.items.append({'change': label, 'before_sha256': digest(old.encode()), 'after_sha256': digest(new.encode())})

    def block(self, label, start, end, new):
        if self.text.count(start) != 1 or self.text.count(end) != 1:
            raise ValueError(f'{self.name} [{label}] anchors are not unique')
        lo, hi = self.text.index(start), self.text.index(end)
        if hi <= lo:
            raise ValueError(f'{self.name} [{label}] anchors are out of order')
        self.replace(label, self.text[lo:hi], new)


def entry(c):
    c.replace('route', 'import lineage_check  # noqa: E402',
              'import lineage_check  # noqa: E402\nimport mtr_runtime  # noqa: E402\nimport mtr_ordered_data  # noqa: E402')
    c.replace('route', "WAYFORMER_MODEL_NAME = 'wayformer'", "MTR_MODEL_NAME = 'MTR'")
    c.block('route', 'WAYFORMER_CHAIN_FILES = (', '\nPACKAGES = (', '')
    c.block('route', 'def only_wayformer(config):', 'def install_route_packages(root):', '')
    c.block('route', 'def load_wayformer_route(values):', 'def load_runtime(values):',
            'def optimizer_construction_check(rt, model, cfg):\n    return mtr_runtime.check_optimizer(model, rt.torch)\n\n\n')
    c.replace('route', 'rt.route_record, rt.build_dataset, rt.build_model = load_wayformer_route(values)',
              'rt.route_record, rt.native_dataset, rt.build_model = mtr_runtime.bind_route(values, install_route_packages, check_route_modules)')
    c.block('route', 'def check_bound_sources(values):', 'def resolve_model_config(rt, values):',
            "def check_bound_sources(values):\n    return values['bound_source_sha256']\n\n\n"
            "def check_read_layout(values):\n    for root in values['train_roots']:\n"
            "        path = mtr_ordered_data.training_root(root['h5_dir'], values['mtr'])\n"
            "        if not (path / '0.h5').is_file() or not (path / 'file_list.pkl').is_file():\n"
            "            raise Refused(EXIT_MEMBERSHIP, 'ordered MTR cache is incomplete: %s' % path)\n\n\n")
    c.replace('route', "if cfg.method.model_name != WAYFORMER_MODEL_NAME:\n        raise Refused(EXIT_CONFIG, 'this entry only trains wayformer, found %r' % cfg.method.model_name)",
              "if cfg.method.model_name != MTR_MODEL_NAME:\n        raise Refused(EXIT_CONFIG, 'this entry only trains MTR, found %r' % cfg.method.model_name)")
    c.replace('route and anchors', '    return cfg\n\n\ndef per_device_batch',
              "    return mtr_runtime.verify_model_config(cfg, values['mtr'])\n\n\ndef per_device_batch")
    c.block('frozen order and membership', 'def build_data(rt, values, cfg, events):', 'def load_segment_indices(values):', '''def build_data(rt, values, cfg, events):
    dataset = mtr_ordered_data.make_dataset(rt.native_dataset, rt.np, values)
    rows = mtr_ordered_data.project_rows(dataset.identity_rows)
    frozen_path = mtr_runtime.bound(values['frozen_h_manifest'])
    frozen = entry_samples.parse_manifest(frozen_path.read_bytes())
    problems = entry_samples.check_membership(rows, frozen, values['train_roots'])
    if problems:
        raise Refused(EXIT_MEMBERSHIP, 'membership: %s' % '; '.join(problems[:20]))
    bound_roots = json.loads(mtr_runtime.bound(values['frozen_root_record']).read_bytes())['roots']
    try:
        problems = entry_samples.check_read_binding(dataset, values['train_roots'], bound_roots, sha256_file)
    except OSError as exc:
        if values['mtr']['mount'] is not None:
            raise mtr_runtime.MountLost('lab drive I/O error during training input binding') from exc
        raise
    if problems:
        raise Refused(EXIT_MEMBERSHIP, 'read binding: %s' % '; '.join(problems[:20]))
    return dataset, rows


''')
    c.replace('runtime binding', "values['unitraj_root'], rt.torch, values['accelerator'] == 'gpu', startup['heavy_modules_at_first_line'])",
              "values['unitraj_root'], rt.torch, values['accelerator'] == 'gpu', startup['heavy_modules_at_first_line'], values['mtr']['extra_purelib'])")
    c.replace('route', "imports['wayformer_route'] = rt.route_record", "imports['mtr_route'] = rt.route_record")
    c.replace('checkpoint replica', '    ctx.parent_rows = parent_rows', "    ctx.parent_rows = parent_rows\n    ctx.mtr = values['mtr']")
    c.replace('acceptance reference hook', '        run_fit(trainer, model, loader, ckpt_path)', '''        if values['mtr']['reference_backward']:
            import attention_reference
            native_v2 = importlib.import_module('unitraj.models.mtr.ops.attention.attention_utils_v2')
            with attention_reference.replacement(native_v2):
                run_fit(trainer, model, loader, ckpt_path)
        else:
            run_fit(trainer, model, loader, ckpt_path)''')
    c.replace('config and run admission', "            doc = json.load(handle)\n        imports_only =", "            doc = json.load(handle)\n        mtr_options = doc.pop('mtr', None)\n        imports_only =")
    c.replace('config and run admission', '        if args.stop_after and flow', '''        if imports_only:
            if not isinstance(mtr_options, dict):
                raise Refused(EXIT_CONFIG, 'Missing MTR route options')
            values['mtr'] = mtr_options
        else:
            values['mtr'] = mtr_runtime.check_options(values, mtr_options, flow, STARTUP)
        if args.stop_after and flow''')
    c.replace('mount status and refusal', '    except EarlyReturn as exc:', '''    except mtr_runtime.MountLost as exc:
        if 'values' in locals() and mtr_options is not None:
            values['mtr'] = mtr_options
            mtr_ordered_data.report_mount_error(values, exc)
        code, payload = EXIT_ENV_STOP, _with_settlement({'stopped': str(exc)}, exc)
    except ValueError as exc:
        code, payload = EXIT_CONFIG, {'refused': str(exc)}
    except EarlyReturn as exc:''')


def config(c):
    c.replace('fixed epochs', 'FIXED_MAX_EPOCHS = 150  # CL471: Wayformer plan v1.0 line 319 (150 epochs, native OneCycleLR epochs=150)',
              'FIXED_MAX_EPOCHS = 40  # CL829 signed MTR design and native MTR.yaml')
    c.replace('formal stage', "STAGE_NAME = 'wayformer_training'  # CL471 (was autobot_training)", "STAGE_NAME = 'mtr_training'")
    c.replace('four-microbatch accumulation', "if values.get('accumulate_grad_batches') != 1:", "if values.get('accumulate_grad_batches') != 4:")
    c.replace('four-microbatch accumulation', 'segment needs accumulate_grad_batches 1 written explicitly', 'segment needs accumulate_grad_batches 4 written explicitly')
    c.replace('site binding per environment', "if not isinstance(v['files'], dict) or set(v['files']) != set(ACCEPTED_PTH) or not all(_is_sha(x) for x in v['files'].values()):\n        return 'files must bind exactly %s by full SHA-256' % (ACCEPTED_PTH,)",
              "if not isinstance(v['files'], dict) or any(not n.endswith('.pth') or os.path.basename(n) != n or not _is_sha(d) for n, d in v['files'].items()):\n        return 'files must bind the environment pth inventory by full SHA-256'")


def launcher(c):
    c.replace('site binding per environment', '"""Exactly the four accepted files, each by SHA; a fifth or a changed one stops the launch."""',
              '"""Exactly the bound environment inventory; an added, removed or changed file stops launch."""')
    c.replace('site binding per environment', "if not isinstance(purelib, str) or not isinstance(files, dict) or set(files) != set(ACCEPTED_PTH):\n        raise LaunchRefused('site_pth_bindings must bind the purelib and exactly %s' % (ACCEPTED_PTH,))",
              "if not isinstance(purelib, str) or not isinstance(files, dict) or any(os.path.basename(n) != n or not n.endswith('.pth') for n in files):\n        raise LaunchRefused('Invalid bound pth inventory')")
    c.replace('site binding per environment', 'if found != sorted(ACCEPTED_PTH):\n        raise LaunchRefused(\'.pth files in purelib differ from the accepted four: %s\' % found)',
              'if found != sorted(files):\n        raise LaunchRefused(\'.pth files in purelib differ from the bound inventory: %s\' % found)')


def env(c):
    c.replace('site binding per environment', 'cuda_device=False, early_heavy=()):', 'cuda_device=False, early_heavy=(), extra_purelib=()):')
    c.replace('site binding per environment', 'if path and purelib and not _really_inside(purelib, path):',
              'if path and purelib and not any(_really_inside(p, path) for p in (purelib, *extra_purelib)):')
    c.replace('site binding per environment', 'path = os.path.join(purelib, rel) if purelib else rel',
              "path = next((os.path.join(p, rel) for p in (purelib, *extra_purelib) if p and os.path.isfile(os.path.join(p, rel))), rel)")


def checkpoint(c):
    c.replace('checkpoint replica', 'import lineage_check', 'import lineage_check\nimport mtr_runtime')
    c.replace('checkpoint replica', '                after = ctx.guard.after_save(final, epoch, digest)',
              '                replica = mtr_runtime.publish_replica(final, ctx)\n                after = ctx.guard.after_save(final, epoch, digest)')
    c.replace('checkpoint replica', '                ctx.guard.post_complete(epoch, digest)',
              "                ctx.events({'kind': 'checkpoint_replica', 'epoch': epoch, **replica})\n                ctx.guard.post_complete(epoch, digest)")
    c.replace('resume stable identity', "    if isinstance(kept.get('segment'), dict):",
              "    if isinstance(kept.get('mtr'), dict):\n        kept['mtr'] = {k: v for k, v in kept['mtr'].items() if k not in ('restart', 'mount_status_path')}\n    if isinstance(kept.get('segment'), dict):")


ADAPT = {'train_entry.py': entry, 'entry_config.py': config, 'entry_launcher.py': launcher,
         'entry_env.py': env, 'entry_checkpoint.py': checkpoint}
ADDED = ('mtr_runtime.py', 'mtr_ordered_data.py', 'attention_reference.py')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    output = args.output.resolve()
    if not output.is_relative_to(HERE) or output.exists():
        raise ValueError('Derived entry output must be a new directory under CL829 exec')
    key = 'ENTRY_SHA256 '
    expected = json.loads(next(line[len(key):] for line in RECORD.read_text().splitlines() if line.startswith(key)))
    inventory, payload, diff = [], {}, []
    for name, wanted in sorted(expected.items()):
        raw = (BASE / name).read_bytes()
        if digest(raw) != wanted:
            raise ValueError(f'{name} differs from the deployed Wayformer bytes')
        if name in ADAPT:
            changes = Changes(name, raw.decode().replace('\r\n', '\n'))
            ADAPT[name](changes)
            payload[name] = changes.text.encode()
            diff.extend(difflib.unified_diff(changes.original.splitlines(keepends=True), changes.text.splitlines(keepends=True),
                                              fromfile='wayformer/' + name, tofile='mtr/' + name))
        else:
            changes = Changes(name, '')
            payload[name] = raw
        inventory.append({'file': name, 'template_sha256': wanted, 'entry_sha256': digest(payload[name]), 'changes': changes.items})
    for name in ADDED:
        payload[name] = (HERE / name).read_bytes()
        inventory.append({'file': name, 'template_sha256': None, 'entry_sha256': digest(payload[name]),
                          'changes': [{'change': 'new MTR strategy hook'}]})
    for name, body in payload.items():
        compile(body, name, 'exec')
    output.mkdir()
    for name, body in payload.items():
        with (output / name).open('xb') as handle:
            handle.write(body)
    (output / 'entry_derivation.json').write_text(json.dumps(inventory, indent=2, sort_keys=True) + '\n', encoding='utf-8')
    (output / 'entry_derivation.diff').write_text(''.join(diff), encoding='utf-8')
    print(json.dumps({'files': len(payload), 'base_files': len(expected), 'edited': len(ADAPT),
                      'output': str(output), 'exact_edits': sum(len(item['changes']) for item in inventory)}, sort_keys=True))


if __name__ == '__main__':
    main()

