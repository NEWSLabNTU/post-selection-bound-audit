from pathlib import Path
import hashlib
base=Path(__file__).parent
for f in ["mechanism.py","records\\mechanism.txt","inspect_source.py","records\\inspect_source.txt","board.py","records\\board.txt","read_results.py","records\\read_results.txt","check28.py","records\\check28.txt","read28.py","records\\read28.txt","independent28.py","records\\independent28.txt","scan_group.py","records\\scan_group.txt"]:
 p=base/f
 print(f,hashlib.sha256(p.read_bytes()).hexdigest())