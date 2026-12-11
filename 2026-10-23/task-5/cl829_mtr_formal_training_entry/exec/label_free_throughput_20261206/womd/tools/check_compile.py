"""Syntax check of named Python files (compile only, no import, no bytecode written).

usage: python -B check_compile.py OUT_RECORD FILE [FILE ...]
Writes one line per file (sha256, OK or the SyntaxError) to OUT_RECORD (must not exist) and prints it.
"""
import hashlib
import sys
from pathlib import Path


def main():
    out = Path(sys.argv[1])
    if out.exists():
        raise SystemExit('record exists: %s' % out)
    lines = []
    for name in sys.argv[2:]:
        data = Path(name).read_bytes()
        digest = hashlib.sha256(data).hexdigest()
        try:
            compile(data, name, 'exec', dont_inherit=True)
            lines.append('%s %s OK' % (digest, name))
        except SyntaxError as exc:
            lines.append('%s %s SYNTAX_ERROR line %s: %s' % (digest, name, exc.lineno, exc.msg))
    text = '\n'.join(lines) + '\n'
    out.write_text(text, encoding='utf-8')
    sys.stdout.write(text)


if __name__ == '__main__':
    main()
