"""CL720: the earlier packet r7 [C10] is read with the new packet. Check (1) r7's own digest, (2) every 'sha' claim of r7's
claims block (its bound sources, C126-C140) against the file on disk today, so that the r7 tags this review cites (C129, C133)
still name the bytes r7 bound. Prints observed and expected for every item.
usage: python -I -B check_r7_sources_cl720.py <new output file>
"""
import hashlib
import pathlib
import re
import sys

sys.stdout.reconfigure(errors='backslashreplace')
T5 = pathlib.Path(r'D:\Codex\2026-10-23\task-5')
R7 = T5/'cl703_planted_signal_consultation'/'PACKET_PLANTED_SIGNAL_r7.md'
PIN = '370026df03168abafa80c4ec28bdbd2db6a45dd48020e7a124c04246bb5be329'
out = pathlib.Path(sys.argv[1])
if out.exists():
    print('STOP: output exists')
    sys.exit(2)
lines, bad = [], []
got = hashlib.sha256(R7.read_bytes()).hexdigest()
lines.append('r7 sha | observed %s | expected %s | %s' % (got, PIN, 'MATCH' if got == PIN else 'DIFFERS'))
bad += [] if got == PIN else ['r7']
text = R7.read_text(encoding='utf-8')
block = re.search(r'```claims\n(.*?)\n```', text, re.S).group(1).splitlines()
n = 0
for row in block:
    parts = [p.strip() for p in row.split(' | ')]
    if parts[1] != 'sha':
        continue
    n += 1
    path = T5/parts[2][3:].replace('\\', '/')
    obs = hashlib.sha256(path.read_bytes()).hexdigest()
    ok = obs == parts[3]
    bad += [] if ok else [parts[0]]
    lines.append('%s sha %s | observed %s | expected %s | %s' % (parts[0], parts[2], obs, parts[3], 'MATCH' if ok else 'DIFFERS'))
lines.append('r7 sha claims checked %d; not matching %s' % (n, bad))
print('\n'.join(lines))
out.write_text('\n'.join(lines) + '\n', encoding='utf-8')
