"""Produce a new immutable archival-only package and its finite serial launcher."""
import ast
import difflib
import hashlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
OLD = HERE.parent


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def main():
    before = (OLD / 'observed/mtr_runtime.py').read_bytes()
    assert sha(before) == '79049d728e6cbf13a0a49c5eb5dff508016b128c1a35cf2863b4416f2d09514a'
    start = before.index(b'def publish_replica(checkpoint, ctx):')
    after = before[:start] + (HERE / 'mounted_publisher.pyfrag').read_bytes()
    ast.parse(after)
    (HERE / 'mtr_runtime.py').write_bytes(after)
    (HERE / 'NAS_ARCHIVE_RETRY.diff').write_bytes(''.join(difflib.unified_diff(
        before.decode().splitlines(True), after.decode().splitlines(True),
        fromfile='a0005/mtr_runtime.py', tofile='a0006/mtr_runtime.py')).encode())
    driver = (OLD / 'run_three_seeds_nas.py').read_text(encoding='utf8')
    driver = driver.replace("ROOT / 'evo_nas_20261205'", "ROOT / 'evo_nas_retry_20261205'")
    driver = driver.replace("ROOT / 'formal_training_nas_20261205'", "ROOT / 'formal_training_nas_retry_20261205'")
    # A transient NAS metadata failure after epoch 40 must not restart the seed.
    line = "        completed = complete_chain(document, Path(fields['output_dir']['value']))"
    assert driver.count(line) == 1
    driver = driver.replace(line, '''        while True:
            try:
                completed = complete_chain(document, Path(fields['output_dir']['value']))
                break
            except OSError as exc:
                print('CL829_NAS_FINAL_RECEIPT_WAIT', utc(), repr(exc), flush=True)
            except RuntimeError as exc:
                if not str(exc).startswith('NAS replica or native readback receipt is absent:'):
                    raise
                print('CL829_NAS_FINAL_RECEIPT_WAIT', utc(), repr(exc), flush=True)
            time.sleep(300)''')
    ast.parse(driver)
    (HERE / 'run_three_seeds_nas.py').write_bytes(driver.encode())
    print('runtime_sha256', sha(after))
    print('driver_sha256', sha(driver.encode()))


if __name__ == '__main__':
    main()
