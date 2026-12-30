from pathlib import Path
D=Path(__file__).resolve().parent
for s in (D/'records/export_j.txt').read_text(encoding='utf-8-sig').splitlines():
    if s.startswith(('index 2046 426 ','index 2046 431 ','index 2046 486 ','index 2046 488 ','index 2046 542 ','index 2049 308 ','index 2050 151 ')): print(s)
for i,s in enumerate((D/'origin_j.py').read_text(encoding='utf-8-sig').splitlines(),1):
    if s.startswith((' "21',' "22','for n in (2103','for n in (2165','emit(2163','    p,h=ref')):print(i,s)
print((D/'records/origin_j.txt').read_text(encoding='utf-8-sig'))
