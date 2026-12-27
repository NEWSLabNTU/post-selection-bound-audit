from pathlib import Path
import ast
p=Path(__file__).with_name("link_dev0607_receipt26.py")
lines=p.read_text(encoding="utf-8").splitlines()
t=ast.literal_eval(lines[3].split('=',1)[1])
print("Raw records key order and values 46,47")
print(list(t))
for k,v in t.items():
    if str(k) in ('46','47'):print(repr(k),type(k),v)
for i in [10,15]:print("source",i,lines[i-1])
print("Raw first output")
print((p.parent/"records"/"link_dev0607_receipt26_01.txt").read_text(encoding="utf8"))
