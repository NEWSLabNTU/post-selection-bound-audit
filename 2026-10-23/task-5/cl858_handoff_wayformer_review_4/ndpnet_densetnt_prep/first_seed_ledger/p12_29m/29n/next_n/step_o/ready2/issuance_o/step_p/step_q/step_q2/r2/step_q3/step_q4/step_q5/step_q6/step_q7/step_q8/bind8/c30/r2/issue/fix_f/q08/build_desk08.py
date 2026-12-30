from pathlib import Path
from hashlib import sha256
import ast
D=Path(__file__).resolve().parent
P=D.parent
def h(b):return sha256(b).hexdigest()
def old(n,pin):
    b=(P/n).read_bytes()
    assert h(b)==pin
    return b.decode('utf8')
def save(n,s):
    if n.endswith('.py'):compile(s,n,'exec')
    b=s.encode()
    with (D/n).open('xb') as f:assert f.write(b)==len(b)
    assert (D/n).read_bytes()==b
    print(n,h(b))
    return h(b)
def gen(s):
    for a,b in [('W=X.parents[3]','W=X.parents[4]'),('29Q07','29Q08'),('29Q_AUDIT07','29Q_AUDIT08'),('30H','30I'),('30h.stage','30i2.stage'),('bind07','bind08'),('ND07_PRIVATE','ND08_PRIVATE'),('public07h.txt','public08i.txt'),("W/'pack07h.py'","X/'pack08i.py'"),('3b453a63b62bbda9f775022e67d6987249c17e01dea7246b9ae9b71196ab3344','eb476cceaef3e07bef3e3fa29eda1f454899d83b0859f3800db949c15d036db7'),('9fa35504f01a4b782d90d84544bc7284000e9434d69e4f5d8f9805eee32af7ce','447881f1dd767bb298a995515c642c9f3f3d4e50272307022b53295f9c8f9bdf'),('2a0c756dc45e1a51f8bc91f61abff90757f79d902a3cf5ae6dc57e9fd02cfcc3','3d2265c2149c08dd3f86b9cc654bb67de869b6a33d451941921986b8f804513e'),('ce15e23765912fa77279f018b6828b4eedb49450c3d52afab5d009fcd54765d6','c0cb5cba39fc1cb5cfd0f07c8d91a445674f8ef397e0cff7fd238468435d0a30'),('f0dfc0b6eac12da7b24c1780ef3435e27c438cf51f31532c5201599bfc0d1474','0dd0026ce2ac8bb4830605956cbf29813d5a835c33887e0b469af7a4173bb295')]:
        s=s.replace(a,b)
    return s
def section(s,left,right,new):
    assert s.count(left)==s.count(right)==1
    return s[:s.index(left)]+new+s[s.index(right):]
s0='ea309e66a681c5b92a137c0ccb3acba2f6dbb06c2f073ec9b1dd0beb16c11fb1'
s=gen(old('static07b.py',s0))
s=section(s,'    labels=','    p=types.ModuleType',"""    labels=[r.split() for r in public.splitlines()]
    need([r[0] for r in labels]==['dispatch08i.ps1','pack08i.py','foreground08i.py','image08i.json','join08i.py'])
    for n,(file,pin) in zip((8236,8235,8237,8238,8234),labels):
        pins['C'+str(n)]=X/file,pin
""")
s=s.replace("    names=[v['reference']", "    pins['C8160']=T/inv['issue'][0],inv['issue'][1]\n    names=[v['reference']")
s=s.replace('    check(rows,names,channels,observer)',"""    # Static runtime rows only. Explicit separate installation inventory for the issuing authority.
    group1,group2=j.proposed08(inv)
    work=PurePosixPath(j.VIEW).parent
    side=work/'side_q4'
    support=work/'support_q3'
    create=[side,support,support/'parent']+[side/k for k in group1]+[support/k for k in group2]
    need(len(set(create))==len(create)==15 and observer==str(side/'service_q3.py'))
    need(not set(map(str,create)) & set(names+list(channels)))
    for path in create:
        need(work in path.parents and '..' not in path.parts)
        add('READ | 241 | '+str(path))
    for path in (X/'fixed/local08.json',X/'fixed/ordinary08.json',X/'public08i.txt',
                 X/'HANDOFF_08I_r2.md',X/'CLAIMS_HANDOFF_08I_r2.txt'):
        add('READ | pc | '+rel(path))
    for n,pin in p.parse(kept(X/'image08i.json',p.MAP)).values():
        kept(T/n,pin)
        add('READ | pc | '+rel(T/n))
    check(rows,names,channels,observer)""")
