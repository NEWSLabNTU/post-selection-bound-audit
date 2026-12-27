from pathlib import Path
W=Path(__file__).resolve().parent
p=W/'cases08b.py';s=p.read_text(encoding='utf-8')
a=" ('second start',dict(again=True),SEALED),\n";assert s.count(a)==1
s=s.replace(a,a+""" ('main program shown by its relative name',dict(before=log(lambda b:b.replace(MAIN,b'"code/caller.py"'))),SEALED),
 ('main program shown in another folder',dict(before=log(lambda b:b.replace(MAIN,b'"/elsewhere/code/caller.py"'))),refused('CARD_OTHER')),
 ('second program shown by a relative name',dict(before=log(lambda b:b.replace(MAIN.replace(b'caller',b'control'),b'"code/control.py"'))),refused('CARD_OTHER')),
""")
a="def procstat(";assert s.count(a)==1
s=s.replace(a,"MAIN=b'\"'+str(TOP/'code/caller.py').encode()+b'\"'\nassert (TOP/'parent.log').read_bytes().count(MAIN)==1\n"+a)
p.write_bytes(s.encode());print('ok')
