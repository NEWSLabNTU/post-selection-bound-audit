"""Print raw first-error values only. Do not run either checked program."""
from pathlib import Path
from hashlib import sha256
import ast
D=Path(__file__).resolve().parent
R=D/"records"
with (R/"raw_scan_values.txt").open("x",encoding="utf8",newline="\n") as out:
    for p in (D/"audit.py", D/"static.py", R/"audit.txt", R/"first_stop.json",R/"pc_history.json", R/"audit_rc.txt",R/"premises.tsv",Path(__file__)):
        print(p.name, p.exists(),sha256(p.read_bytes()).hexdigest() if p.is_file() else None,file=out)
    print(*(R/"audit.txt").read_text(encoding="utf8").splitlines()[-8:],sep="\n",file=out)
    print(*(D/"audit.py").read_text(encoding="utf8").splitlines()[44:51],sep="\n",file=out)
    text=(D/"static.py").read_text(encoding="utf8")
    for k,line in enumerate(text.splitlines(),1):
        if line.startswith("import ") or "walk(" in line:
            print(k,line,file=out)
    for n in ast.walk(ast.parse(text)):
        if isinstance(n,ast.Call) and getattr(n.func,"attr","")=="walk":
            print(n.lineno,ast.dump(n.func),ast.get_source_segment(text,n),file=out)
