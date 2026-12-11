"""Run the frozen acceptance plan in the sandbox. Hand only its Bash subprocess to the platform."""
import contextlib
import os
from pathlib import Path
import subprocess
import sys
import time
from unittest.mock import patch

import accept
import legacy

def external_bash(argv, *, cwd, env, **kwargs):
    # No external launch here. Each announced run needs its own platform approval.
    assert Path(argv[0]).name == "bash.exe" and argv[1] == "-c"
    assert cwd.resolve() == legacy.WORK.resolve()
    script = (cwd / "selftest/run_selftest.sh").resolve(strict=True)
    script.relative_to(legacy.HERE.resolve(strict=True))
    src = legacy.V5 / "selftest/run_selftest.sh"
    copy_digest, src_digest = legacy.sha(script), legacy.sha(src)
    known = "8988cd438a71552b04f7c0563e352eebea1e77510f886c3e47910a72d84adfba"
    version = "v5" if not (cwd/"review_rules.py").exists() else "v6"
    print("A1",version, "resolved directory:",script.parent, "expected inside",legacy.HERE,flush=True)
    print("A1",version,"copy",copy_digest,"source",src_digest,"expected",known,flush=True)
    if copy_digest != src_digest or copy_digest != known:
        raise ValueError("STOP: selftest identity mismatch")
    prefix = cwd / ("bash_" + version)
    (cwd/"tmp").mkdir(exist_ok=True)
    prefix.with_suffix(".ready").write_text(argv[2],encoding="utf-8")
    while not prefix.with_suffix(".exit").is_file():
        time.sleep(1)
    code = int(prefix.with_suffix(".exit").read_text(encoding="ascii").strip())
    output = prefix.with_suffix(".out").read_bytes().decode("utf-8").replace("\r\n","\n")
    return subprocess.CompletedProcess(argv, code, stdout=output)
    
original = legacy.run
def legacy_with_approval():
    with patch.object(legacy.subprocess, "run", external_bash):
        return original()

if __name__ == "__main__":
    accept.legacy = legacy_with_approval
    with (legacy.RECORDS/"accept_supp02.txt").open("x",encoding="utf-8",buffering=1) as record:
        with contextlib.redirect_stdout(record), contextlib.redirect_stderr(record):
            try:
                accept.main()
            except BaseException:
                import traceback
                traceback.print_exc()
                sys.exit(1)

