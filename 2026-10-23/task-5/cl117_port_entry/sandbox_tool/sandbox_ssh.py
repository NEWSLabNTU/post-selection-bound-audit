"""CL117 sandbox SSH wrapper. EVERY remote command in the CL117 sandbox must go through this script; it logs everything.
usage:
  python sandbox_tool/sandbox_ssh.py HOST --cmd "COMMAND" [--timeout S]
  python sandbox_tool/sandbox_ssh.py HOST --script FILE.sh [--timeout S]
HOST: 10.4.42.241 (sandbox, read/write only under /mnt/evo/thsxw/cl117_dev), 10.4.42.243 or 10.4.42.139 (read-only).
Logs: sandbox_log/<NNNN>_<host>/ {request.txt, stdout.txt, stderr.txt, meta.json} and sandbox_log/index.jsonl (append-only).
"""
import argparse, datetime, hashlib, json, pathlib, re, subprocess, sys

HERE = pathlib.Path(__file__).resolve().parent
LOG = HERE.parent / "sandbox_log"
USER = "thsxw"
SANDBOX = "10.4.42.241"
READONLY = {"10.4.42.243", "10.4.42.139"}
DENY_ALL = re.compile(r"\b(sudo|su|pkill|killall|reboot|shutdown|systemctl|nvidia-smi\s+-(r|pm|c|lgc|pl))\b")
DENY_READONLY = re.compile(r"(\b(rm|rmdir|mv|cp|rsync|kill|dd|truncate|chmod|chown|mkdir|touch|tee|nohup|setsid|ln|unlink|python3?\s+-c|pip|conda)\b|>|\bssh\b)")

def now():
    return datetime.datetime.now().astimezone().isoformat(timespec="seconds")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("host")
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--cmd")
    g.add_argument("--script")
    ap.add_argument("--timeout", type=int, default=1800)
    a = ap.parse_args()
    if a.host != SANDBOX and a.host not in READONLY:
        print(f"REFUSED: host {a.host} not allowed"); return 2
    if a.cmd is not None:
        text = a.cmd; data = None
        remote = a.cmd
    else:
        data = pathlib.Path(a.script).read_bytes(); text = data.decode("utf-8", "replace")
        remote = "bash --noprofile --norc -s"
    if DENY_ALL.search(text):
        print("REFUSED: command contains a denied word (sudo/pkill/killall/reboot/shutdown/systemctl/nvidia-smi admin)"); return 2
    benign = re.sub(r"(2>&1|[12]?>\s*/dev/null)", "", text)
    if a.host in READONLY and DENY_READONLY.search(benign):
        print(f"REFUSED: {a.host} is read-only in the sandbox; command contains a write/signal/redirect pattern"); return 2
    LOG.mkdir(exist_ok=True)
    n = len([p for p in LOG.iterdir() if p.is_dir()]) + 1
    d = LOG / f"{n:04d}_{a.host}"
    d.mkdir(exist_ok=False)
    (d / "request.txt").write_text(text, encoding="utf-8")
    cmd = ["ssh", "-o", "BatchMode=yes", "-o", "StrictHostKeyChecking=yes", "-o", "ConnectTimeout=15",
           "-o", "ServerAliveInterval=15", "-o", "ServerAliveCountMax=4", f"{USER}@{a.host}", remote]
    meta = {"n": n, "host": a.host, "kind": "cmd" if data is None else "script", "start": now(),
            "request_sha256": hashlib.sha256(text.encode("utf-8")).hexdigest()}
    try:
        if data is None:
            p = subprocess.run(cmd, stdin=subprocess.DEVNULL, capture_output=True, timeout=a.timeout)
        else:
            p = subprocess.run(cmd, input=data, capture_output=True, timeout=a.timeout)
        rc, so, se = p.returncode, p.stdout, p.stderr
    except subprocess.TimeoutExpired as e:
        rc, so, se = "timeout", (e.stdout or b""), (e.stderr or b"")
    meta.update({"end": now(), "rc": rc, "stdout_sha256": hashlib.sha256(so).hexdigest(), "stderr_sha256": hashlib.sha256(se).hexdigest()})
    (d / "stdout.txt").write_bytes(so); (d / "stderr.txt").write_bytes(se)
    (d / "meta.json").write_text(json.dumps(meta, indent=2), encoding="utf-8")
    with open(LOG / "index.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps(meta) + "\n")
    sys.stdout.write(so.decode("utf-8", "replace")); sys.stderr.write(se.decode("utf-8", "replace"))
    print(f"\n[sandbox_ssh] #{n} host={a.host} rc={rc} log={d.name}")
    if rc == 255:
        print("[sandbox_ssh] rc=255: connection failed (VPN down or host unreachable?) - check VPN, do not loop retries")
    return 0

if __name__ == "__main__":
    sys.exit(main())
