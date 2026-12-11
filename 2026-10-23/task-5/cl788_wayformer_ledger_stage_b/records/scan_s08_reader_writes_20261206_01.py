"""Static check for plan row A6 (nothing written on 142): the reader program and the bash lines around it.

Python part (AST of the reader file, or of the program embedded in the 142 script):
  - open() only with a literal mode "rb" or "r";
  - no call to a writing method or function (write_bytes, write_text, mkdir, makedirs, touch, rename,
    replace on a path, unlink, remove, rmdir, symlink_to, hardlink_to, link_to, chmod, utime, truncate,
    os.open, os.write, os.system, os.popen, np.save, np.savez, np.savez_compressed, np.savetxt, tofile);
  - no import of tempfile, shutil, subprocess, sqlite3, pickle or logging;
  - zipfile.ZipFile only with a single positional argument (read mode);
  - no print(..., file=...).
Bash part (142 script only, outside the PROG variable): no ">" redirection, no "tee", no heredoc "<<".

usage: python -I -B scan_s08_reader_writes_20261206_01.py FILE [FILE ...]
A .sh file is split at PROG='...'; a .py file is scanned as Python. Exit 0 when every file is clean.
"""
import ast
from pathlib import Path
import re
import sys

WRITE_ATTRS = {'write_bytes', 'write_text', 'mkdir', 'makedirs', 'touch', 'rename', 'unlink', 'remove', 'rmdir',
               'symlink_to', 'hardlink_to', 'link_to', 'chmod', 'utime', 'truncate', 'save', 'savez',
               'savez_compressed', 'savetxt', 'tofile', 'system', 'popen', 'mkfifo', 'mknod', 'link', 'symlink'}
OS_ONLY = {'open', 'write', 'replace'}
BAD_IMPORTS = {'tempfile', 'shutil', 'subprocess', 'sqlite3', 'pickle', 'logging'}


def scan_python(text, label):
    findings = []
    tree = ast.parse(text)
    for node in ast.walk(tree):
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            names = [a.name.split('.')[0] for a in node.names] if isinstance(node, ast.Import) else [
                (node.module or '').split('.')[0]]
            for n in names:
                if n in BAD_IMPORTS:
                    findings.append(f'{label}:{node.lineno} import {n}')
        if not isinstance(node, ast.Call):
            continue
        f = node.func
        if isinstance(f, ast.Name) and f.id == 'open':
            mode = node.args[1] if len(node.args) > 1 else next((k.value for k in node.keywords if k.arg == 'mode'), None)
            if not (isinstance(mode, ast.Constant) and mode.value in ('rb', 'r')):
                findings.append(f'{label}:{node.lineno} open() without literal read mode')
        if isinstance(f, ast.Attribute):
            owner = f.value.id if isinstance(f.value, ast.Name) else None
            if f.attr in WRITE_ATTRS:
                findings.append(f'{label}:{node.lineno} call .{f.attr}()')
            if owner == 'os' and f.attr in OS_ONLY:
                findings.append(f'{label}:{node.lineno} call os.{f.attr}()')
            if f.attr == 'ZipFile' and (len(node.args) != 1 or node.keywords):
                findings.append(f'{label}:{node.lineno} ZipFile with more than one argument')
        if isinstance(f, ast.Name) and f.id == 'print' and any(k.arg == 'file' for k in node.keywords):
            findings.append(f'{label}:{node.lineno} print(file=...)')
    return findings


def scan_bash(lines, label):
    findings = []
    for number, line in lines:
        stripped = line.strip()
        if stripped.startswith('#') or not stripped:
            continue
        cleaned = stripped.replace('</dev/null', '')
        if '>' in cleaned:
            findings.append(f'{label}:{number} bash redirection ">"')
        if re.search(r'\btee\b', cleaned) or '<<' in cleaned:
            findings.append(f'{label}:{number} bash tee or heredoc')
    return findings


def scan_file(path):
    text = Path(path).read_text(encoding='ascii')
    if path.endswith('.py'):
        return scan_python(text, path)
    head, rest = text.split("PROG='", 1)
    program, tail = rest.split("'\n", 1)
    head_lines = list(enumerate(head.splitlines(), 1))
    offset = head.count('\n') + program.count('\n') + 1
    tail_lines = [(offset + i, s) for i, s in enumerate(tail.splitlines(), 1)]
    return scan_python(program, path + ':PROG') + scan_bash(head_lines + tail_lines, path)


def main(paths):
    total = []
    for p in paths:
        found = scan_file(p)
        print('SCAN', p, 'findings', len(found), flush=True)
        for f in found:
            print('  FINDING', f, flush=True)
        total += found
    print('SCAN_RESULT', 'CLEAN' if not total else 'FINDINGS', len(total), flush=True)
    return 0 if not total else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
