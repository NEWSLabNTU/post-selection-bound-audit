"""CL689 pre-send review helper: compare every excerpt of PACKET_DIRECTION_READING_r4.md section 9 with the full source line it
cites (claims block, kind 'line'), and the digests of the section-8 sources (claims kind 'sha').

- Excerpt text = the part after "- [Cxx] <label>: "; tags "[Cnn] " that the packet says the assembling script inserted inside an
  excerpt are removed before comparing. Source line = the cited line, with the line break removed and outer whitespace stripped.
- Digests: C61-C66 and C71 are hashed. C72 (T5\\cl686_design_r8\\theta_bands_cl686.py) is NOT opened: the dispatch exempts only
  the one script output file of cl686 (C71); C72 is listed as skipped. Derived from records/compare_excerpts_cl689.py (3eccfc67) for r4.
usage: python -I -B compare_excerpts_cl689.py <new output file>
"""
import hashlib
import pathlib
import re
import sys

sys.stdout.reconfigure(errors='backslashreplace')
T5 = pathlib.Path(r'D:\Codex\2026-10-23\task-5')
PACKET = T5/'cl689_direction_reading_consultation'/'PACKET_DIRECTION_READING_r4.md'
SKIP = {'C72'}
out = pathlib.Path(sys.argv[1])
if out.exists():
    print('STOP: output exists')
    sys.exit(2)
text = PACKET.read_text(encoding='utf-8')
assert hashlib.sha256(PACKET.read_bytes()).hexdigest() == '368fbaa310355aaeb87ebfd19a6c105fd2ac44d1b8e167dec491769952be6118'
excerpts = {}
for line in text.split('## 9 ', 1)[1].split('```claims', 1)[0].splitlines():
    m = re.match(r'^- \[(C\d+)\] ([^:]+): (.*)$', line)
    if m:
        excerpts[m.group(1)] = (m.group(2), m.group(3))
claims = [row.split(' | ') for row in re.search(r'```claims\n(.*?)\n```', text, re.S).group(1).splitlines()]
lines, bad = [], []
for parts in claims:
    cid, kind = parts[0].strip(), parts[1].strip()
    path = T5/parts[2].strip()[3:].replace('\\', '/')
    if kind == 'sha':
        if cid in SKIP:
            lines.append('%s sha %s | SKIPPED (not opened; dispatch section 2)' % (cid, parts[2].strip()))
            continue
        got = hashlib.sha256(path.read_bytes()).hexdigest()
        ok = got == parts[3].strip()
        bad += [] if ok else [cid]
        lines.append('%s sha %s | observed %s | expected %s | %s' % (cid, parts[2].strip(), got, parts[3].strip(), 'MATCH' if ok else 'DIFFERS'))
    elif kind == 'line':
        number = int(parts[3])
        source = path.read_text(encoding='utf-8').splitlines()[number - 1].strip()
        label, excerpt = excerpts[cid]
        cleaned = re.sub(r'\[C\d+\] ', '', excerpt).strip()
        ok = cleaned == source
        if not ok:
            bad.append(cid)
            first = next((i for i, (a, b) in enumerate(zip(cleaned, source)) if a != b), min(len(cleaned), len(source)))
            detail = ' | first difference at char %d: excerpt %r / source %r | lengths %d / %d' % (
                first, cleaned[first:first + 30], source[first:first + 30], len(cleaned), len(source))
        else:
            detail = ''
        lines.append('%s line %s:%d (%s) | excerpt == full source line: %s%s' % (cid, parts[2].strip(), number, label, ok, detail))
lines.append('excerpts in section 9: %d; line claims: %d; sha claims: %d (skipped %s); not matching: %s'
             % (len(excerpts), sum(1 for p in claims if p[1].strip() == 'line'), sum(1 for p in claims if p[1].strip() == 'sha'),
                sorted(SKIP), bad))
print('\n'.join(lines))
out.write_text('\n'.join(lines) + '\n', encoding='utf-8')
