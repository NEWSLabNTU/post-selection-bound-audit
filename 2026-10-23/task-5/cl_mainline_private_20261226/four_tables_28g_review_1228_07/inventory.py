from pathlib import Path
import json,hashlib,sys
paths=["receipt.py","records\\receipt.txt","admin","records\\admin.txt","records\\handoff.txt","records\\turns_admin.json","records\\pickup.json","review.py","records\\review.txt","plot.py","records\\plot.txt","search.png","matched.png","WOMD_28G_figures.pdf","scan_current.py","records\\scan_current.txt"]
print('Explicit review files only',len(paths),'Python',sys.version.split()[0])
for name in paths:
    p=Path(__file__).parent / name
    print('FILE',json.dumps([name,hashlib.sha256(p.read_bytes()).hexdigest()]))
