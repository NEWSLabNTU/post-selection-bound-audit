"""Stage B command line. Real work requires a later, step-bound release by digest."""
import argparse
from pathlib import Path
import re
import shutil
import tarfile

from model import production_adapter
from packing_gate import access_gate
from prechecks_r2 import forward_controls, input_preflight
from production_ledger_r6 import write_packing
from r6_scope import require_gpu_scope
from project_r2 import build_real_cache
from wfledger.history import load_cache_index
from wfledger.ledger import Ledger
from wfledger.packing import compare_ledgers
from wfledger.preflight import verify_cache_against_ledger
from wfledger.storage import file_sha, json_new, json_verified

HOSTS = dict(cache=241, transfer=241, receive=142, input_check=142, model_check=142,
             formal=142, certificate=142, compare=142, access_check=142, i2=142)


def bind_release(request_sha, release, code_sha, op):
    if (release.get('schema') != 'cl788-step-release-v1' or not release.get('approved_by')
            or release.get('request_sha256') != request_sha or release.get('step') != op
            or release.get('code_sha256') != code_sha or release.get('host') != HOSTS[op]):
        raise ValueError('a later release for this exact step, host, request and code is required')


def verify_bundle(code_root, code_manifest, wanted):
    code_root = Path(code_root).resolve()
    if file_sha(code_manifest) != wanted:
        raise ValueError('code manifest changed')
    for line in Path(code_manifest).read_text(encoding='utf-8').splitlines():
        sha, relative = line.split('  ', 1)
        path = (code_root / relative).resolve()
        if code_root not in path.parents or file_sha(path) != sha:
            raise ValueError(f'code or reference copy changed: {relative}')


def transfer(cache, cache_sha, build_receipt, target):
    receipt = json_verified(build_receipt['path'], build_receipt['sha256'])
    if receipt['status'] != 'pass' or receipt['cache_sha256'] != cache_sha:
        raise ValueError('only a completed historical cache may be transferred')
    cache, target = Path(cache).resolve(), Path(target)
    rows = load_cache_index(cache, cache_sha)['windows']
    files = [('INDEX.json', cache_sha), *[(r['window_id']+'.npz', r['shard_sha256']) for r in rows]]
    for name, expected in files:
        path = cache / name
        if path.is_symlink() or file_sha(path) != expected:
            raise ValueError('cache transfer member identity differs')
    with target.open('xb') as stream, tarfile.open(fileobj=stream, mode='w') as archive:
        for name, _ in files:
            archive.add(cache / name, arcname=name, recursive=False)
    json_new(target.with_suffix('.receipt.json'), dict(cache_sha256=cache_sha, members=len(files),
                                                      archive_sha256=file_sha(target)))


def receive(archive_path, verified, destination):
    receipt = json_verified(verified['path'], verified['sha256'])
    if file_sha(archive_path) != receipt['archive_sha256']:
        raise ValueError('transferred cache archive identity differs')
    with tarfile.open(archive_path, 'r:') as archive:
        names = archive.getnames()
        if (len(names) != receipt['members'] or len(set(names)) != len(names)
                or 'INDEX.json' not in names
                or any(not member.isfile() or not re.fullmatch(r'INDEX\.json|[0-9a-f]{64}\.npz', member.name)
                       for member in archive.getmembers())):
            raise ValueError('transferred archive contains a non-cache member')
        destination = Path(destination)
        destination.mkdir()
        for name in names:
            with archive.extractfile(name) as source, (destination / name).open('xb') as out:
                shutil.copyfileobj(source, out)
    index = load_cache_index(destination, receipt['cache_sha256'])
    expected = {r['window_id']+'.npz': r['shard_sha256'] for r in index['windows']}
    if set(expected) != set(names)-{'INDEX.json'} or any(file_sha(destination/name) != value for name, value in expected.items()):
        raise ValueError('transferred cache payload does not match its index')
    json_new(destination.with_suffix('.receipt.json'), receipt)


