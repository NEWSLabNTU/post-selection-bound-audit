import runpy, sys
from pathlib import Path
script, root = sys.argv[1:3]
sys.argv = [script] + sys.argv[3:]
sys.path.insert(0, root)
runpy.run_path(script, run_name="__main__")
