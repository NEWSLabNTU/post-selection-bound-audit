from pathlib import Path
path=Path(__file__).parent
src=(path/'menus.py').read_text(encoding='utf-8')
for no,line in enumerate(src.splitlines(),1):
    if 36<=no<=60: print(no,line)
for line in (path/'records'/'menus.txt').read_text(encoding='utf-8-sig').splitlines():
    if line.startswith(('P22','ValueError:','    eq(')):print(line)
