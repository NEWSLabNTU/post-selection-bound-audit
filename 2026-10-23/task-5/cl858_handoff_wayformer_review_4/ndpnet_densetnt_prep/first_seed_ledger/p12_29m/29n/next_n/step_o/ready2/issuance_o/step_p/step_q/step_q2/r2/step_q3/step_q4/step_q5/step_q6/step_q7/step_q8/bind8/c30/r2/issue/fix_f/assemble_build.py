from pathlib import Path
from hashlib import sha256
D=Path(__file__).resolve().parent
def h(b):return sha256(b).hexdigest()
def old(n,pin):
    b=(D.parent/n).read_bytes()
    assert h(b)==pin
    return b.decode().replace('30c.stage','30h.stage').replace('29Q_AUDIT06','29Q_AUDIT07').replace('29Q06_E30C','29Q07_E30H').replace('29Q06','29Q07').replace('ND06_PRIVATE','ND07_PRIVATE')
def save(n,s):
    b=s.encode()
    if n.endswith('.py'):compile(b,n,'exec')
    with (D/n).open('xb') as f:f.write(b)
    assert (D/n).read_bytes()==b
    print(n,h(b))
    return h(b)
s=old('join_e.py','5e5577678f10f41cc8ff912760b94620f79e521dfeee1a5d9b6da12f473ba964')
s=s.replace('X.parents[2]','X.parents[3]').replace('pack_live.py','pack07h.py').replace('32710db2035612145ca5d454de78d5db93ea9e6de729521ac778833cf3d7f9f8','f0dfc0b6eac12da7b24c1780ef3435e27c438cf51f31532c5201599bfc0d1474')
s=s.replace('30C custody after independent 30E debit','30H custody after independent debit')
i=s.index('    tr=get(')
k=s.index('    t=j.decode',i)
s=s[:i]+"""    regpath=R/'P12_ND_29Q07_30H_register.json'
    regpin='3b453a63b62bbda9f775022e67d6987249c17e01dea7246b9ae9b71196ab3344'
    regargs=(regpath,regpin,12873)
    j.bind07(*regargs)
    def document(n,pin,kind):
        import re
        need(re.fullmatch('P12_ND_29Q07_[a-zA-Z0-9_]+_'+kind+'[.]json',n) and re.fullmatch('[a-f0-9]{64}',pin))
        return get(R/n,pin)
    tr=document(sys.argv[2],sys.argv[3],'terms')
    dr=document(sys.argv[4],sys.argv[5],'debit')
"""+s[k:]
i=s.index("    pins=d['pins']")
k=s.index("    if sys.argv[1]=='test'",i)
s=s[:i]+"""    pins=d['pins']
    files=dict(auth=A/'ND_AUTHORITY_30H.md',ack=A/'CLAIMS_ND_AUTHORITY_30H.txt',
        njoin=W/'join07h.py',nps=W/'dispatch07h.ps1',nfg=W/'foreground07h.py',nlink=X/'public07h.txt',
        nmap=W/'ordinary30a.json',ndco=X/'HANDOFF_ND_30H.md',ndcc=X/'CLAIMS_HANDOFF_ND_30H.txt')
    b={k:get(v) for k,v in files.items()}
    need(all(h(v) in pins.values() for v in b.values()))
    p.pair(b['ndco'],b['ndcc'])
    p.pair(b['auth'],b['ack'])
    need(h(b['auth'])=='9fa35504f01a4b782d90d84544bc7284000e9434d69e4f5d8f9805eee32af7ce')
    need(h(b['nlink'])=='ce15e23765912fa77279f018b6828b4eedb49450c3d52afab5d009fcd54765d6')
    need(b['nlink'].decode().split(' [',1)[0].split(' | ')==
        [h(b['nps']),h(get(W/'pack07h.py')),h(b['nfg']),h(b['nmap']),h(b['njoin'])])
"""+s[k:]
s=s.replace("pins['ND_AUTHORITY_30C']","h(b['auth'])").replace('p.render(blobs,mapped,proof,registered)','p.render(blobs,mapped,proof,registered,resource=regargs)')
s=s.replace("cmd.endswith(b'ND_FOREGROUND_06\\n')", """cmd.endswith(b'\\\\nchild=$!\\\\nif wait "$child"; then exit 0; else exit "$?"; fi\\\\n')""".replace('\\\\n','\\n'))
s=s.replace('reservation=j.box(registered)','reservation=j.box(registered),resource=[str(regpath.relative_to(T)),regpin,12873]').replace('30E desk','07 desk')
assert 'ND_FOREGROUND_06' not in s
pin=save('assemble07.py',s)
ps=old('stage_e.ps1','510a8777bc6c459273973c9fe65942a21a85e1c32a040f40a8dbb79ca59b30fb')
ps=ps.replace('[string]$Holder)','[string]$Holder,[string]$Terms,[string]$TermsPin,[string]$Debit,[string]$DebitPin)').replace('join_e.py','assemble07.py').replace('5e5577678f10f41cc8ff912760b94620f79e521dfeee1a5d9b6da12f473ba964',pin).replace('$pQ stage','$pQ stage $Terms $TermsPin $Debit $DebitPin')
save('assemble07.ps1',ps)
