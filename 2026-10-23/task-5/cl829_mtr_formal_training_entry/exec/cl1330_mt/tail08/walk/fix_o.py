from pathlib import Path
p=Path(__file__).resolve().parents[1]/'intake/receive_tail.py';s=p.read_text(encoding='utf-8')
def once(a,b):
    global s;assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,b)
once('''    """What came back belongs to exactly the command that was sent, ended with 0 and wrote no error text."""''','''    """What came back belongs to exactly the command that was sent. The collector ends with 1 when the number it asks about was stopped."""''')
once("need(begin<=end and rc==0 and f('err').read_bytes()==b'','transport')","need(begin<=end and rc in (0,1) and f('err').read_bytes()==b'','transport')")
once("    return read(f('out'),out)\n","    return read(f('out'),out),rc\n")
once("def between(raw):\n","def between(raw,rc=0):\n")
once("    need(len(lines)>=2 and re.fullmatch(STAMP,lines[0]) and re.fullmatch(STAMP,lines[-1]),'time lines')\n    return lines[0],lines[1:-1]\n",
"    need(len(lines)>=2 and re.fullmatch(STAMP,lines[0]) and bool(re.fullmatch(STAMP,lines[-1]))==(rc==0),'time lines')\n    return lines[0],lines[1:-1] if rc==0 else lines[1:]\n")
once("def receive_cert(raw,seed,grant,pin,compare):","def receive_cert(raw,rc,seed,grant,pin,compare):")
once("    at,lines=between(raw);r=dict(at=at,seed=seed","    at,lines=between(raw,rc);r=dict(at=at,seed=seed")
once("chain,ended=head[1],head[2];r.update(","chain,ended=head[1],head[2];need((rc==1)==(ended not in ('None','0')),'end of the collector');r.update(")
once("        raw=stream('tail08b_collect_'+tag,w.ask(src,listing,ticket),out,status)\n","        raw,rc=stream('tail08b_collect_'+tag,w.ask(src,listing,ticket),out,status);need(rc==0,'collector')\n")
once("    raw=stream('ordercert'","    raw,rc=stream('ordercert'")
once("return receive_cert(raw,seed,","return receive_cert(raw,rc,seed,")
p.write_bytes(s.encode());compile(s,'r','exec');print('ok')
