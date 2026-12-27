from pathlib import Path
D=Path(__file__).resolve().parent
p=D/'build.py';s=p.read_text(encoding='utf-8')
i=s.index("read_bytes()!=b'0");j=s.index("')",i+18);old=s[i:j]
print(repr(old))
assert s.count(old)==1
# build.py text -> wire.py text -> shell text: one more level of escaping than before
new=old.replace("b'0"+old[len("read_bytes()!=b'0"):],"b'0"+'\\'*8+"n")
print(repr(new));s=s.replace(old,new);p.write_bytes(s.encode())
w=D.parent/'walk/cases_ocert.py';t=w.read_text(encoding='utf-8')
a="    wrong=K.shell(m.judged(g['package'],sha(enc(g)),note('6'*64)))[0];left=(CODE[s]/'PEER_JUDGED').exists()\n"
assert t.count(a)==1
t=t.replace(a,"    wrong,_,why=K.shell(m.judged(g['package'],sha(enc(g)),note('6'*64)));left=(CODE[s]/'PEER_JUDGED').exists();left=left or 'ValueError: hold' not in why\n")
w.write_bytes(t.encode())
