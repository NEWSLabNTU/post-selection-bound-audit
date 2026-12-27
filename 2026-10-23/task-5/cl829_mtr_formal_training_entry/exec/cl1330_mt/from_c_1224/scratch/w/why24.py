import json
import sys
from pathlib import Path
for k in sys.argv[1:]:
    a = Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/run41/v2') / k / 'root/admin'
    x = json.loads((a / 'JOINT_step_01.json').read_bytes())
    print('==', k, x['status'], x['note'], x['acceptance'])
    print(*[y[:260] for y in x['out'].splitlines() if 'REFUS' in y or 'ACCEPT' in y or 'not' in y][:12], sep='\n')
    print(x['err'][-600:])
