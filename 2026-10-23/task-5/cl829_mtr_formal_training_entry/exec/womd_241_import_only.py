"""Foreground CPU-only observation of the CL829 import route on 241."""
import hashlib
import importlib
import json
import os
import shutil
import subprocess
import sys
import sysconfig
import traceback
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CL870 = Path('/home/thsxw/cl870_mtr_5090_short')
BASE = Path('/mnt/evo/thsxw/unitraj_av2_v1')
CUDA = Path('/usr/local/cuda-12.8')
PRODUCTS = Path('/home/thsxw/cl722_supp06_20261129/products')
BUILD_SHA = '4b724c5c95aba3f60cc997a48a40f69502f68bc437fc4b1af1880736491057ec'


def sha(path):
    with path.open('rb') as handle:
        digest = hashlib.sha256()
        for chunk in iter(lambda: handle.read(1 << 20), b''):
            digest.update(chunk)
    return digest.hexdigest()


def command(*argv):
    return subprocess.check_output(argv, timeout=20, text=True).strip()


def emit(key, data):
    print(key, json.dumps(data, ensure_ascii=False, sort_keys=True), flush=True)


def main():
    if os.environ.get('CUDA_VISIBLE_DEVICES') != '' or not sys.dont_write_bytecode:
        raise ValueError('Expected masked devices and disabled bytecode')
    sys.path.insert(0, str(ROOT / 'entry'))
    import train_entry
    env = train_entry.entry_env
    baseline = json.loads((ROOT / 'registered_118_env.json').read_bytes())
    entry_seen = {path.name: sha(path) for path in sorted((ROOT / 'entry').glob('*.py'))}
    if entry_seen != baseline['entry_code_sha256']:
        raise ValueError('Staged entry files do not match the bound CL829 entry')
    purelib = Path(sysconfig.get_path('purelib'))
    extras = [BASE / 'env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages',
              BASE / 'repos/MetaDrive', BASE / 'repos/ScenarioNet']
    pth = {path.name: {'sha256': sha(path), 'lines': path.read_text().splitlines()}
           for path in sorted(purelib.glob('*.pth'))}
    gpus = command('nvidia-smi', '--query-gpu=index,uuid,name,compute_cap,pci.bus_id,mig.mode.current,driver_version',
                   '--format=csv,noheader,nounits')
    occupancy_args = ('nvidia-smi', '--query-compute-apps=gpu_uuid,pid,used_memory', '--format=csv,noheader,nounits')
    emit('HOST_241', {'hostname': os.uname().nodename, 'gpus': gpus.splitlines(),
                     'compute_before': command(*occupancy_args).splitlines(),
                     'disk_total_bytes': shutil.disk_usage(ROOT).total,
                     'disk_free_bytes': shutil.disk_usage(ROOT).free, 'disk_device': ROOT.stat().st_dev})
    emit('PYTHON_241', {'executable': sys.executable, 'realpath': str(Path(sys.executable).resolve()),
                       'version': sys.version, 'prefix': sys.prefix, 'base_prefix': sys.base_prefix,
                       'purelib': str(purelib), 'read_only_roots': list(map(str, extras)),
                       'sys_path': sys.path, 'pth': pth, 'entry_code_sha256': entry_seen,
                       'cuda_visible_devices': os.environ['CUDA_VISIBLE_DEVICES'],
                       'nvcc': command(str(CUDA / 'bin/nvcc'), '--version').splitlines(),
                       'early_heavy': train_entry.STARTUP['heavy_modules_at_first_line']})
    manifests = [shard / 'complete.json' for shard in sorted(PRODUCTS.iterdir())
                 if len(shard.name) == 5 and shard.name.isdecimal() and (shard / 'complete.json').is_file()]
    rows = 0
    for path in manifests:
        row = json.loads(path.read_bytes())
        if row['label'] != path.parent.name:
            raise ValueError('Unexpected training receipt identity')
        rows += row['pack']['records']
    emit('TRAIN_METADATA_241', {'root': str(PRODUCTS), 'canonical': PRODUCTS.resolve() == PRODUCTS,
                              'receipt_count': len(manifests), 'rows_in_receipts': rows})
    build_path = CL870 / 'build.json'
    if sha(build_path) != BUILD_SHA:
        raise ValueError('CL870 build record digest differs')
    build = json.loads(build_path.read_bytes())
    if build['arch'] != 'sm_120':
        raise ValueError('CL870 build record architecture differs')
    chain = {name.removeprefix('src/'): digest for name, digest in (build['source'] | build['compiled']).items()
             if name.startswith('src/unitraj/')}
    compiled = {}
    for rel, digest in sorted(build['compiled'].items()):
        path = CL870 / rel
        observed = sha(path)
        cubins = command(str(CUDA / 'bin/cuobjdump'), '--list-elf', str(path)).splitlines()
        if observed != digest or not any('sm_120' in line for line in cubins):
            raise ValueError(f'CL870 extension differs: {rel}')
        compiled[rel] = {'sha256': observed, 'cubins': cubins}
    emit('BUILD_241', {'build_sha256': BUILD_SHA, 'extensions': compiled, 'source_count': len(chain)})
    errors = {}
    try:
        runtime = train_entry.load_runtime({'unitraj_root': str(CL870 / 'src'), 'bound_source_sha256': chain})
        emit('FORMAL_IMPORT_ROUTE_241', runtime.route_record['loaded'])
    except Exception as exc:
        errors['formal_import_route'] = repr(exc)
        traceback.print_exc()
    for module in env.KEY_MODULES:
        try:
            importlib.import_module(module)
        except Exception as exc:
            errors[module] = repr(exc)
            traceback.print_exc()
    report = env.import_report(sys.modules, {}, str(purelib), str(CL870 / 'src'), sys.modules.get('torch'),
                               False, train_entry.STARTUP['heavy_modules_at_first_line'], tuple(map(str, extras)))
    libraries = {}
    for rel, old_hash in baseline['bound_import_sha256'].items():
        path = next((parent / rel for parent in (purelib, *extras) if (parent / rel).is_file()), None)
        libraries[rel] = {'path': str(path) if path else None, 'old_sha256': old_hash,
                          'sha256': sha(path) if path else None}
    compared = {name: {'old_sha256': old_hash, 'sha256': chain.get(name)}
                for name, old_hash in baseline['bound_source_sha256'].items() if chain.get(name) != old_hash}
    loaded_ext = {name: {'file': sys.modules[name].__file__, 'sha256': sha(Path(sys.modules[name].__file__))}
                  for name in ('unitraj.models.mtr.ops.attention.attention_cuda', 'unitraj.models.mtr.ops.knn.knn_cuda')
                  if name in sys.modules}
    observed = {'imports': report, 'environment': env.evaluate_environment(report['issues'], []),
                'packages': {name: env._metadata_version(name) for name in train_entry.PACKAGES},
                'import_errors': errors, 'compared_import_files': libraries, 'changed_bound_source': compared,
                'loaded_extensions': loaded_ext,
                'torch_cuda_initialized': (sys.modules['torch'].cuda.is_initialized() if 'torch' in sys.modules else None),
                'foreground_pid': os.getpid(), 'compute_after': command(*occupancy_args).splitlines()}
    emit('CL829_241_IMPORT_RESULT', observed)
    (ROOT / 'import_result.json').write_text(json.dumps(observed, indent=2, ensure_ascii=False, sort_keys=True) + '\n')
    return int(bool(errors))


if __name__ == '__main__':
    raise SystemExit(main())
