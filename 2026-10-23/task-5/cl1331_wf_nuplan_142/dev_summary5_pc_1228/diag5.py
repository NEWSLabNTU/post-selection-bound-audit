"""Print existing raw lines only. No check, selection by outcome or change."""
from pathlib import Path
D=Path(__file__).resolve().parent
ref=D.parents[1]/'cl_mainline_coord_resume_20261226/takeover/BUILD_EXISTING_EVIDENCE_LINKS_PC_20261228.md'
with (D/'records/diag5.txt').open('x',encoding='utf8') as out:
    for path,lo,hi in ((ref,25,29),(D/'verify5.py',49,53),(D/'records/verify5.txt',30,38)):
        print(path.name,file=out)
        for number,line in enumerate(path.read_text(encoding='utf8').splitlines(),1):
            if lo<=number<=hi:
                print(number,repr(line),file=out)
