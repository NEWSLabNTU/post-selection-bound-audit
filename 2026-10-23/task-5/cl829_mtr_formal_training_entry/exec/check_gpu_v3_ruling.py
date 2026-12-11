"""Check the exact incoming ruling and all of its local byte and line bindings."""
import hashlib
import re
from pathlib import Path, PureWindowsPath

root = Path(__file__).resolve().parents[2]
name = 'RULING_CL829_CPU_ACCEPT_GPU_V2_REVISE'
folder = root / 'cl858_handoff_wayformer_review_4/gate_cl829_v2'
raw = (folder / (name + '.md')).read_bytes()
sha = hashlib.sha256(raw).hexdigest()
expected = 'fc4c117f8596e1dd3c98fe36ccaf9be78dbab0605474190d31e299f9c7fdbf1a'
passes = [path.name for path in folder.glob('CLAIMS_' + name + '*.txt')
          if (lines := path.read_text(encoding='utf-8-sig').splitlines())[-1:] == ['RESULT: PASS']
          and 'draft sha256 after fill: ' + sha in lines]
print('RULING', sha, 'expected', expected, 'receipts', passes)
assert sha == expected and len(passes) == 1
for line in raw.decode('utf-8-sig').split('```claims', 1)[1].split('```', 1)[0].strip().splitlines():
    label, kind, claim, *args = [item.strip() for item in line.split('|')]
    if kind == 'nocode':
        continue
    source = root.joinpath(*PureWindowsPath(claim).parts[1:]).resolve(strict=True)
    assert source.is_relative_to(root)
    if kind == 'line':
        actual = source.read_text(encoding='utf-8-sig').splitlines()[int(args[0]) - 1]
        expected = re.fullmatch(r'contains "(.*)"', args[1])[1]
        good = expected in actual
    else:
        assert kind in ('sha', 'exec')
        actual, expected = hashlib.sha256(source.read_bytes()).hexdigest(), args[0]
        good = actual == expected
    print(label, actual, 'expected', expected, 'MATCH' if good else 'MISMATCH')
    assert good
print('GPU_V3_RULING_STEP0 PASS')
