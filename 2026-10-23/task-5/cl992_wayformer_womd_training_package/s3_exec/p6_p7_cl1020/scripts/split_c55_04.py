"""The result of rehearsal CL1055_04 as read by the later connection (#7242), without the listing that follows it in the same record; lines copied, nothing altered."""
from pathlib import Path
R = Path(__file__).resolve().parents[1] / 'records'
t = (R / 'READ_C55_04_241.txt').read_text(encoding='utf-8')
part = t[t.index('CHECK r00'):t.index('== names after')]
with (R / 'REHEARSAL_CL1055_04_RESULT_console.txt').open('x', encoding='utf-8', newline='\n') as h:
    h.write(part)