def run(request, code_sha):
    op = request['step']
    b = request['bindings']
    bindings = json_verified(b['path'], b['sha256'])
    if bindings['schema'] != 'cl788-production-bindings-v1':
        raise ValueError('unknown producer binding')
    dest = request['destination']
    if op == 'cache':
        build_real_cache(bindings['dev'], request['coverage'], request.get('subset'), dest, request['build_log'], code_sha)
        return
    if op == 'receive':
        receive(request['archive'], request['transfer_receipt'], dest)
        return
    cache, cache_sha = request['cache'], request['cache_sha256']
    # This independent reader is full-only for these downstream operations.
    # The original rehearsal reader stays in its own historical tree.
    if op in ('certificate','compare','access_check'):
        from control04 import recheck04
        for role in (('formal',) if op == 'certificate' else ('formal','certificate')):
            ref = request[role]
            recheck04(ref['directory'],ref['sha256'],role,cache,cache_sha,request['controls'],tool=code_sha)
    if op == 'transfer':
        transfer(cache, cache_sha, request['build_receipt'], dest)
    elif op == 'input_check':
        input_preflight(cache, cache_sha, dest, request['autobot'], request['scope'], request['cache_bindings'])
    elif op in ('model_check', 'formal', 'certificate', 'i2'):
        from gpu_rehearsal_r4 import GPURehearsal
        require_gpu_scope(request, bindings, cache_sha, load_cache_index(cache, cache_sha))
        with GPURehearsal(op, request) as gpu:
            if op == 'certificate':
                ref = request['formal']
                formal = Ledger(ref['directory'], ref['sha256'])
                if formal.header['cache_sha256'] != cache_sha or formal.header['packing'] != 'formal':
                    raise ValueError('matching formal ledger must already be complete')
            model, record = production_adapter(bindings, request['seed'], 'cuda:0', request.get('third_checkpoint'))
            controls = request['controls']
            if op == 'i2':
                from diagnostic_i2_r5 import diagnostic_rows
                diagnostic_rows(cache, cache_sha, model, controls, gpu, dest)
                return
            if op == 'model_check':
                if json_verified(controls['path'],controls['sha256'])['scope'] == 'full':
                    from control04 import run04
                    run04(cache,cache_sha,model,controls,dest,record['checkpoint']['path'],gpu.measure)
                else:
                    forward_controls(cache,cache_sha,gpu.measure(model),controls['path'],controls['sha256'],dest)
                json_new(Path(dest).with_suffix('.model.json'), record)
            else:
                if op == 'certificate' and model.identity != formal.header['model']:
                    raise ValueError('certificate model differs from the formal ledger')
                prior = request.get('resume')
                if prior is not None:
                    prior = json_verified(prior['path'], prior['sha256'])
                write_packing(cache, cache_sha, gpu.measure(model), controls, dest, op, code_sha, prior)
    elif op == 'compare':
        f, c = request['formal'], request['certificate']
        for row in (f, c):
            verify_cache_against_ledger(cache, row['directory'], row['sha256'])
        compare_ledgers(f['directory'], f['sha256'], c['directory'], c['sha256'], dest)
    else:
        f, c, p = request['formal'], request['certificate'], request['packing']
        receipt = access_gate(p['path'], p['sha256'], f['sha256'], c['sha256'], request.get('decision'))
        json_new(dest, receipt)


def main():
    cli = argparse.ArgumentParser()
    for arg in ('request', 'request-sha', 'release', 'release-sha', 'code-root', 'code-manifest', 'code-sha'):
        cli.add_argument('--' + arg, required=True)
    args = cli.parse_args()
    request = json_verified(args.request, args.request_sha)
    release = json_verified(args.release, args.release_sha)
    bind_release(args.request_sha, release, args.code_sha, request['step'])
    verify_bundle(args.code_root, args.code_manifest, args.code_sha)
    run(request, args.code_sha)


if __name__ == '__main__':
    main()
