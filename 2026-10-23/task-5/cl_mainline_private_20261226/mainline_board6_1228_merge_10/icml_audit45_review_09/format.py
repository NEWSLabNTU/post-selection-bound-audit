from pathlib import Path
base=Path(__file__).resolve().parent
print((base/'records'/'owner5.txt').read_text(encoding='utf-8-sig').splitlines()[-3:])
print((base/'owner5.py').read_text(encoding='utf-8-sig').splitlines()[28])
a=Path(r'cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP04_r5_PAIRED_FUTURES.md').read_text(encoding='utf-8-sig').splitlines()
for i in [161,163]:
    for s in a[i-1].split('|')[2:6]:print(i,repr(s),[hex(ord(x)) for x in s])