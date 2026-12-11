"""CL703 pre-send review helper: compare every excerpt of PACKET_PLANTED_SIGNAL_r2.md section 8 with the full source line it
cites (claims block, kind 'line'), and the digests of the section-7 sources (claims kind 'sha', C61-C65; none skipped).

- Excerpt text = the part after "- [Cxx] <label>: "; tags "[Cnn] " that the packet says the assembling script inserted inside an
  excerpt are removed before comparing. Source line = the cited line, with the line break removed and outer whitespace stripped.
- Also reports, per line claim, whether the claims block's own "contains" text is in the cited line.
Derived from cl689 records_r4/compare_excerpts_r4.py (eb5e8bc4): packet, section number and pin changed; no skip list.
usage: python -I -B compare_excerpts_cl703.py <new output file>
"""
import hashlib
import pathlib
import re
import sys

sys.stdout.reconfigure(errors='backslashreplace')
T5 = pathlib.Path(r'D:\Codex\2026-10-23\task-5')
PACKET = T5/'cl703_planted_signal_consultation'/'PACKET_PLANTED_SIGNAL_r2.md'
out = pathlib.Path(sys.argv[1])
if out.exists():
    print('STOP: output exists')
    sys.exit(2)
text = PACKET.read_text(encoding='utf-8')
assert hashlib.sha256(PACKET.read_bytes()).hexdigest() == '5bf5dc516136b6f0911b8bfe4b7dda1c02c4ff885b4b3cdbade6b4fe18dd96b2'
excerpts = {}
for line in text.split('## 8 ', 1)[1].split('```claims', 1)[0].splitlines():
    m = re.match(r'^- \[(C\d+)\] ([^:]+): (.*)$', line)
    if m:
        excerpts[m.group(1)] = (m.group(2), m.group(3))
claims = [row.split(' | ') for row in re.search(r'```claims\n(.*?)\n```', text, re.S).group(1).splitlines()]
lines, bad = [], []
for parts in claims:
    cid, kind = parts[0].strip(), parts[1].strip()
    path = T5/parts[2].strip()[3:].replace('\\', '/')
    if kind == 'sha':
        got = hashlib.sha256(path.read_bytes()).hexdigest()
        ok = got == parts[3].strip()
        bad += [] if ok else [cid]
        lines.append('%s sha %s | observed %s | expected %s | %s' % (cid, parts[2].strip(), got, parts[3].strip(), 'MATCH' if ok else 'DIFFERS'))
    elif kind == 'line':
        number = int(parts[3])
        source = path.read_text(encoding='utf-8').splitlines()[number - 1].strip()
        want = re.fullmatch(r'contains "(.*)"', parts[4].strip()).group(1)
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
        lines.append('%s line %s:%d (%s) | claim text in line: %s | excerpt == full source line: %s%s'
                     % (cid, parts[2].strip(), number, label, want in source, ok, detail))
lines.append('excerpts in section 8: %d; line claims: %d; sha claims: %d; not matching: %s'
             % (len(excerpts), sum(1 for p in claims if p[1].strip() == 'line'), sum(1 for p in claims if p[1].strip() == 'sha'), bad))
print('\n'.join(lines))
out.write_text('\n'.join(lines) + '\n', encoding='utf-8')
