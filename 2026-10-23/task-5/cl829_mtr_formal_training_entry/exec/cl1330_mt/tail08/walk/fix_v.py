"""intake_walk3.py = intake_walk2.py with every ticket and grant made by intake/tickets.py from the streams of the original collectors."""
from fix_q import W
s=(W/'intake_walk2.py').read_text(encoding='utf-8')
def r(a,b):
    global s;assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,b)
if __name__=='__main__':
    r("sends=[]\n","""put_in(TT/'intake/tickets.py',(TAIL/'intake/tickets.py').read_bytes())
for n in ('REQUEST_08B_TAIL_CHECK_20261222_r2.md','RULING_08B_OCERT_20261222.md'):put_in(TT/n,(TAIL/n).read_bytes())
sends=[]
OLDPIN={'08':('706acea7bb8b78dfe5e88e65be14470fce2a6d13d3127281bfd794832e4a9f55','0e92d90f7a2215ca66b902b6562234f439d1234f94325b22f750324f08e4c5eb'),'07':('a870969ad2033aa715b7e4b8d2035ffbc340bd6c072553270508158f01f73079','e362462baf8b0dcf587fc82f9284af3528e41c3315a3c1ce9184ed1c5d914928')}
def old_stream(s):
    \"\"\"What the unchanged collector of the old number prints about it.\"\"\"
    b=sub('collect.py',(M/('order139s'+s)/'collect.py').read_bytes());p=ssh(['ssh','x','thsxw@10.4.42.139','bash --noprofile --norc -s'],input=f"set -eu\\ndate -Is\\n{posix(root)}/bin/python3 -IBS - {s} {' '.join(z3['digests'][x] for x in OLDPIN[s])} <<'END'\\n".encode()+b+b"\\nEND\\ndate -Is\\n",timeout=55)
    q=LL/('old'+s+'.stream');q.write_bytes(p.stdout);assert not p.stderr,p.stderr[-400:];return q
def paper(*a):
    rc,out,_=call(TT/'intake/tickets.py',*a);assert rc==0,(rc,out);p,h=out.splitlines()[0].rsplit(' ',1);return Path(p),h
""")
    r("for n,b in zip(('ruling','review','request'),K.documents()):put_in(docs/n,b)\n","put_in(docs/'review',b'synthetic review\\n');put_in(docs/'wrong',b'another ruling\\n');RUL,REQ=TT/'RULING_08B_OCERT_20261222.md',TT/'REQUEST_08B_TAIL_CHECK_20261222_r2.md'\n")
    r("names=out.strip();tk,impl=K.ticket(s);line('listing',rc==0 and names==impl)\n","names=out.strip();line('listing',rc==0)\n")
    r("put_in(docs/'ticket',tk);args=[names,docs/'ticket',sha(tk),docs/'ruling',docs/'review',docs/'request',saved]\n","tp,th=paper('08b',saved,docs/'review');tk=tp.read_bytes();args=[names,tp,th,RUL,docs/'review',REQ,saved]\n")
    r("def grant_file(s,name,**k):\n    g=R.grant(s,**k);b=enc(g);put_in(docs/name,b);return docs/name,sha(b),g['package']\nput_in(docs/'ruling_cert',R.RULING)\n",
      "def grant_file(s,name):\n    p,h_=paper('07',old_stream('07'),'true') if s=='07' else paper('08',old_stream('08'),LL/'tail08b_collect_c1.out',tp);return p,h_,json.loads(p.read_bytes())['package']\n")
    s=s.replace("docs/'ruling_cert'","RUL");r("package,path,pin,docs/'ruling')","package,path,pin,docs/'wrong')")
    r("path,pin,package=grant_file('08','grant08b');","path,pin,package=kept8;")
    r("path,pin,package=grant_file(s,'grant'+s)\n","path,pin,package=grant_file(s,'grant'+s)\n    if s=='08':kept8=(path,pin,package)\n")
    compile(s,'intake_walk3.py','exec');(W/'intake_walk3.py').write_bytes(s.encode());print('ok')
