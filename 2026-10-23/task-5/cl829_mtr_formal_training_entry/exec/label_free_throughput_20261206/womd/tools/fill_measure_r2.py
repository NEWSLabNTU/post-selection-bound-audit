"""(r2: the inputs_r2 templates; supersedes fill_measure.py) Fill the real-measurement templates from an accepted input build (tooling, run on the PC before the real run).

usage: python -B fill_measure.py INPUT_SHA256 SELECTION_SHA256 OUT_DIR

- checks both templates against their bound digests;
- fills __INPUT_SHA__ / __SELECTION_SHA__ in s9 and, from the filled s9, derives the inner script's bytes exactly as
  bash writes them from the quoted here-document (each body line plus a newline) and its digest;
- fills __INNER_SHA__ in s10 with that digest (verify_throughput.py X2 compares it with HB_INNER_SHA256);
- placeholders are replaced in command lines only (comment lines keep the placeholder names);
- writes OUT_DIR/s9_measure_r1.sh, OUT_DIR/s10_verify_real_r1.sh, OUT_DIR/FILL_RECEIPT.json into a new directory.
"""
import hashlib
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
S9 = HERE / 's9_measure_r2.template.sh'
S9_SHA = '24589f6a2fb98341bf2983f6366ab7cdb2251c1cf65eb2ff3d45d9bd70187d26'
S10 = HERE / 's10_verify_real_r2.template.sh'
S10_SHA = 'ce541d23a6a0db949cfddcd4bc8521f636a1ebe920c865f950c21d5d688a74ae'
INNER_OPEN = "cat > measure_inner_r1.sh <<'CL829_WOMD_INNER'"
INNER_CLOSE = 'CL829_WOMD_INNER'
HEX64 = re.compile(r'^[0-9a-f]{64}$')


def sha(data):
    return hashlib.sha256(data).hexdigest()


def fill(text, mapping, counts):
    lines = text.split('\n')
    seen = {k: 0 for k in mapping}
    for i, line in enumerate(lines):
        if line.lstrip().startswith('#'):
            continue
        for key, value in mapping.items():
            seen[key] += line.count(key)
            line = line.replace(key, value)
        lines[i] = line
    if seen != counts:
        raise SystemExit('placeholder counts %r, bound %r' % (seen, counts))
    out = '\n'.join(lines)
    for line in out.split('\n'):
        if not line.lstrip().startswith('#') and re.search(r'__[A-Z_]+__', line):
            raise SystemExit('placeholder left: ' + line)
    return out


def main():
    input_sha, selection_sha, out_dir = sys.argv[1], sys.argv[2], Path(sys.argv[3])
    for value in (input_sha, selection_sha):
        if not HEX64.match(value):
            raise SystemExit('not a lowercase 64-hex digest: ' + value)
    raw9, raw10 = S9.read_bytes(), S10.read_bytes()
    if sha(raw9) != S9_SHA or sha(raw10) != S10_SHA:
        raise SystemExit('template digest differs from the bound value')
    if b'\r' in raw9 or b'\r' in raw10:
        raise SystemExit('CR in a template')
    s9 = fill(raw9.decode('utf-8'), {'__INPUT_SHA__': input_sha, '__SELECTION_SHA__': selection_sha},
              {'__INPUT_SHA__': 2, '__SELECTION_SHA__': 2})
    lines = s9.split('\n')
    if lines.count(INNER_OPEN) != 1 or lines.count(INNER_CLOSE) != 1:
        raise SystemExit('inner here-document markers not unique')
    a, b = lines.index(INNER_OPEN), lines.index(INNER_CLOSE)
    inner = ''.join(line + '\n' for line in lines[a + 1:b]).encode('utf-8')
    inner_sha = sha(inner)
    s10 = fill(raw10.decode('utf-8'), {'__INNER_SHA__': inner_sha}, {'__INNER_SHA__': 1})
    out_dir.mkdir(parents=False, exist_ok=False)
    files = {'s9_measure_r1.sh': s9.encode('utf-8'), 's10_verify_real_r1.sh': s10.encode('utf-8'),
             'measure_inner_r1.expected.sh': inner}
    for name, data in files.items():
        (out_dir / name).write_bytes(data)
    receipt = {'s9_template_sha256': S9_SHA, 's10_template_sha256': S10_SHA, 'input_sha256': input_sha,
               'selection_sha256': selection_sha, 'inner_sha256': inner_sha,
               'files': {name: sha(data) for name, data in files.items()}}
    text = json.dumps(receipt, indent=2, sort_keys=True) + '\n'
    (out_dir / 'FILL_RECEIPT.json').write_bytes(text.encode('utf-8'))
    sys.stdout.write(text)


if __name__ == '__main__':
    main()
