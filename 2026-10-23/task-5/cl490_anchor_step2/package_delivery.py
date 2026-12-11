"""Verify raw dry/real files against 241 and preserve a checksummed delivery."""
import hashlib
import io
import json
from pathlib import Path
import shlex
import subprocess
import tarfile

from control import HERE,ROOT,SSH,REMOTE


def main():
    sha=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
    raw=sorted(f for stage in ("dry","real") for f in (HERE/stage).iterdir() if f.is_file())
    names=[f.relative_to(HERE).as_posix() for f in raw]
    cmd=f"nvidia-smi >/dev/null && cd {REMOTE} && sha256sum "+shlex.join(names)
    expected=subprocess.run(SSH+[cmd],stdin=subprocess.DEVNULL,capture_output=True,check=True).stdout
    (HERE/"RAW_SHA256_241.txt").write_bytes(expected)
    for line in expected.decode().splitlines():
        digest,name=line.split("  ",1)
        assert sha(HERE/name)==digest,name
    shared=(ROOT/"cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md").read_bytes()
    excerpt=(HERE/"DEV_TRUTH_ACCESS_CL490.md").read_bytes()
    for line in excerpt.splitlines():
        if line:
            assert line in shared
    for receipt in sorted((HERE/"real").glob("preregister_*.json")):
        obj=json.loads(receipt.read_bytes())
        entry=obj["entry"].encode()
        assert entry in shared and entry in excerpt and hashlib.sha256(entry).hexdigest()==obj["sha256"]
    assert (HERE/"RESULTS_CL490.json").read_bytes()==(HERE/"real/RESULTS_CL490.json").read_bytes()
    with (HERE/"REPORT_CL490.md").open("ab") as out:
        out.write((f"\n交付核验比较了 {len(raw)} 份干跑与正式原始文件的本地和 241 字节摘要，见 RAW_SHA256_241.txt。"
                   "访问摘录逐行核对共享日志，三份打开前回执另核对登记原文字节和摘要。\n").encode())
    manifest=HERE/"SHA256SUMS_CL490.txt"
    files=sorted(f for f in HERE.rglob("*") if f.is_file() and f!=manifest and "__pycache__" not in f.parts)
    with manifest.open("xb") as out:
        out.write("".join(sha(f)+"  "+f.relative_to(HERE).as_posix()+"\n" for f in files).encode())
    packet=io.BytesIO()
    with tarfile.open(fileobj=packet,mode="w:gz") as archive:
        for f in [*files,manifest]:
            archive.add(f,arcname=f.relative_to(HERE).as_posix())
    remote=f"nvidia-smi >/dev/null && cd {REMOTE} && mkdir delivery_v1 && cd delivery_v1 && tar -xzf - && sha256sum -c SHA256SUMS_CL490.txt"
    result=subprocess.run(SSH+[remote],input=packet.getvalue(),capture_output=True,check=True)
    print(result.stdout.decode())
    print("Raw files",len(raw),"delivery files",len(files),"manifest SHA256",sha(manifest))


if __name__=="__main__":
    main()
