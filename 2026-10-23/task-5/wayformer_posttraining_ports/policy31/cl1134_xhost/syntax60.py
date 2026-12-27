import sys
from pathlib import Path
print(sys.version)
print(Path(__file__).with_name("verify60.py").read_text("utf8").splitlines()[118])
print(len('FULL02_STEP_START '))
