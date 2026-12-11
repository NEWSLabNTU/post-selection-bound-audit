import json
import sys
from pathlib import Path

def check(base, previous, current):
    files = lambda root: {p.relative_to(root) for p in root.rglob('*') if p.is_file()}
    reading = Path('supp07_readings.json')
    old = files(base)
    assert {Path('DONE.json'), Path('MANIFEST.json')} <= old
    assert files(current) == old | {reading}
    for name in sorted(old):
        equal = (base / name).read_bytes() == (current / name).read_bytes()
        print(name, 'byte_equal', equal, 'expected True')
        assert equal
    equal = json.loads((previous / reading).read_bytes()) == json.loads((current / reading).read_bytes())
    print('all reading values equal', equal, 'expected True')
    assert equal

if __name__ == '__main__':
    check(*map(Path, sys.argv[1:]))
