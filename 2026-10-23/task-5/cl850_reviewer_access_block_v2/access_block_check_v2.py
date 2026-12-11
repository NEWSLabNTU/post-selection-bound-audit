#!/usr/bin/env python3
"""Reviewer tool v2: access_block_check (cl834) plus one check on what a RUN script's own folder names.

Why (2026-12-01 15:27, CL849): I bound c827_go/p14_small_native_cl562.py as RUN and put
T5\\cl149_seed2_usability_gate under FORBID. The script reads the path from its plan file
(p14_small_payload_cl562/PLAN.json, key formal_log) and copies the whole file. v1 scans only string
literals in the RUN script, so it passed. Codex caught it; I had read run_f3.py and lines 60-141 of the
driver, not the lines that read the plan.

Added check: for every RUN entry, every .py/.json/.txt/.sh/.ps1 file under the RUN script's folder
(recursive, files up to 2 MB) is scanned for absolute paths (Windows drive paths, with single or doubled
backslashes, and /home, /mnt, /tmp paths). Any such path that falls under a FORBID entry (T5\\ is expanded
to the task-5 root) is refused, with the file and line. Everything v1 does is unchanged and runs first.
A named path the reviewer traced and found not to be accessed is accepted only by an entry
NAMED-OK | <host> | <T5-relative file>:<line>   # reason with the file:line that overrides or guards it

usage: python3 access_block_check_v2.py --t5 <T5 root> <file.md> [...]
"""
import re
import subprocess
import sys
from pathlib import Path

T5_WIN = 'D:/Codex/2026-10-23/task-5'
V1 = Path(__file__).resolve().parents[1] / 'cl834_reviewer_dispatch_conflict_check' / 'access_block_check.py'
WIN = re.compile(r'[A-Za-z]:(?:\\\\|\\|/)[^"\'\s,;)\]}]+')
POSIX = re.compile(r'(?<![\w.])(/(?:home|mnt|tmp3?)/[^"\'\s,;)\]}]+)')
SUFFIXES = {'.py', '.json', '.txt', '.sh', '.ps1'}


def norm(p):
    p = p.replace('\\\\', '/').replace('\\', '/').rstrip('/')
    if p.upper().startswith('T5/'):
        p = T5_WIN + p[2:]
    return p.casefold() if re.match(r'[A-Za-z]:/', p) else p


def under(child, parent):
    c, p = norm(child), norm(parent)
    return c == p or c.startswith(p + '/')


def entries(files):
    out = []
    for f in files:
        fence = None
        for n, line in enumerate(Path(f).read_text(encoding='utf-8').splitlines(), 1):
            if line.startswith('```'):
                fence = line[3:].strip() if fence is None else None
                continue
            if fence == 'access' and line.strip():
                kind, host, path = [x.strip() for x in line.split('#')[0].split('|')][:3]
                out.append((kind, host, path))
    return out


def main():
    args = sys.argv[1:]
    t5 = Path(args[args.index('--t5') + 1])
    files = [a for i, a in enumerate(args) if a != '--t5' and (i == 0 or args[i - 1] != '--t5')]
    v1 = subprocess.run([sys.executable, str(V1)] + args, capture_output=True, text=True)
    sys.stdout.write(v1.stdout)
    bad = 1 if v1.returncode else 0
    es = entries(files)
    forbid = [(h, p) for k, h, p in es if k == 'FORBID']
    named_ok = {norm(p) for k, h, p in es if k == 'NAMED-OK'}
    for kind, host, script in es:
        if kind != 'RUN':
            continue
        rel = script[3:] if script.startswith('T5\\') else script
        folder = (t5 / rel.replace('\\', '/')).parent
        for f in sorted(folder.rglob('*')):
            if not f.is_file() or f.suffix.lower() not in SUFFIXES or f.stat().st_size > 2_000_000:
                continue
            for n, line in enumerate(f.read_text(encoding='utf-8', errors='replace').splitlines(), 1):
                for path in WIN.findall(line) + POSIX.findall(line):
                    for h, p in forbid:
                        if under(path, p):
                            where = norm(str(f.relative_to(t5))) + ':' + str(n)
                            if where in named_ok:
                                print(f'OK NAMED {where} names {path} under FORBID {p}; reviewer traced it (NAMED-OK)')
                                continue
                            bad += 1
                            print(f'REFUSE RUN {script}: {f.relative_to(t5)}:{n} names {path}, under FORBID {p} ({h})')
    print(f'SUMMARY_V2 refusals={bad}')
    raise SystemExit(1 if bad else 0)


if __name__ == '__main__':
    main()
