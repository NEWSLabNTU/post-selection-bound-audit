from pathlib import Path
from hashlib import sha256
D=Path(__file__).resolve().parent
X=D.parent
def src(name,pin):
    raw=(X/name).read_bytes()
    assert sha256(raw).hexdigest()==pin
    return raw.decode()
def save(name,s):
    raw=s.encode()
    if name.endswith('.py'):compile(raw,name,'exec')
    with (D/name).open('xb') as f:f.write(raw)
    assert (D/name).read_bytes()==raw
    pin=sha256(raw).hexdigest()
    print(name,pin)
    return pin
def change(s):
    return s.replace('30c.stage','30h.stage').replace('29Q06_E30C','29Q07_E30H').replace('ND06_PRIVATE','ND07_PRIVATE').replace('X.parents[2]','X.parents[3]')
pin='09d8bd3b370a25db4921b07f37df1808c52b85de853f3144062fed7891863d2f'
s=change(src('static.py',pin))
i=s.index("    p=types.ModuleType")
k=s.index('    inv=j.inventory()',i)
s=s[:i]+"""    c=A/'ND_AUTHORITY_30H.md'
    cr=A/'CLAIMS_ND_AUTHORITY_30H.txt'
    order=kept(c,'9fa35504f01a4b782d90d84544bc7284000e9434d69e4f5d8f9805eee32af7ce')
    reg=A/'records/P12_ND_29Q07_30H_register.json'
    pins['C8166']=reg,'3b453a63b62bbda9f775022e67d6987249c17e01dea7246b9ae9b71196ab3344'
    public=kept(X/'public07h.txt','ce15e23765912fa77279f018b6828b4eedb49450c3d52afab5d009fcd54765d6').decode()
    labels=public.strip().split(' [',1)[0].split(' | ')
    for n,file,pin in zip((8236,8235,8237,8238,8234),('dispatch07h.ps1','pack07h.py','foreground07h.py','ordinary30a.json','join07h.py'),labels):
        pins['C'+str(n)]=W/file,pin
    p=types.ModuleType('static')
    p.__file__=str(W/'pack07h.py')
    exec(compile(item('C8235'),p.__file__,'exec',dont_inherit=True),vars(p))
    p.pair(order,kept(cr,'2a0c756dc45e1a51f8bc91f61abff90757f79d902a3cf5ae6dc57e9fd02cfcc3'))
    j=p.bridge()
    j.bind07(*pins['C8166'],12873)
"""+s[k:]
s=s.replace("changes={'C3'", "changes={'C5':'C8237','C3'")
s=s.replace('    for line in oldclaims:',"""    prior=str(Path(oldclaims[0].split(' | ')[2]).parent)
    need(prior!=rel(top) and oldclaims[0].split(' | ')[2]==prior+chr(92)+'ssh_log.py')
    def current(row):
        return row.replace(prior,rel(top)).replace('P12_ND_29Q06','P12_ND_29Q07')
    for line in oldclaims:
        line=current(line)""")
s=s.replace('        if k in changes:',"""        if k=='C10':
            need(path==rel(top/'scope.txt'))
            data=kept(top/'scope.txt')
            need(data=='|'.join(('NDPNet','control-supervise',p.PREFIX[1],p.PREFIX[2],'1')).encode())
            pin=h(data)
        if k in changes:""")
s=s.replace('    for s in oldrows:',"""    origin='/home/thsxw/P12_ND_29O01/t5'
    dest=str(PurePosixPath(j.VIEW).parent/'t5')
    need(dest!=origin)
    for s in oldrows:
        s=current(s)
        if canonical(s).split(' | ')[2].startswith(origin+'/'):continue""")
s=s.replace("    for line in access+", """    folders=set()
    for record in j.source(inv,'bill').decode('ascii').splitlines():
        lane,_,name,_=record.split(chr(9))
        need(lane in ('software','private'))
        if lane=='software':add('READ | 241 | '+origin+'/'+name)
        for mode in ('READ','WRITE'):add(mode+' | 241 | '+dest+'/'+name)
        for part in PurePosixPath(name).parents:folders.add(part)
    need(len(folders)==57)
    for part in sorted(folders):
        add('READ | 241 | '+str(PurePosixPath(origin)/part))
        for mode in ('READ','WRITE'):add(mode+' | 241 | '+str(PurePosixPath(dest)/part))
    add('NOWRITE | 241 | '+origin+' # Preserve the installed software tree [C5][C13]')
    for line in access+""")
s=s.replace("    check(rows,names,channels,observer)", """    check(rows,names,channels,observer)
    need(not any(prior in r or 'P12_ND_29Q06' in r or r.startswith('WRITE | 241 | '+origin) for r in rows))
    need(sum(r.startswith('WRITE | 241 | '+dest) for r in rows)==117)
    need(not any(r.startswith('READ | 241 | '+origin+'/'+line.split(chr(9))[2]) for r in rows for line in j.source(inv,'bill').decode().splitlines() if line.startswith('private'+chr(9))))""")
out=save('static07.py',s)
ps=change(src('stage.ps1','92f72d91656c5f394ffcc7c9953511e9f29435695ac0dc02a5bf6d6366f14ca4')).replace('29Q_AUDIT06','29Q_AUDIT07').replace('29Q06','29Q07').replace('static.py','static07.py').replace(pin,out)
save('static07.ps1',ps)
