"""Print only the first error and corresponding input lines, no imports of project code."""
from pathlib import Path
D=Path(__file__).resolve().parent
with (D/'records'/'diagnostic.txt').open('x',encoding='utf-8') as out:
    for name,first,last in (('records/cases.txt',-13,None),('cases_next.py',90,99),
                            ('writer29i.py',142,155),('../../host29h.py',27,39)):
        lines=(D/name).read_text(encoding='utf-8').splitlines()
        print(name,file=out)
        for i,v in list(enumerate(lines,1))[first:last]:
            print(i,v,file=out)
