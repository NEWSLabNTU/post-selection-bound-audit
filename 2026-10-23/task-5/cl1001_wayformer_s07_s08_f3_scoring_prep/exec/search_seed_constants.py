"""CL1001 P1 step b: search every file of a bundle (all file types, bytes) for seed-bound constants.
usage: search_seed_constants.py SOURCES_JSON_OR_DIR OUTPUT_JSON
SOURCES_JSON = records/BUNDLE_SOURCES_06.json (06 bundle at its PC sources) or a bundle directory.
Prints every hit with file, line number and the line (truncated); writes OUTPUT_JSON (new file)."""
import json
import re
import sys
from pathlib import Path

PATTERNS = {
    'seed_any_2026100x': rb'2026100[0-9]',
    'short_1006_1007_1008': rb'(?<![0-9])100[678](?![0-9])',
    'tag_s06_s07_s08': rb'[sS]0[678](?![0-9])',
    'tag__06__07__08': rb'(?<![0-9a-zA-Z])_?0[678]_',
    'ckpt06_aee1b31c': rb'aee1b31ce302',
    'ckpt07_1ed3f76a': rb'1ed3f76a4214',
    'ckpt08_112099a1': rb'112099a1fc6f',
    'formal06_0010142d': rb'0010142df508',
    'formal07_e1ff1f45': rb'e1ff1f4510f1',
    'formal08_23f2999d': rb'23f2999d931a',
    'cert06_f695e726': rb'f695e7267eb4',
    'rank06_bed878e8': rb'bed878e8b237',
    'b10_06_a4f2445a': rb'a4f2445a014d',
    'packing06_03cc9b95': rb'03cc9b95659f',
    'disp06_7facdba8': rb'7facdba8f6e3',
    'groups06_9fad0f67': rb'9fad0f6727af',
    'a1_06_5b9acfa2': rb'5b9acfa2865f',
    'ident06_e20e418b': rb'e20e418b8c7f',
    'production_root': rb'cl812_s0[0-9]_(?:rehearsal|production)_0[0-9]',
}


def files(arg):
    p = Path(arg)
    if p.is_dir():
        return {str(f.relative_to(p)).replace('\\', '/'): f for f in sorted(p.rglob('*')) if f.is_file()}
    rows = json.loads(p.read_bytes())
    return {k: Path(v['source']) for k, v in rows.items() if v['source']}


def main():
    hits = []
    targets = files(sys.argv[1])
    for name, path in targets.items():
        data = path.read_bytes()
        for label, pat in PATTERNS.items():
            for m in re.finditer(pat, data):
                line_no = data.count(b'\n', 0, m.start()) + 1
                start = data.rfind(b'\n', 0, m.start()) + 1
                end = data.find(b'\n', m.end())
                line = data[start:end if end >= 0 else len(data)]
                text = line.decode('utf-8', 'backslashreplace')
                hits.append(dict(file=name, pattern=label, line=line_no, match=m.group().decode('latin-1'), text=text[:240]))
    sys.stdout.reconfigure(errors='backslashreplace')
    for h in hits:
        print(f"HIT {h['file']}:{h['line']} [{h['pattern']}] {h['match']} | {h['text']}")
    print('FILES', len(targets), 'HITS', len(hits))
    with open(sys.argv[2], 'x', encoding='utf-8') as out:
        json.dump(dict(files=sorted(targets), hits=hits), out, indent=1)


if __name__ == '__main__':
    main()
