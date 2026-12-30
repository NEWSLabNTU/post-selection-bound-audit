from pathlib import Path
D=Path(__file__).resolve().parent
for name in ('draft_writer29.txt','draft_first29.txt'):
    print(name,repr((D/'records'/name).read_bytes().decode('utf-8-sig')))
print('target',D/'PLAN_P12_29A.md',(D/'PLAN_P12_29A.md').exists())
