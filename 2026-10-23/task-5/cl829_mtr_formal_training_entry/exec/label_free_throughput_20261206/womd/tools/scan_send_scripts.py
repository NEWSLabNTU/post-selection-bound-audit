"""Scan scripts that will be sent through ssh_log.py with ssh_log.py's own DENY and RM rules (tooling, before sending).

usage: python -B scan_send_scripts.py OUT_RECORD FILE [FILE ...]
"""
import hashlib
import sys
from pathlib import Path

T5 = Path(__file__).resolve().parents[5]
sys.path.insert(0, str(T5 / 'cl131_post_seed2_tools/phase_b'))
import ssh_log  # noqa: E402


def main():
    out = Path(sys.argv[1])
    if out.exists():
        raise SystemExit('record exists')
    lines = []
    for name in sys.argv[2:]:
        data = Path(name).read_bytes()
        text = data.decode('utf-8', 'replace')
        deny = [m.group(0) for m in ssh_log.DENY.finditer(text)]
        bad_rm = [m for m in ssh_log.RM.findall(text)
                  if not all(any(t.startswith(p) for p in ssh_log.ALLOWED_RM) for t in m.split()[1:] if not t.startswith('-'))]
        crlf = b'\r\n' in data
        lines.append('%s %s deny=%r rm=%r crlf=%s' % (hashlib.sha256(data).hexdigest(), name, deny, bad_rm, crlf))
    text = '\n'.join(lines) + '\n'
    out.write_text(text, encoding='utf-8')
    sys.stdout.write(text)


if __name__ == '__main__':
    main()
