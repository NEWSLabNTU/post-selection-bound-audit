from pathlib import Path
p=Path(__file__).resolve().parent
src=(p.parents[1]/r'cl1329_keyan11\b2_1226\deliv\B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md').read_text(encoding='utf-8-sig').splitlines()
for offset in (60,78,96):
    for j in range(offset-5,offset+1):
        if j>offset-2 and j!=offset:continue
        print(j,src[j-1])
        if src[j-1].startswith('| ') and not '---' in src[j-1]:print(list(enumerate(src[j-1].split('|'))))
for line in (p/'inspect_delivery.py').read_text(encoding='utf-8-sig').splitlines():
    if 'for k,label' in line or 'split(' in line and 'three[' in line:print(line)
for line in (p/'MAINLINE_BOARD_6_20261228_r7_2.md').read_text(encoding='utf-8-sig').splitlines():
    if 'S 减借菜单（' in line:print(line)