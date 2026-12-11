import zipfile,json
from pathlib import Path
root=Path(__file__).resolve().parents[1]
for name in ['cross_backbone_risk_veto_validation_v1.zip','cross_backbone_selection_conditioned_validation_v1.zip']:
 with zipfile.ZipFile(root/'outputs'/name) as z:
  names=z.namelist();wanted=['deep_features/','outer_features/','inner_features/','/inputs/','/deep/risk/WF/','/deep/R-sham/WF/','/deep/R1/WF/','/outer/risk/WF/','/outer/R-sham/WF/','/outer/R1/WF/']
  print(name,'roots',sorted({n.split('/')[0] for n in names}))
  for t in wanted:
   a=[i for i in z.infolist() if t in i.filename]
   print(t,len(a),sum(i.file_size for i in a),[i.filename for i in a[:2]])
