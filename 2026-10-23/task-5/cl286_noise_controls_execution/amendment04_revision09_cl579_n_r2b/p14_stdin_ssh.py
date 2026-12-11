"""Feed an already-saved, approval-bound script to SSH; no inline audit code."""
from pathlib import Path
import subprocess,sys,os
source=Path(sys.argv[1]);argv=sys.argv[2:]
raise SystemExit(subprocess.run(argv,input=source.read_bytes(),creationflags=subprocess.CREATE_NO_WINDOW if os.name=='nt' else 0).returncode)
