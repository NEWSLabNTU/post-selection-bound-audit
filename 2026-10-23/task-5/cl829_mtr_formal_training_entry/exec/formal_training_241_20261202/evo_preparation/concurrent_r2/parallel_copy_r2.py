"""Finite concurrent storage job proposed for review; model/training code is unchanged."""
import hashlib
import json
import os
import queue
import shutil
import signal
import subprocess
import sys
import threading
import time
from datetime import datetime, timezone
from pathlib import Path

CTL = Path('/home/thsxw/mtr_formal_241/evo_switch_20261202')
TARGET = Path('/mnt/evo/thsxw/mtr_formal_241_evo_20261202/products')
SOURCES = (
    ('/mnt/evo/thsxw/unitraj_av2_v1/data', 'reloc_data', 107721056256),
    ('/mnt/evo/thsxw/womd_train', 'reloc_womd_train', 81538273280),
)
BOUND = {
    'relocate_old_candidate.py': '0b9c2f1765c6e3d3654960edc526acae9d517cd61f0c2e25ae6b6814adec9f19',
    'copy_mtr_inputs_candidate.py': '743946084e5d0897194f03003d57d79b97344316596b70648ed42d9627e35fe4',
    'MTR_INPUT_COPY_MANIFEST.json': '2412647ac3a04eb4dce66c09113d3bb10058d83d643397456a7e294d8496be73',
}


def sha(path):
    digest = hashlib.sha256()
    with path.open('rb') as stream:
        for block in iter(lambda: stream.read(2**20), b''):
            digest.update(block)
    return digest.hexdigest()


def record(name, value):
    with (CTL / name).open('x') as stream:
        json.dump(value, stream, indent=2, sort_keys=True)
        stream.flush()
        os.fsync(stream.fileno())


