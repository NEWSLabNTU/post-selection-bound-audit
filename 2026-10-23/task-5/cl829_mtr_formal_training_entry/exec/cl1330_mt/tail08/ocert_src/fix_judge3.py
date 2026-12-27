from pathlib import Path
D=Path(__file__).resolve().parent
p=D/'build.py';s=p.read_text(encoding='utf-8');b=chr(92)
old="b'0"+b*8+"n')";assert s.count(old)==1
p.write_bytes(s.replace(old,"b'0"+b*4+"n')").encode())
w=D.parent/'walk/cases_ocert.py';t=w.read_text(encoding='utf-8')
a="        host_case('08 closed','07',nothing,DONE)\n";assert t.count(a)==1
t=t.replace(a,a+"""        def closed_judge(c,s,g):
            m=R.module(s,'wire');seen=waits(s,1);rc,_,why=K.shell(m.judged(g['package'],sha(enc(g)),note(end08())));c.edit(root/'host.json',lambda z:z.update(free=40000))
            return dict(waited=seen,rc=rc,bad_placed=(CODE[s]/'PEER_JUDGED').exists() or rc==0 or 'ValueError: hold' not in why)
        host_case('08 closed, a judgement is sent all the same','07',card(free=12287),DONE,during=closed_judge)
""")
w.write_bytes(t.encode());print('ok')
