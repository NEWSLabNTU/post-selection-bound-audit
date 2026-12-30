from pathlib import Path
d=Path(__file__).parent
for name in ['audit_key.py','zero_key.py','records/audit_key.txt']:
    print(name)
    for i,line in enumerate((d/name).read_text(encoding='utf-8-sig').splitlines(),1):
        if any(x in line for x in ['CLAIMS_PLAN','verify_i.txt','verify_key.txt','FileNotFoundError','after observed','exit observed','session_key','case ','invocations','open(', 'unlisted operations']):
            print(i,line)
print('directory listing: Get-ChildItem -LiteralPath cl1329_keyan11/aux_28i_key -File')
for x in d.iterdir():
    if x.is_file():print(x.name)
