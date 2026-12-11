r"""CL807 dispatch 46d78c38 section 1 step 4, seed 08: derive the seed-08 merge + S5 starter and its status reader from
the seed-07 ones (start_s07_merge_s5_142.sh 064da490, read_s07_merge_status_142.sh 3b01bfaa) by exact, counted
replacements, as derive_s08_launchers.py (48a7c74d) did for the launch scripts. Plan 99f6dbe6.

Pins: WAVE 8d718771 -> df238b6f; entry run_cl807_s07.py ee117286 -> run_cl807_s08.py 0545e0fb; tools/s5_compare.py
642e076f (seed-07 wording) -> 51e3ff71 (seed-08 wording, derived by derive_s08_code.py). Tokens: s07 -> s08,
S07 -> S08, "seed 07" -> "seed 08", plan b6928f96 -> 99f6dbe6. The S5 reference stays seed 06's r4_scopefix_a03/records
(read-only). Afterwards no seed-07 token or pin may remain and each file keeps its line count.
usage: python -I -B derive_s08_merge_launchers.py
"""
from hashlib import sha256
from pathlib import Path

R = Path(__file__).resolve().parent
WAVE = ('8d718771c42098519e62c25e5d19c2fb0c2a750d3e28fdb0ba2e762952176e48',
        'df238b6f0d7b119aa1b567859d988041f6d17275dc6af85d098b8b7e6b5fae16')
ENTRY = ('ee11728638acb624e1f75d73220f4fbd5c4e4719f5210c651f8e3caac6fe0722',
         '0545e0fb192c632cdf972b77ce2440029825d2848f3c754d86564ade27240741')
S5 = ('642e076faa33a21821bbd2c97216babc04dd592804f0b765da58efb66e5fbfd3',
      '51e3ff71084bb406c664800c0d54de79cfccf268ac571ff92c7cab51688d1ba5')
PLAN = ('b6928f96', '99f6dbe6')
SPECS = [
    ('start_s07_merge_s5_142.sh', '064da490169943cb0b9f8488767ed8317544b18475b8d4e4bd630f7b0294d5e0',
     [(*WAVE, 1), (*ENTRY, 1), (*S5, 1), (*PLAN, 1), ('s07', 's08', 5), ('S07', 'S08', 1), ('seed 07', 'seed 08', 1)]),
    ('read_s07_merge_status_142.sh', '3b01bfaace074fb3b8a26d5d49c5d94db232d46a4b949b3499623c5584bd0e19',
     [('s07', 's08', 3), ('seed 07', 'seed 08', 1)]),
]
LEFTOVER = ['s07', 'S07', 'seed 07', 'seed-07', PLAN[0], WAVE[0], ENTRY[0], S5[0]]


def main():
    out = []
    for name, want, edits in SPECS:
        raw = (R / name).read_bytes()
        if sha256(raw).hexdigest() != want:
            raise SystemExit(f'source digest differs: {name}')
        text = raw.decode('utf-8')
        for old, new, count in edits:
            found = text.count(old)
            if found != count:
                raise SystemExit(f'{name}: expected {count} occurrence(s), found {found}: {old[:70]!r}')
            text = text.replace(old, new)
        left = [t for t in LEFTOVER if t in text]
        if left or text.count('\n') != raw.decode('utf-8').count('\n'):
            raise SystemExit(f'{name}: seed-07 token left {left} or line count changed')
        target = R / name.replace('s07', 's08')
        if target.exists():
            raise SystemExit(f'target exists: {target.name}')
        out.append((name, target, text.encode('utf-8'), len(edits)))
    for name, target, data, n in out:
        with target.open('xb') as handle:
            handle.write(data)
        print('DERIVED', target.name, sha256(data).hexdigest(), len(data), 'from', name, 'edits', n)


if __name__ == '__main__':
    main()
