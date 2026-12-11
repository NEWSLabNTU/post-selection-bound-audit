"""Monitor the frozen run and assemble its audit evidence and aggregate deliverables."""
import difflib
import hashlib
import io
import json
from pathlib import Path
import shlex
import subprocess
import sys
import tarfile

from remote_job import PYTHON, ROOT, SSH, remote

RUN = "/home/thsxw/cl474/corrected01"
SEEDS = (20261006, 20261007, 20261008)
GATE_LOG = ROOT.parent / "cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md"
ACCESS_LOG = ROOT / "DEV_TRUTH_ACCESS_CL474.md"


def append_exact(path, record):
    block = record.encode("utf-8")
    with path.open("a+b") as stream:
        stream.seek(0)
        if block not in stream.read():
            stream.write(block)
    assert block in path.read_bytes()


def log_seed(a):
    seed = a["seed"]
    assert seed in SEEDS and a["task"] == "CL474"
    reason = "因参照值录错补读" if seed == SEEDS[0] else "本种子首次正式读取"
    record = (f"\n### CL474 补充 03 · 种子 {seed}\n\n"
              f"- {a['start']} 至 {a['end']}，任务 CL474，种子 {seed}，{reason}。241 目录 "
              f"`{RUN}`，命令 `{a['command']}`。H5Truth 经 check_split 打开开发集真值一次，"
              f"种子分支返回码 {a['rc']}。\n")
    for path in (GATE_LOG, ACCESS_LOG):
        append_exact(path, record)


def monitor():
    watcher = """
import json
from pathlib import Path
import time
seen = set()
last = None
while True:
    log = Path("real.log")
    if log.exists():
        lines = log.read_text().splitlines()
        latest = lines[-1] if lines else ""
        if latest != last:
            print(json.dumps(["status", latest]), flush=True)
            last = latest
    for seed in (20261006, 20261007, 20261008):
        p = Path("access_%d.json" % seed)
        if seed not in seen and p.exists():
            try:
                audit = json.loads(p.read_text())
            except ValueError:
                continue
            if "rc" in audit:
                print(json.dumps(["audit", audit]), flush=True)
                seen.add(seed)
    if Path("real.rc").exists():
        print(json.dumps(["rc", int(Path("real.rc").read_text())]), flush=True)
        break
    time.sleep(40)
"""
    cmd = f"nvidia-smi >/dev/null && cd {RUN} && {PYTHON} -B -u -c " + shlex.quote(watcher)
    with subprocess.Popen(SSH + [cmd], stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, encoding="utf-8") as p:
        for line in p.stdout:
            kind, value = json.loads(line)
            if kind == "audit":
                log_seed(value)
                print("access recorded", value["seed"], value["rc"], flush=True)
            else:
                print(kind, value, flush=True)
        if p.wait():
            raise RuntimeError("SSH monitor disconnected")


def pull(names):
    packet = remote(f"cd {RUN} && tar -cf - " + shlex.join(names), capture=True).stdout
    hashes = remote(f"cd {RUN} && sha256sum " + shlex.join(names), capture=True).stdout.decode()
    expected = {name: sha for sha, name in (line.split("  ", 1) for line in hashes.splitlines())}
    with tarfile.open(fileobj=io.BytesIO(packet)) as tar:
        for name in names:
            value = tar.extractfile(name).read()
            assert hashlib.sha256(value).hexdigest() == expected[name]
            (ROOT / name).write_bytes(value)


def hashes_diff():
    sources = ("cl474_run.py", "config.json", "cl474_core.py")
    hashes = {name: hashlib.sha256((ROOT / "code" / name).read_bytes()).hexdigest() for name in sources}
    lines = ["", "## 补充 03 的真值访问和代码核验", "",
             "全任务共四次开发集真值访问。首次运行在种子 20261006 的 Pearson 汇总参照处停止，"
             "用时 16:26.06，峰值常驻内存 147,420 KiB。补充 03 批准因参照值录错补读该种子一次。"
             "修正版随后分别读取 20261006、20261007、20261008 各一次。两份访问日志逐条登记，"
             "首次运行的原始记录保存在 attempt01/。", "",
             "下表列出 241 正式运行前与已归档修正版逐文件核对的 SHA-256。", "",
             "| 文件 | 修正版 SHA-256 |", "| --- | --- |"]
    lines += [f"| `{name}` | `{digest}` |" for name, digest in hashes.items()]
    lines += ["", "逐窗 Pearson、Spearman 均按 1e-9 容差及 NA 位置核对。"
              "补充 01 指定的第 207–213 行四位小数汇总只适用于 Spearman。以下为修正前后的完整差异。", "", "```diff"]
    for name in sources[:2]:
        old = (ROOT / "attempt01" / name).read_text().splitlines()
        new = (ROOT / "code" / name).read_text().splitlines()
        lines.extend(difflib.unified_diff(old, new, fromfile="attempt01/"+name, tofile="code/"+name, lineterm=""))
    lines += ["```", ""]
    return hashes, "\n".join(lines)


