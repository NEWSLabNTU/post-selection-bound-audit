"""Read only two additional PC submissions. No follow-through to referenced items."""
from pathlib import Path
from hashlib import sha256
import re,sys
root=Path(__file__).resolve().parents[4]
def confirm():
    actual=sha256(Path(__file__).read_bytes()).hexdigest()
    print('self observed=',actual,'expected=',sys.argv[1],flush=True)
    if actual!=sys.argv[1]:raise SystemExit(1)
confirm()
for name in ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_final\\DELIVERY_FINAL_FORM_MTR_WOMD_20261224.md","cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_final\\DELIVERY_WALK_EVIDENCE_REVIEW_MTR_20261224.md"]:
    body=(root/name).read_bytes()
    print('ordinary submission',name,sha256(body).hexdigest())
    for i,line in enumerate(body.decode('utf-8-sig').splitlines(),1):
        if line.startswith(chr(96)*3+'claims'):break
        if line.startswith('#') or re.search('响应表|正幅|旧基准|噪声|旧预测|固定窗|主账|实际精度|批长|同源|已签发|成表|专用列',line):
            plain=re.sub(r'\[[^\]]*\]\([^)]*\)|[A-Fa-f0-9]{12,}|\S*[/\\]\S*','[ref]',line)
            plain=re.sub(r'\b\d+\.\d+(?:e[+-]?\d+)?','[num]',plain)
            print(i,plain[:180])
confirm()
