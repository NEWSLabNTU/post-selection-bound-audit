"""Stand-in for one server in the PC rehearsal: takes the same command line as ssh.exe or ssh_log.py, runs the real script or program it receives, with the server paths replaced by folders of
the rehearsal. usage: fake_host.py HOST WORLD (bash -s | /usr/bin/python3 -I -B - ARGS | --script FILE --timeout N)
WORLD/DOWN_<host>: that many next calls do nothing and fail. WORLD/LOST_<host>: that many next calls do their work, the answer is lost. WORLD/BEFORE_<host>: a program run once before the call."""
import subprocess
import sys
from pathlib import Path

host, world, rest = sys.argv[1], Path(sys.argv[2]), sys.argv[3:]
MAP = (("/home/thsxw/labdrive_home", "nas"), ("/home/thsxw/mtr_formal_241", "241"), ("/mnt/wd/thsxw", "139"), ("/var/tmp", "133"))


def here(text):
    for a, b in MAP:
        text = text.replace(a, (world / b).as_posix())
    return text


def counted(name):
    p = world / ("%s_%s" % (name, host))
    n = int(p.read_text()) if p.exists() else 0
    if n:
        p.write_text(str(n - 1))
    return n > 0


data = Path(rest[1]).read_bytes() if rest[0] == "--script" else sys.stdin.buffer.read()
if counted("DOWN"):
    print("ssh: connect to host: Connection timed out", file=sys.stderr)
    sys.exit(255)
before = world / ("BEFORE_" + host)
if before.exists():
    code = before.read_text()
    before.rename(before.with_suffix(".done"))
    exec(code)
words = " ".join(rest).split(" ")
if words[0] == "/usr/bin/python3":
    r = subprocess.run([sys.executable] + [here(w) for w in words[1:]], input=data, capture_output=True)
else:
    r = subprocess.run(["C:/Program Files/Git/bin/bash.exe", "--noprofile", "--norc", "-s"], input=here(data.decode()).encode(), capture_output=True)
if counted("LOST"):
    sys.exit(255)
sys.stdout.buffer.write(r.stdout)
sys.stderr.buffer.write(r.stderr)
