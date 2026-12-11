"""CL436 supplement 12: context of the one failed item of records/S01_item_J.txt. A listing: it compares and judges nothing."""
import hashlib
import pathlib

S = pathlib.Path(__file__).resolve().parent.parent
T5 = S.parents[1]
record = S / 'records/S01_item_J.txt'
print('first output', hashlib.sha256(record.read_bytes()).hexdigest(), 's12/records/S01_item_J.txt')
for line in record.read_text(encoding='utf-8').splitlines():
    if line.startswith('FAIL') or line.startswith('## item J'):
        print('  ', line)
src = T5 / 'cl208_womd_train_full_data/source_readback/base_dataset.py'
b = src.read_bytes()
print('source', hashlib.sha256(b).hexdigest(), src.relative_to(T5).as_posix())
lines = b.decode('utf-8').replace('\r\n', '\n').split('\n')
for n in range(691, 709):
    print('%5d %s' % (n, lines[n - 1]))
