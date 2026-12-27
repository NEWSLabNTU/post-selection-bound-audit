"""Numbers for the stop report. Usage: numbers.py <out, new>"""
import re, sys
from pathlib import Path
R = Path(__file__).resolve().parents[1] / 'n0_entry/records'; t = (R / 'cl1148_startcheck_read_01').read_text(encoding='utf-8')
ms = [float(x) for x in re.findall(r'^PRED ndpnet \d+ training-00008 records 66 ms_per_forward ([\d.]+) ', t, re.M)]; i = float(re.search(r'input_ms ([\d.]+) ', t)[1]); assert len(ms) == 3
f = 36854 * sum(ms) / 60000; g = 36854 * i / 60000
Path(sys.argv[1]).open('x').write(f'NDPNET ms_per_forward {ms} input_ms {i} records 36854 forward_minutes {f:.1f} input_minutes {g:.1f} together {f + g:.0f}\nSHARE records_at_cap 14 of 66 percent {1400 / 66:.1f}\n'); print(Path(sys.argv[1]).read_text())
