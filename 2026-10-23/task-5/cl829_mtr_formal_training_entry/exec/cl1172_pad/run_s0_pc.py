"""test_s0_child.py run ... with the environment of the test. usage: python -B run_two_pc.py ROOT FAULT OUT"""
import os, subprocess, sys
from pathlib import Path
H = Path(__file__).resolve().parent
sys.path.insert(0, str(H.parent / "cl1123_zero"))
import pc_world as W
root, fault, dst = sys.argv[1:]
e = dict(os.environ, **W.AMP); e["PYTHONPATH"] = str(Path(root) / "tree/tools")
sys.exit(subprocess.run([sys.executable, "-B", str(H / "test_s0_child.py"), "run", str(Path(root) / "rt"), fault, dst], env=e).returncode)
