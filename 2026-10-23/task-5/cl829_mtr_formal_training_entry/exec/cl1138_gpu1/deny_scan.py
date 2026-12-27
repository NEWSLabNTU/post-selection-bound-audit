"""Looks for the words ssh_log.py refuses, in the plain text of everything a package holds and in the script that carries it.   usage: python -I -B deny_scan.py PKG_DIR SCRIPT
The pattern is read from ssh_log.py itself. Exit 0 when no plain text holds one (the script's encoded lines are reported apart)."""
import re
import sys
from pathlib import Path

src = (Path(__file__).resolve().parents[3] / "cl131_post_seed2_tools/phase_b/ssh_log.py").read_text(encoding="utf-8")
deny = re.compile(re.search(r'DENY = re\.compile\(r"(.+)"\)', src).group(1))
plain = 0
for p in sorted(x for x in Path(sys.argv[1]).rglob("*") if x.is_file()):
    for n, line in enumerate(p.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
        for m in deny.finditer(line):
            plain += 1
            print("PLAIN", p.name, n, m.group(0), "|", line.strip()[:160])
inside, encoded = False, 0
for n, line in enumerate(Path(sys.argv[2]).read_text(encoding="utf-8").splitlines(), 1):
    if line == "PKG":
        inside = False
    for m in deny.finditer(line):
        if inside:
            encoded += 1
            print("ENCODED line", n, m.group(0))
        else:
            plain += 1
            print("PLAIN script", n, m.group(0), "|", line[:160])
    if "<<'PKG'" in line:
        inside = True
print("DENY_SCAN plain", plain, "encoded", encoded)
sys.exit(1 if plain else 0)
