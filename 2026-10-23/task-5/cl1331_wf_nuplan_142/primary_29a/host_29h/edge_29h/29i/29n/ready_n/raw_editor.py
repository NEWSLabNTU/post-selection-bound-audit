from pathlib import Path
D=Path(__file__).resolve().parent
R=D/'records'
with (R/'editor_observed.txt').open('x',encoding='utf-8') as o:
    for k in ('editor_first.txt','editor_v1.txt','editor_state.json'):
        print(k,(R/k).read_bytes(),file=o)
    print('positions',[(i,chr(b)) for i,b in enumerate((R/'editor_v1.txt').read_bytes())],file=o)
    print('desk_software.py exists',(D/'desk_software.py').exists(),file=o)
