"""The label contract says that the ids are text and that ready() is where a source looks at all that can be looked at beforehand.
Usage: edit19.py <folder with code/>"""
import os, sys
from pathlib import Path
p = Path(sys.argv[1]) / 'code/labels41.py'
t = p.read_text('utf-8')
for a, b in (("""opens
                    nothing. It is
                    asked for every seed in the label-free pass and once more right before the access record
""", """opens
                    nothing. It is asked for every seed in the label-free pass and once more right before the access record
"""),
             ("  annotations(ids)  {sid: dict(selected=set of track ids, unresolved=int)}; a window without an annotation is not in it\n",
              "  annotations(ids)  {sid: dict(selected=set of track ids, unresolved=int)}; ids as text, as in the stage list; a window without an\n"
              "                    annotation is not in it. Any other form is refused, and by then the labels are open\n")):
    assert t.count(a) == 1, a
    t = t.replace(a, b)
q = p.with_suffix('.new')
q.write_text(t, 'utf-8', newline='\n')
os.replace(q, p)
print('ok')
