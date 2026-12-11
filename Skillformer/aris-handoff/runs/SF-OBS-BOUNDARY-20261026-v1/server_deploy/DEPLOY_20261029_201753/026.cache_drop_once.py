"""One approved follow-up: drop SkillFormer's own deployed files from the server page cache (dd iflag=nocache)."""
import shlex
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, r"D:\Codex\Skillformer\aris-handoff\tools")
import deploy_server_v2 as deploy  # Reuse the reviewed SSH options, host, work dir and clean environment.

record = Path(sys.argv[1])
inner = ("cd %s && dd if=incoming/sf_server_cu128.tar.gz iflag=nocache count=0 status=none && "
         "find env/sf_server_cu128 -xdev -type f -size +1M -exec dd if={} iflag=nocache count=0 status=none ';' && "
         "echo CACHE_DROP_DONE" % deploy.WORK)
wrapped = "/usr/bin/nice -n 19 /usr/bin/timeout -k 5 1800 %s /bin/bash --noprofile --norc -p -c %s" % (deploy.CLEAN_ENV, shlex.quote(inner))
argv = [r"C:\Windows\System32\OpenSSH\ssh.exe"] + deploy.SSH_OPTIONS + [deploy.HOST, wrapped]
(record / "026.command.txt").write_bytes((" ".join(argv[:-1]) + " " + shlex.quote(wrapped) + "\n").encode())
started = time.monotonic()
result = subprocess.run(argv, stdin=subprocess.DEVNULL, capture_output=True, timeout=1900)
(record / "026.stdout.txt").write_bytes(result.stdout)
(record / "026.stderr.txt").write_bytes(result.stderr)
(record / "026.exit.txt").write_bytes(("exit=%s seconds=%s\n" % (result.returncode, round(time.monotonic() - started, 3))).encode())
print(result.returncode, result.stdout.decode("utf-8", "replace").strip()[-200:], result.stderr.decode("utf-8", "replace").strip()[-300:])
