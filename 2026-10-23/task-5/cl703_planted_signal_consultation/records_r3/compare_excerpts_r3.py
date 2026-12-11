"""CL703 r3 pre-send review helper: compare every excerpt of PACKET_PLANTED_SIGNAL_r3.md section 8 with the full source line it
cites (claims block, kind 'line'), and the digests of the section-7 sources (claims kind 'sha', C61-C65; none skipped).

- r3 labels may contain ": " themselves (e.g. "AutoBot report, run table (columns: run, ...): | R-own | ..."), so the label is not
  parsed by a regex. Instead the excerpt line "- [Cxx] <label>: <text>" is split at every ": " in turn; the excerpt matches when,
  for some split, <text> with the inserted tags "[Cnn] " removed and outer whitespace stripped equals the cited source line with its
  line break removed and outer whitespace stripped. The label used is printed.
- Also reports, per line claim, whether the claims block's own "contains" text is in the cited line.
Derived from records/compare_excerpts_cl703.py (1e5bf701): packet, pin and section changed; label split made robust.
usage: python -I -B compare_excerpts_r3.py <new output file>
"""
import hashlib
import pathlib
import re
import sys

sys.stdout.reconfigure(errors='backslashreplace')
T5 = pathlib.Path(r'D:\Codex\2026-10-23\task-5')
PACKET = T5/'cl703_planted_signal_consultation'/'PACKET_PLANTED_SIGNAL_r3.md'
out = pathlib.Path(sys.argv[1])
if out.exists():
    print('STOP: output exists')
    sys.exit(2)
text = PACKET.read_text(encoding='utf-8')
assert hashlib.sha256(PACKET.read_bytes()).hexdigest() == 'a5a18805504597570071f5503aa6c38bd03908ee5f45bdb1373ad05f2e726736'
excerpts = {}
for line in text.split('\n## 8 ', 1)[1].split('```claims', 1)[0].splitlines():
    m = re.match(r'^- \[(C\d+)\] (.*)$', line)
    if m:
        excerpts[m.group(1)] = m.group(2)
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
        body = excerpts.get(cid, '')
        label, ok = None, False
        starts = [m.start() for m in re.finditer(': ', body)]
        for s in starts:
            cleaned = re.sub(r'\[C\d+\] ', '', body[s + 2:]).strip()
            if cleaned == source:
                label, ok = body[:s], True
                break
        if not ok:
            bad.append(cid)
            first_label = body[:starts[0]] if starts else ''
            cleaned = re.sub(r'\[C\d+\] ', '', body[starts[0] + 2:] if starts else body).strip()
            first = next((i for i, (a, b) in enumerate(zip(cleaned, source)) if a != b), min(len(cleaned), len(source)))
            detail = ' | no split matches; at first split (label %r) first difference at char %d: excerpt %r / source %r' % (
                first_label, first, cleaned[first:first + 30], source[first:first + 30])
        else:
            detail = ' | label %r' % label
        lines.append('%s line %s:%d | claim text in line: %s | excerpt == full source line: %s%s'
                     % (cid, parts[2].strip(), number, want in source, ok, detail))
lines.append('excerpts in section 8: %d; line claims: %d; sha claims: %d; not matching: %s'
             % (len(excerpts), sum(1 for p in claims if p[1].strip() == 'line'), sum(1 for p in claims if p[1].strip() == 'sha'), bad))
print('\n'.join(lines))
out.write_text('\n'.join(lines) + '\n', encoding='utf-8')
