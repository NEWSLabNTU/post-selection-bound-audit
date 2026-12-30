"""Raw software diagnostics only. Do not import study software or install anything."""
import sys
from pathlib import Path
from importlib import util
print(sys.executable)
print(sys.version)
print(sys.flags)
for mod in ('numpy','psutil','scipy'):
    print(mod,util.find_spec(mod))
r=(Path(__file__).parent/'records'/'accept.post').read_text(encoding='utf-8').splitlines()
print(*[z for z in r if 'weights_i.py' in z or 'scipy' in z or z.startswith('exit observed')],sep='\n')
