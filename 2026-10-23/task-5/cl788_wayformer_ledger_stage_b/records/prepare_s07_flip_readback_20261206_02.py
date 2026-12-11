"""Prepare a narrow readback after retaining the completed difference scan.

The first reader correctly completed hashes/counts/identity alignment but its
shape guard assumed two stored trajectory channels. The producer stores five.
Only the four flip rows are read again; the full difference scan is not repeated.
"""
from pathlib import Path
import json

here = Path(__file__).resolve().parent
source = (here/'investigate_s07_packing_20261206_01_142.sh').read_text(encoding='utf-8')
data = json.loads((here/'S07_PACKING_INVESTIGATION_20261206_01_EXTRACT.json').read_text(encoding='utf-8'))
start = source.index('count = flips_count = 0')
stop = source.index('# Read index metadata for identity alignment.')
flips = json.dumps(data['top1_flip_action'], sort_keys=True)
replacement = ('count = 2563170\ncrossings = []\nmaximum_rows = []\n'
               + 'flips = json.loads('+repr(flips)+')\n\n')
source = source[:start] + replacement + source[stop:]
source = source.replace('t.shape[2] != 2', 't.shape[2] != 5')
source = source.replace('float((1000*np.hypot(selected[:,0],selected[:,1])).mean())',
                        'float(1000*np.hypot(selected[:,0],selected[:,1]).mean())')
with (here/'read_s07_four_flips_20261206_02_142.sh').open('x', encoding='utf-8', newline='\n') as out:
    out.write(source)
print('Narrow reader prepared; no remote operation performed.')
