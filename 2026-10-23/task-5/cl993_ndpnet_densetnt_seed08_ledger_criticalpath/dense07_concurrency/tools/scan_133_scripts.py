"""Destructive-command scan of every script this solo run sends to 133, before any of them is sent.

Usage: python -B scan_133_scripts.py <out file (new)>
Patterns: the shared rule-12 pattern PAT of T5\\cl637_reviewer_tools_v4\\scan_session.py, taken from its source by AST
(not retyped), plus server-side patterns: root use (sudo, su, doas, uid 0), file removal or rewrite from Python
(rmtree, remove, unlink, rename, replace, truncate, write_text, write_bytes, open for writing), process signals and
starts (pkill, killall, os.kill, signal, Popen, setsid, nohup), disk and system commands (dd, mkfs, chmod, chown,
systemctl, reboot, shutdown, crontab), mkdir. Every hit is printed with file:line and the full line for a reading by
hand; the scan decides nothing by itself. The transfer07.py remote code (the string sent to 133 with python3 -c) is
scanned as its own item.
"""
import ast
import hashlib
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
T5 = HERE.parents[2]
SHARED = T5 / 'cl637_reviewer_tools_v4/scan_session.py'
SCRIPTS = ['scripts/preflight133.sh', 'scripts/read133.sh', 'scripts/launch07.sh', 'scripts/readback133.sh',
           'scripts/stop07.sh']
TRANSFER = 'tools/transfer07.py'
EXTRA = re.compile(r"\bsudo\b|\bsu\b|\bdoas\b|\buid\s*0\b|\broot\b|rmtree|\.remove\(|os\.remove|unlink|\.rename\(|"
                   r"\.replace\(|truncate|write_text|write_bytes|open\([^)]*['\"][wax]b?['\"]|\bpkill\b|\bkillall\b|"
                   r"os\.kill|\bsignal\b|Popen|\bsetsid\b|\bnohup\b|start_new_session|\bdd\b|\bmkfs|\bchmod\b|"
                   r"\bchown\b|systemctl|\breboot\b|\bshutdown\b|crontab|mkdir", re.I)


def shared_pattern():
    src = SHARED.read_text(encoding='utf-8')
    for node in ast.parse(src).body:
        if isinstance(node, ast.Assign) and getattr(node.targets[0], 'id', '') == 'PAT':
            call = node.value
            pattern = ast.literal_eval(call.args[0])  # adjacent literals are one constant after parsing
            return re.compile(pattern, re.I), hashlib.sha256(src.encode('utf-8')).hexdigest()
    raise SystemExit('PAT not found in the shared scanner')


def scan(name, lines, pat, out):
    hits = 0
    for i, line in enumerate(lines, 1):
        found = sorted(set(m.group(0).strip() for m in pat.finditer(line)) | set(m.group(0) for m in EXTRA.finditer(line)))
        if found:
            hits += 1
            out.append(f'{name}:{i} {found} :: {line.rstrip()}')
    return hits


def main():
    dest = Path(sys.argv[1])
    pat, shared_sha = shared_pattern()
    base = HERE.parent
    out = [f'shared pattern from {SHARED} sha256 {shared_sha}', f'shared PAT: {pat.pattern}', f'extra: {EXTRA.pattern}', '']
    total = 0
    for rel in SCRIPTS:
        p = base / rel
        raw = p.read_bytes()
        lines = raw.decode('utf-8').replace('\r\n', '\n').split('\n')
        out.append(f'## {rel} sha256 {hashlib.sha256(raw).hexdigest()} lines {len(lines)}')
        n = scan(rel, lines, pat, out)
        out.append(f'hits {n}')
        total += n
    src = (base / TRANSFER).read_text(encoding='utf-8')
    tree = ast.parse(src)
    remote = [ast.get_source_segment(src, n) for n in ast.walk(tree)
              if isinstance(n, ast.Assign) and getattr(n.targets[0], 'id', '') == 'code']
    out.append(f'## {TRANSFER} remote code sent to 133 (assignment to code) sha256 '
               f'{hashlib.sha256((base / TRANSFER).read_bytes()).hexdigest()} segments {len(remote)}')
    for k, seg in enumerate(remote, 1):
        n = scan(f'{TRANSFER}#code{k}', seg.split('\n'), pat, out)
        out.append(f'hits {n}')
        total += n
    out.append(f'TOTAL_HITS {total} (each is read by hand in the verdict file)')
    with open(dest, 'x', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(out) + '\n')
    print('\n'.join(out))


if __name__ == '__main__':
    main()
