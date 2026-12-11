"""Run native CLI as __main__, then create a real spawn child under that main-module identity."""
from pathlib import Path
import json
import os
import subprocess
import sys
root=Path(__file__).resolve().parent
from p14_common import approval, install_io_guard
approval()
install_io_guard(root)
code="import sys; sys.path.insert(0,"+repr(str(root))+"); import f4_main_auth; f4_main_auth.parent("+repr(str(root))+")\n"
env=dict(os.environ,HOME=str(root))
p=subprocess.run([sys.executable,'-B','-i',str(root/'amendment04/cl286_truth.py'),'--help'],input=code.encode(),capture_output=True,env=env,timeout=100)
sys.stderr.buffer.write(p.stderr);sys.stdout.buffer.write(p.stdout);sys.stdout.flush()
assert p.returncode==0
answers=[l for l in p.stdout.splitlines() if l.startswith(b'MAIN_MODULE_PASS ')]
assert len(answers)==1,'main/child positive witness absent'
