"""Resume the one interrupted non-strict archive from its verified prefix."""

import hashlib
import json
import os
import shutil
import sys
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import pc_archive_one_241 as archive

REQUEST_SHA = '342266467d4abbf307c341454e965d77651f916f252b399ff8dc1f86ac76af2e'
CHECKPOINT_SHA = 'a2a5d5c47b7939bf8dc25e11bb68f7fa319730762937b034d36ebaf36e87444f'
TOTAL_BYTES = 783998301
SOURCE = f'{archive.DOMAIN}/womd_accept_20261202_01/archive_requests/epoch=001-b064834e4095e442a.ckpt.archive_request.json'
RECORDS = archive.HERE / 'records' / ('pc_archive_one_' + REQUEST_SHA)
REMOTE_LOG = RECORDS / 'ssh_log'
PREFIX_PARTS = (
    (2, 371228672, 'cf60181a7517f903d94b178630a02a2e98c5ce24c63b5d745dbe6356abf6a494'),
    (3, 91717632, 'ab12216ee9596adadfc60088dc19888dc3778d77036fbdce7e26992b72b9246c'),
)

original_rpc = archive.rpc
original_mkdir = Path.mkdir


def reused_record(path, *args, **kwargs):
    if path == RECORDS:
        assert path.resolve(strict=True) == RECORDS and path.is_dir()
        return None
    return original_mkdir(path, *args, **kwargs)


def read_saved_prefix():
    whole = hashlib.sha256()
    paths = []
    offset = 0
    for number, length, expected_sha in PREFIX_PARTS:
        partial = REMOTE_LOG / f'{number:04d}_10.4.42.241' / 'stdout.txt'
        meta = json.loads(partial.with_name('meta.json').read_bytes())
        assert partial.stat().st_size == length and meta['stdout_sha256'] == expected_sha
        file_digest = hashlib.sha256()
        with partial.open('rb') as source:
            for block in iter(lambda: source.read(2**20), b''):
                whole.update(block)
                file_digest.update(block)
        assert file_digest.hexdigest() == expected_sha
        paths.append(partial)
        offset += length
    return paths, offset, whole.hexdigest()


def resume_rpc(wrapper, records, name, body, timeout):
    assert records == RECORDS and wrapper.LOG == REMOTE_LOG
    if name == 'read_request':
        request = REMOTE_LOG / '0001_10.4.42.241'
        return request, json.loads((request / 'meta.json').read_bytes())
    if name == 'acknowledge':
        old = '/womd_accept_20261202_01/acks/'
        assert body.count(old) == 1
        return original_rpc(wrapper, records, name, body.replace(old, '/womd_accept_20261202_01/archive_acks/'), 240)
    assert name == 'checkpoint_binary'
    parts, offset, prefix_sha = read_saved_prefix()
    anchor = "with path.open('rb') as handle:\n    for block in iter(lambda: handle.read(2**20), b''):"
    assert body.count(anchor) == 1
    resume = f"""with path.open('rb') as handle:
    remaining = {offset}
    prefix = hashlib.sha256()
    while remaining:
        block = handle.read(min(2**20, remaining))
        if not block:
            raise ValueError('Checkpoint prefix ended early')
        prefix.update(block)
        remaining -= len(block)
    if prefix.hexdigest() != {prefix_sha!r}:
        raise ValueError('241 prefix differs from the bytes preserved by the PC receiver')
    for block in iter(lambda: handle.read(2**20), b''):"""
    suffix_record, suffix_meta = original_rpc(wrapper, records, 'checkpoint_suffix_r2', body.replace(anchor, resume), 4800)
    suffix = suffix_record / 'stdout.txt'
    assert suffix.stat().st_size == TOTAL_BYTES - offset
    assembled = records / 'reassembled_checkpoint'
    assembled.mkdir()
    raw = assembled / 'stdout.txt'
    with raw.open('xb') as output:
        for item in (*parts, suffix):
            with item.open('rb') as source:
                shutil.copyfileobj(source, output, length=2**20)
        output.flush()
        os.fsync(output.fileno())
    observed_sha = archive.protocol.sha_file(raw)
    assert raw.stat().st_size == TOTAL_BYTES and observed_sha == CHECKPOINT_SHA
    proof = {'prefix_bytes': offset, 'prefix_sha256': prefix_sha,
             'suffix_bytes': suffix.stat().st_size, 'suffix_sha256': suffix_meta['stdout_sha256'],
             'checkpoint_bytes': TOTAL_BYTES, 'checkpoint_sha256': observed_sha, 'suffix_rpc': suffix_meta}
    with (assembled / 'reassembly.json').open('x', encoding='utf-8', newline='\n') as output:
        output.write(json.dumps(proof, indent=2, sort_keys=True) + '\n')
    print('CL829_ARCHIVE_RESUMED_BYTES', json.dumps(proof, sort_keys=True), flush=True)
    return assembled, {'stdout_sha256': observed_sha}


if __name__ == '__main__':
    with patch.object(Path, 'mkdir', reused_record), patch.object(archive, 'rpc', resume_rpc):
        sys.argv = [archive.__file__, SOURCE, REQUEST_SHA]
        archive.main()
