from pathlib import Path
from importlib.util import find_spec
import sys
p=Path(__file__).resolve().parent
print('isolated',sys.flags.isolated)
print('sys.path',sys.path)
print('helper',p/'verify_and_run.py',(p/'verify_and_run.py').is_file())
print('directory on path',str(p) in sys.path)
print('spec',find_spec('verify_and_run'))
print('first attempt', (p/'records/audit_o.txt').read_text('utf8'))
