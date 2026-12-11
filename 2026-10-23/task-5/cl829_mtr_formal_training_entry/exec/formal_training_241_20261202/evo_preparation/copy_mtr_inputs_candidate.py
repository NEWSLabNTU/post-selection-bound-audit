"""Review candidate: copy the exact 200 registered files; keep the HDD originals."""
import hashlib
import json
import os
import shutil
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = Path('/home/thsxw/cl722_supp06_20261129/products')
TARGET = Path('/mnt/evo/thsxw/mtr_formal_241_evo_20261202/products')


def sha(path):
    digest = hashlib.sha256()
    with path.open('rb') as stream:
        for block in iter(lambda: stream.read(2**20), b''):
            digest.update(block)
    return digest.hexdigest()


def main():
    manifest_path = HERE / 'MTR_INPUT_COPY_MANIFEST.json'
    manifest = json.loads(manifest_path.read_bytes())
    assert len(manifest['files']) == manifest['file_count'] == 200
    assert sum(row['bytes'] for row in manifest['files']) == manifest['total_bytes']
    assert not TARGET.exists() and SOURCE.resolve(strict=True) == SOURCE
    assert shutil.disk_usage('/mnt/evo/thsxw').free >= manifest['total_bytes']
    TARGET.mkdir(parents=True)
    assert TARGET.resolve(strict=True) == TARGET
    started = time.monotonic()
    receipts = []
    for row in manifest['files']:
        source, target = Path(row['source']), Path(row['destination'])
        assert source.is_relative_to(SOURCE) and target.is_relative_to(TARGET)
        assert source.relative_to(SOURCE) == target.relative_to(TARGET)
        assert source.resolve(strict=True) == source and source.stat().st_size == row['bytes']
        target.parent.mkdir(parents=True, exist_ok=True)
        assert target.parent.resolve(strict=True) == target.parent
        part = Path(str(target) + '.part')
        assert not target.exists()
        with source.open('rb') as reader, part.open('xb') as writer:
            shutil.copyfileobj(reader, writer, 2**20)
            writer.flush()
            os.fsync(writer.fileno())
        assert part.stat().st_size == row['bytes'] and sha(part) == row['expected_sha256']
        part.rename(target)
        target.chmod(0o444)
        receipts.append({'path':str(target),'bytes':row['bytes'],'sha256':row['expected_sha256']})
        print('MTR_INPUT_COPIED',target,flush=True)
    result = {'manifest_sha256':sha(manifest_path),'files':receipts,
              'total_bytes':manifest['total_bytes'],'elapsed_seconds':time.monotonic()-started,
              'evo_free_bytes_after':shutil.disk_usage(TARGET).free,'source_files_retained':True}
    with (HERE / 'MTR_INPUT_COPY_RECEIPT.json').open('x') as stream:
        json.dump(result,stream,indent=2,sort_keys=True)
    print('MTR_INPUT_COPY_COMPLETE',json.dumps(result,sort_keys=True),flush=True)


if __name__ == '__main__':
    main()