def main():
    for name, digest in BOUND.items():
        assert sha(CTL / name) == digest
    assert not TARGET.exists()
    assert not (CTL / 'MTR_INPUT_COPY_RECEIPT.json').exists()
    assert not (CTL / 'io_parallel_r2_launch.json').exists()
    # The previously interrupted serial job must not still be using these files.
    for proc in Path('/proc').iterdir():
        if not proc.name.isdecimal() or int(proc.name) == os.getpid():
            continue
        try:
            args = (proc / 'cmdline').read_bytes().split(b'\0')
            assert str(CTL / 'io_runner.sh').encode() not in args
            assert str(CTL / 'relocate_old_candidate.py').encode() not in args
            assert str(CTL / 'copy_mtr_inputs_candidate.py').encode() not in args
        except (FileNotFoundError, PermissionError, ProcessLookupError):
            continue
    manifest = json.loads((CTL / 'MTR_INPUT_COPY_MANIFEST.json').read_bytes())
    rows = manifest['files']
    assert len(rows) == manifest['file_count'] == 200
    assert sum(row['bytes'] for row in rows) == manifest['total_bytes'] == 207710120718
    TARGET.mkdir(parents=True)
    assert TARGET.resolve(strict=True) == TARGET
    started = time.monotonic()
    record('io_parallel_r2_launch.json', {
        'pid': os.getpid(), 'script_sha256': sha(Path(__file__)),
        'observed_utc': datetime.now(timezone.utc).isoformat(), 'finite_job': True,
        'serial_attempt_retained': str(CTL / 'concurrency_pause_targets.json'),
    })
    work = queue.Queue()
    cancel = threading.Event()
    errors, receipts, reservations = [], [], []
    active = {'process': None}

    def terminate_child():
        child = active['process']
        if child is not None and child.poll() is None:
            # This group is the fresh session created for this exact owned child.
            try:
                os.killpg(child.pid, signal.SIGTERM)
            except ProcessLookupError:
                pass

    def stop_requested(signum, frame):
        cancel.set()
        terminate_child()

    signal.signal(signal.SIGTERM, stop_requested)
    signal.signal(signal.SIGINT, stop_requested)

    def incoming():
        try:
            while True:
                row = work.get()
                if row is None or cancel.is_set():
                    return
                source, target = Path(row['source']), Path(row['destination'])
                part = Path(str(target) + '.part')
                assert source.resolve(strict=True) == source and source.stat().st_size == row['bytes']
                assert not target.exists() and part.stat().st_size == row['bytes']
                # r+b retains the allocated extents; no truncate/recreate window.
                with source.open('rb') as reader, part.open('r+b') as writer:
                    for block in iter(lambda: reader.read(2**20), b''):
                        if cancel.is_set():
                            return
                        writer.write(block)
                    writer.flush()
                    os.fsync(writer.fileno())
                assert part.stat().st_size == row['bytes'] and sha(part) == row['expected_sha256']
                part.rename(target)
                target.chmod(0o444)
                receipts.append({'path': str(target), 'bytes': row['bytes'], 'sha256': row['expected_sha256']})
                print('MTR_INPUT_COPIED', target, flush=True)
        except BaseException as exc:
            errors.append({'stage': 'incoming', 'type': type(exc).__name__, 'message': str(exc)})
            cancel.set()
            terminate_child()

    worker = threading.Thread(target=incoming)
    worker.start()
    reserved = index = partial = 0

    def reserve_through(limit):
        nonlocal reserved, index, partial
        # Allocate the next real file prefix, including a partial last file at a release boundary.
        while reserved < limit and index < len(rows):
            if cancel.is_set():
                raise RuntimeError('copy operation interrupted')
            row = rows[index]
            source, target = Path(row['source']), Path(row['destination'])
            assert source.is_relative_to(Path('/home/thsxw/cl722_supp06_20261129/products'))
            assert target.is_relative_to(TARGET)
            assert source.relative_to('/home/thsxw/cl722_supp06_20261129/products') == target.relative_to(TARGET)
            target.parent.mkdir(parents=True, exist_ok=True)
            assert target.parent.resolve(strict=True) == target.parent
            part = Path(str(target) + '.part')
            end = min(row['bytes'], partial + limit - reserved)
            delta = end - partial
            with part.open('r+b' if partial else 'x+b') as stream:
                assert os.fstat(stream.fileno()).st_size == partial
                os.posix_fallocate(stream.fileno(), partial, delta)
                os.fsync(stream.fileno())
                allocated = os.fstat(stream.fileno()).st_blocks * 512
                assert allocated >= end
            reserved += delta
            reservations.append({'path': str(part), 'offset': partial, 'length': delta, 'allocated_bytes': allocated})
            print('MTR_INPUT_RESERVED', json.dumps(reservations[-1], sort_keys=True), flush=True)
            if end == row['bytes']:
                work.put(row)
                index += 1
                partial = 0
            else:
                partial = end

    failure = None
    try:
        # Initially cover the net growth with real input files, rather than occupying the entire free volume.
        initial = max(0, manifest['total_bytes'] - sum(item[2] for item in SOURCES))
        # Round this initial claim up to complete input files; all bytes belong to the 200-file copy.
        initial_files = 0
        for row in rows:
            if initial_files >= initial:
                break
            initial_files += row['bytes']
        initial = initial_files
        reserve_through(initial)
        for source, subdir, released_allocation in SOURCES:
            if cancel.is_set():
                raise RuntimeError('copy operation interrupted')
            child = subprocess.Popen([sys.executable, '-I', '-S', '-B',
                str(CTL / 'relocate_old_candidate.py'), str(CTL / subdir), source],
                stdin=subprocess.DEVNULL, start_new_session=True)
            active['process'] = child
            if cancel.is_set():
                terminate_child()
            rc = child.wait()
            active['process'] = None
            if rc != 0:
                raise RuntimeError('outgoing relocation exited %s for %s' % (rc, source))
            ledger = json.loads((CTL / subdir / 'reloc_ledger.json').read_bytes())
            assert ledger['moved'] == source and Path(source).is_symlink()
            # Claim released capacity immediately, within this finite job, before the next outgoing tree.
            reserve_through(min(manifest['total_bytes'], reserved + released_allocation))
        reserve_through(manifest['total_bytes'])
    except BaseException as exc:
        failure = {'stage': 'coordinator', 'type': type(exc).__name__, 'message': str(exc)}
        cancel.set()
        terminate_child()
    finally:
        work.put(None)
        worker.join()
        child = active['process']
        if child is not None:
            child.wait()
    if failure is not None:
        errors.append(failure)
    success = not errors and not cancel.is_set() and len(receipts) == 200
    result = {'state': 'finished' if success else 'interrupted_or_failed',
        'observed_utc': datetime.now(timezone.utc).isoformat(), 'errors': errors,
        'verified_files': len(receipts), 'reserved_files': index + bool(partial),
        'reserved_logical_bytes': reserved, 'elapsed_seconds': time.monotonic() - started,
        'evo_free_bytes': shutil.disk_usage(TARGET).free}
    record('MTR_INPUT_RESERVATIONS_R2.json', {'files': reservations, **result})
    if success:
        record('MTR_INPUT_COPY_RECEIPT.json', {
            'manifest_sha256': BOUND['MTR_INPUT_COPY_MANIFEST.json'], 'files': receipts,
            'total_bytes': manifest['total_bytes'], 'elapsed_seconds': result['elapsed_seconds'],
            'evo_free_bytes_after': result['evo_free_bytes'], 'source_files_retained': True,
            'transport': 'finite concurrent outgoing and incoming with allocated target extents'})
    record('io_parallel_r2_exit.json', result)
    print('CL829_PARALLEL_COPY_END', json.dumps(result, sort_keys=True), flush=True)
    return 0 if success else 1


if __name__ == '__main__':
    raise SystemExit(main())
