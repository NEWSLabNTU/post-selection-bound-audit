from base26 import *
import zipfile,io
Z=Y/'firstC'
out=io.BytesIO()
pins=json.loads(t(Z/'MANIFEST.json'))
with zipfile.ZipFile(out,'w') as z:
 for k,v in sorted(dict(pins,**{'MANIFEST.json':h(Z/'MANIFEST.json')}).items()):
  assert h(Z/k)==v
  z.writestr(zipfile.ZipInfo(k),(Z/k).read_bytes(),compress_type=zipfile.ZIP_DEFLATED)
s=t(A/'install24.py').replace("home/'WF_CL1324'","home/'WF_CPU_CL1326'").replace("    t.o_unused()","    # This directory is dedicated to CPU. O has its own original root and lock.\n    check(base==t.BASE)").replace("t.snapshot('PREP')","t.snapshot('CPU')")
ast.parse(s)
put(Z/'install26.py',s)
put(Z/'CPU26.zip',out.getvalue())
print(h(Z/'install26.py'),h(Z/'CPU26.zip'))
