import sys,hashlib,json
from pathlib import Path
A=Path(__file__).resolve().parent
root=A/'tree'
J=root/'cl436_womd_reader_implementation/k31_cl1027/cl1257_main'
H=lambda b:hashlib.sha256(b).hexdigest()
files=json.loads((A/'FILES.json').read_bytes())
assert len(files)==96 and all(H((root/n).read_bytes())==h for n,h in files.items())
sys.path[:0]=[str(root),str(J)]
import main_candidate_CL1318 as main,paper1309 as paper,same_pass as same,entry24 as entry,registrar24 as reg,provider24,pair24,custody24,tables21,gain20,t1_receiver24 as base,t1_receiver29,paper29
from bridge import parent19 as parent,site18_pc as site,link18 as link,reader,admission
layout=(root/'LAYOUT.tsv').read_bytes()
assert entry.LAYOUT==H(layout)==provider24.LAYOUT==pair24.LAYOUT_T1
assert H((root/'LINKS.tsv').read_bytes())==pair24.LINKS
assert all(H((root/(k+'.py')).read_bytes())==h for k,h in reg.PINS.items())
assert reader.READER==admission.PINS['reader']==H(Path(main.r.__file__).read_bytes())
assert site.LINK==H(Path(link.__file__).read_bytes()) and site.MAIN==link.MERGED
assert all(files[k]==v for k,v in main.code().items())
entry.bind241(layout,root,main,paper,same,parent,tables21,gain20)
print('pins',len(files),'layout',len(layout.splitlines()),'code',len(main.code()),'rss',main.r.cl298_core.RSS_LIMIT_GB,'callbacks',len(reg.PINS))
