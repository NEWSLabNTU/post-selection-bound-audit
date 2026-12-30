from pathlib import Path
p = Path(__file__).resolve().parent
print((p/'records/audit.post').read_text('utf8').split('findings observed= ')[1].splitlines()[0])
lines=(p.parent/'aux_ad2_pc28/ad2_join.py').read_text('utf8').splitlines()
for i in range(102,130):
    print(i,lines[i-1])