def finish():
    prerequisites = ["preflight.json"] + [s+ext for s in ("counts","degenerate","dry") for ext in (".rc",".time")]
    remote(f"cd {RUN} && test \"$(cat real.rc)\" = 0 && cp -n "
           + shlex.join(["../supp02/"+n for n in prerequisites]) + " . && "
           + f"ionice -c2 -n7 nice -n 10 {PYTHON} -B ../code/report.py")
    pull(["REPORT_CL474.md", "RESULTS_CL474.json", "real.rc", "real.log", "real.time", "preflight.json"]
         + [f"access_{s}.json" for s in SEEDS])
    for seed in SEEDS:
        log_seed(json.loads((ROOT / f"access_{seed}.json").read_text()))
    hashes, correction = hashes_diff()
    report = ROOT / "REPORT_CL474.md"
    doc = report.read_text(encoding="utf-8")
    doc = doc.replace("动作数，|D₆| > 1 mm", "动作数，绝对增益 > 1 mm")
    doc = doc.replace("一致率，|D₆| > 1 mm", "一致率，绝对增益 > 1 mm")
    doc = doc.replace("随后正式运行对每颗种子分别调用一次", "补充 03 批准的本轮运行对每颗种子分别调用一次")
    report.write_bytes((doc + correction + "\n").encode("utf-8"))
    path = ROOT / "RESULTS_CL474.json"
    data = json.loads(path.read_text())
    old = json.loads((ROOT / "attempt01/access_20261006.json").read_text())
    old["reason"] = "首次正式运行，参照值录错后停止"
    data["truth_access"][0]["reason"] = "因参照值录错补读"
    data["truth_access"].insert(0, old)
    assert [a["seed"] for a in data["truth_access"]] == [SEEDS[0], *SEEDS]
    assert [a["rc"] for a in data["truth_access"]] == [1, 0, 0, 0]
    data["resource"]["first_stopped_run"] = dict(elapsed="16:26.06", peak_rss_kib=147420)
    data["corrected_code_sha256"] = hashes
    path.write_bytes((json.dumps(data, ensure_ascii=False, allow_nan=False, indent=2)+"\n").encode("utf-8"))
    primary = data["seed_mean"]["min6"]["delete"]
    for s in SEEDS:
        assert data["seeds"][str(s)]["anchor"]["eligible"] == 2455
    assert data["primary"]["p"] == primary["sign"]["1"]["all"]["action"]["hit"]
    print("verified primary", data["primary"], flush=True)


def publish():
    manifest = ROOT / "SHA256SUMS_CL474.txt"
    files = sorted(p for p in ROOT.rglob("*") if p.is_file() and p != manifest and not p.name.startswith("PROMPT_")
                   and "__pycache__" not in p.parts)
    manifest.write_bytes("".join(hashlib.sha256(p.read_bytes()).hexdigest()+"  "+p.relative_to(ROOT).as_posix()+"\n"
                                 for p in files).encode())
    packet = io.BytesIO()
    with tarfile.open(fileobj=packet, mode="w:gz") as archive:
        for path in files+[manifest]:
            archive.add(path, arcname=path.relative_to(ROOT).as_posix())
    remote("cd /home/thsxw/cl474 && mkdir delivery_supp03 && tar -xzf - -C delivery_supp03 && "
           "cd delivery_supp03 && sha256sum -c SHA256SUMS_CL474.txt >/dev/null && cd .. && "
           "cp -a delivery_supp03/. . && sha256sum -c SHA256SUMS_CL474.txt >/dev/null", packet.getvalue())
    print("local/server verified",len(files),"files")


if __name__ == "__main__":
    {"monitor": monitor, "finish": finish, "publish": publish}[sys.argv[1]]()