s=s.replace("    need(all(not any(old in r for old in swapped) for r in rows))","""    need(all(not any(old in r for old in swapped if old!=swapped[old]) for r in rows if not r.startswith('READ | pc | ')))
    needed={rel(T/n) for n,_ in p.parse(kept(X/'image08i.json',p.MAP)).values()}
    need(all(canonical(r).split(' | ')[2] in needed for r in rows if r.startswith('READ | pc | ') and canonical(r).split(' | ')[2] in swapped and swapped[canonical(r).split(' | ')[2]]!=canonical(r).split(' | ')[2]))""")
s=s.replace("           mark+'access',","""           'The following separate installation list is pending explicit order. Runtime observer access is read only [C5][C13].',
           mark+'pending_install',*[str(path) for path in create],mark,
           mark+'access',""")
s=s.replace("    for n,pin in p.parse(kept(X/'image08i.json',p.MAP)).values():","""    need(all(not any(old in r for old in swapped) for r in rows))
    for n,pin in p.parse(kept(X/'image08i.json',p.MAP)).values():""")
sp=save('static08i.py',s)
ps=gen(old('static07b.ps1','0494d3c9bc8901369c9f08f7c7c260ec789313e46ef72c011c6db18e221d06ed')).replace('static07b.py','static08i.py').replace(s0,sp)
save('static08i.ps1',ps)
a0='0ede866bf3a54f0e2205bfaf1aa87b392a8e94b27c0952b2ca5598db633ecccd'
a=gen(old('assemble07h.py',a0))
a=section(a,'    files=dict(auth=',"    if sys.argv[1]=='test':","""    auth=get(A/'ND_AUTHORITY_30I.md','447881f1dd767bb298a995515c642c9f3f3d4e50272307022b53295f9c8f9bdf')
    ack=get(A/'CLAIMS_ND_AUTHORITY_30I.txt','3d2265c2149c08dd3f86b9cc654bb67de869b6a33d451941921986b8f804513e')
    p.pair(auth,ack)
    need(pins['ND_AUTHORITY_30I']==h(auth) and pins['cND_AUTHORITY_30I']==h(ack))
    need(pins['nr8file']==regpin and h(tr)=='4c8940508ce7c9cd6696b13cf17a6599ac9e53e1aac6a0702b0f1fdc6ae5e8bb'
         and h(dr)=='499f02a532ff492daea6bd606a4e1ab50e22812ffab5a2a35d585669a922463c')
    need(t['floor_bytes']==486539264 and t['floor_nodes']==1216)
    need(d['confirmed_charge']==dict(other_control=[10063872,0,139,0],other_private=[65536,0,5,0]))
    get(R/'nd_debit_30i.py','59e52535f4de136f12ebe6349e1037ec951eba3d7b161d1e331a4afbee06fb98')
    original=get(R/'nd_debit_30i.txt','75e2ec9098af0b7c0e769555d0a389d8f0a088b3331305672c068d858cc7a5c1')
    need(b'rc=0' in original.splitlines())
    b=dict(auth=auth)
    p.pair(get(W/'c30/r2/HANDOFF_ND_COST_30C.md',pins['ndco']),get(W/'c30/r2/CLAIMS_HANDOFF_ND_COST_30C.txt',pins['ndcc']))
    p.pair(get(X/'HANDOFF_08I_r2.md','b4194e9d534b6999bf8b976c0d0a2ad890045b9cbab4a98f7226e4b7573d4583'),
           get(X/'CLAIMS_HANDOFF_08I_r2.txt','9f6864f5b085deb659dde9bba178ab3c85e83a714501a9af14138d11377b8ad5'))
    labels=get(X/'public08i.txt',pins['pu8']).decode().splitlines()
    files=['dispatch08i.ps1','pack08i.py','foreground08i.py','image08i.json','join08i.py']
    need(labels==[k+' '+h(get(X/k,pins[n])) for k,n in zip(files,('nn8','np8','ng8','ni8','nj8'))])
    need(pins['nj8']==p.JOIN and pins['ni8']==p.MAP and pins['ng8']==p.MAIN)
    for leaf,n in [('fixed/local08.json','nloc8'),('fixed/ordinary08.json','nord8'),
                   ('records/verify08i.txt','ev8'),('records/hold08i.txt','is8'),('records/release08i.txt','rv8')]:
        get(X/leaf,pins[n])
""")
a=a.replace("    need(b'ND08_PRIVATE' not in get(top/'ACCESS_ISSUE.static'))","""    draft=get(top/'ACCESS_ISSUE.static')
    need(b'ND08_PRIVATE' not in draft and b'pending_install' in draft and b'Action: none' in draft)""")
a=a.replace("print('07 desk","print('08 desk")
ap=save('assemble08i.py',a)
ps=gen(old('assemble07h.ps1','23a5ccdf7bde0c0881e695cbe1ee89b37ca144cb2a24d9a8bca385129f866f27')).replace('assemble07h.py','assemble08i.py').replace(a0,ap)
save('assemble08i.ps1',ps)
