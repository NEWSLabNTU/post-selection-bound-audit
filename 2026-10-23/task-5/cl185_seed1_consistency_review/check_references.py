import hashlib,json
from audit_local import BASE,OUT,read
items=[
('cl165_seed3_formal_labelfree/REPORT_CL165.md','0969b912','40cc'),
('cl166_seed3_usability_gate/REPORT_CL166.md','509871de','03e9'),
('cl167_seed3_scoring_and_descriptives/REPORT_CL167.md','206ef91b','8e35'),
('cl152_seed2_oracle_descriptives/cl152_desc.py','072fa085',''),
('cl167_seed3_scoring_and_descriptives/cl167_wrap.py','cb7b0d38',''),
('cl178_b6_ego_vs_nonego/cl178_b6.py','ad152d17',''),
('cl172_additivity_and_cheap_estimators/cl172_sampler.py','e4afc1bb',''),
('cl172_additivity_and_cheap_estimators/cl172_analysis.py','60965bf6',''),
('cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_ADDENDUM_06.md','a4c6ea02658b71235dac9a874181b68ae86903753c13e86f16faae764adaf3d0',''),
('cl176_cross_seed_additivity/cl176_cross.py','20dabc5a',''),
('cl173_label_converter/CONVERTER_BINDING.md','69ba3bd8',''),
('cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md','9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd','')]
rows=[]
for n,prefix,suffix in items:
    read(n)
    sha=hashlib.sha256((BASE/n).read_bytes()).hexdigest()
    rows.append(dict(path=n,expected=prefix+('…'+suffix if len(prefix)<64 else ''),actual=sha,match=sha.startswith(prefix) and sha.endswith(suffix)))
(OUT/'REFERENCE_SHA_CHECKS.json').write_text(json.dumps(rows,indent=2)+'\n',encoding='utf-8')
for r in rows: print(r)
