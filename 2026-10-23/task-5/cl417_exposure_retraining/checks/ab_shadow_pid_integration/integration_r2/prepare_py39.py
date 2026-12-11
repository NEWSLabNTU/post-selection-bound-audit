"""Create an additional 3.9-compatible shadow candidate from fixed local bytes."""

import difflib
import hashlib
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
OUT = HERE / 'py39'
INPUTS = {
    'shadow_proc.py': 'de1c3fbd26a34c9932dddaa9241ebe55a1b79a778358f551071c807e068dff4f',
    'job_formal_local.py': '76528cf656a4fb318655f841a3497572103b81d84a8a43babcba78d2a764eef0',
    'verify_consumers.py': '28bb08daeac41b02c2ab24740d87746d6d8ba524d27019fea8e87bc81b05c84c',
    'code_pins.json': '6e4e494f0ea317e614935bcd1b50e00724cff76351692092b18b9128f82fdc2b',
}


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def replace(source, old, new):
    if source.count(old) != 1:
        raise ValueError(f'one exact compatibility anchor required: {old}')
    return source.replace(old, new, 1)


def write(out, text):
    raw = text.encode()
    with out.open('xb') as file:
        file.write(raw)
    return digest(raw)


def changed(source, revised, name, hashes):
    compile(revised, name, 'exec')
    hashes[name] = write(OUT / name, revised)
    delta = ''.join(difflib.unified_diff(source.splitlines(True), revised.splitlines(True),
                                         fromfile='integration_r2/' + name, tofile='py39/' + name))
    hashes[name + '.diff'] = write(OUT / (name + '.diff'), delta)


def main():
    sources = {}
    for name, want in INPUTS.items():
        raw = (HERE / name).read_bytes()
        if digest(raw) != want:
            raise ValueError(f'compatibility input changed: {name}')
        sources[name] = raw.decode().replace('\r\n', '\n')
    OUT.mkdir()
    hashes = {}
    src = sources['shadow_proc.py']
    changed(src, replace(src, 'from contextlib import contextmanager',
                         'from __future__ import annotations\n\nfrom contextlib import contextmanager'), 'shadow_proc.py', hashes)
    src = sources['job_formal_local.py']
    new = replace(src, '        for (_, claim), original_line in zip(closed, target_lines, strict=True):',
                  '        if len(closed) != len(target_lines):\n'
                  '            raise ValueError("raw rows and attributed rows do not align")\n'
                  '        for (_, claim), original_line in zip(closed, target_lines):')
    changed(src, new, 'job_formal_local.py', hashes)
    src = sources['verify_consumers.py']
    new = replace(src, "HERE.parent / 'shadow_links.py'", "HERE.parent.parent / 'shadow_links.py'")
    changed(src, new, 'verify_consumers.py', hashes)
    pins = json.loads(sources['code_pins.json'])
    pins['job_formal_local.py'] = hashes['job_formal_local.py']
    hashes['code_pins.json'] = write(OUT / 'code_pins.json', json.dumps(pins, sort_keys=True, indent=2) + '\n')
    print(json.dumps(hashes, sort_keys=True))


if __name__ == '__main__':
    main()
