from pathlib import Path
from hashlib import sha256
import difflib
D=Path(__file__).resolve().parent
W=D.parents[3]
def h(b):return sha256(b).hexdigest()
def src(path,p):
    b=path.read_bytes()
    assert h(b)==p
    return b.decode()
def swap(s,x,y):
    assert s.count(x)==1,x
    return s.replace(x,y)
def save(path,s):
    b=s.encode()
    if path.suffix=='.py':compile(b,str(path),'exec')
    with path.open('xb') as f:f.write(b)
    assert path.read_bytes()==b
    print(path.name,h(b))
    return h(b)
def delta(old,new,a,b):
    save(D/(new+'.diff'),''.join(difflib.unified_diff(a.splitlines(True),b.splitlines(True),old,new)))
    return save(W/new,b)
def change(s):
    return s.replace('29Q06','29Q07').replace('29Q_AUDIT06','29Q_AUDIT07')
a=src(W/'join_live.py','0d7983f5d63eef6ce9d90f4fd172fbe48f593d9ae239ea60bdcff66213ec8b6c')
b=swap(change(a),"proof['attempt']==mapped['attempt']==ATTEMPT","proof['attempt']==mapped['attempt']=='P12_ND_29Q06'")
b=swap(b,"ATTEMPT='P12_ND_29Q07'","ATTEMPT='P12_ND_29Q07'\nEPOCH='P12_ND_29Q07_E30H'")
b=swap(b,"need(type(epoch) is str and epoch and J.absolute(observer)","need(type(epoch) is str and epoch==EPOCH and J.absolute(observer)")
b=swap(b,"sizes=source30(epoch=trust[2],**attestation)","need(trust[2]==EPOCH)\n    sizes=source30(epoch=trust[2],**attestation)")
# No old allocation fallback. Independent resource pin must come from the actual signed desk.
b=b[:b.index('def registered30():')]+"""_approved=None
def bind07(path,pin,frame_number):
    global _approved
    p=Path(path)
    need(_approved is None and p.parent==T/'cl_mainline_coord_resume_20261226/takeover/records'
         and p.suffix=='.json' and type(frame_number) is int and frame_number>=12882)
    data=read(p,pin)
    need(pin!='aa9cf31659ca3c19bc8b266d31353fde74d0a6979e4bb455d3002b79491d5ca7')
    _approved=(p,pin,frame_number)
def registered30():
    need(_approved is not None)
    row=json.loads(read(*_approved[:2]))
    row['row']=tuple(row['row'])
    return row
"""+b[b.index('def compare30(quote):'):]
b=swap(b,'frame.number==12873','frame.number==_approved[2]')
join=delta('join_live.py','join07.py',a,b)
tree=src(D/'tree07.part','01454a742aa47d9887466bd34c83968d530276d8c75e478ff2b98b5f85f62755')
tree=swap(tree,'    extras=outer.overlay',"""    control=sealed['extra']
    need(control[0]>=9834496 and control[1]>=124,'increment')
    sw['write_new'](WORK/'t5',image)
    for name,pin in soft.items():
        need(F.readback(WORK/'t5'/name,pin)==image[name],'public-copy')
    extras=outer.overlay""")
tree=swap(tree,"        image[key]=extras['t5/'+key]\n    sw['write_new'](WORK/'t5',image)", """        dst=WORK/'t5'/key
        sw['confirm'](dst.parent,True)
        need(not os.path.lexists(dst),'occupied')
        image[key]=extras['t5/'+key]
    for key in private:
        write(WORK/'t5'/key,image[key],0o600)""")
orig=W.parents[2]/'foreground6_r3.py'
a=src(orig,'bb5956f4d2e34c4aa948c7202cf991353a5afea8b7db98eff164d8f4c0f45c4e')
phases={84:'site',89:'index',91:'modules',92:'directory',94:'side',95:'support',99:'kit',101:'scope',103:'five',105:'environment',106:'budget',113:'base',114:'receipt_parent',117:'grant',119:'row',122:'names',127:'reference',128:'landing',129:'parents',137:'evidence',142:'compare',143:'work',147:'programs',155:'helpers',156:'current',158:'authorize',159:'channels',160:'prefix',161:'pack',164:'outer',165:'installation',167:'before_view',168:'view',169:'copy_install',170:'verify',172:'execution',174:'stable',175:'before_start',176:'supervise',177:'exit',180:'return'}
lines=[]
for n,line in enumerate(change(a).splitlines(True),1):
    if n==83:lines.append(tree+'\n')
    if n in phases:
        assert not line.startswith(' '*12),line
        lines.append(' '*(len(line)-len(line.lstrip()))+'_phase='+repr(phases[n])+'\n')
    lines.append(line)
    if n==83:lines.append('    global _phase\n')
b=''.join(lines)
b=swap(b,"require_index(a['index'])\n    def source","require_index(a['index'])\n    need(a['epoch']=='P12_ND_29Q07_E30H','epoch')\n    def source")
b=swap(b,'root=str(F.ROOT)',"root=str(WORK/'t5')")
b=swap(b,'entry_pair=outer.install(**args)','entry_pair=install07(F,outer,**args)')
b=swap(b,'F.readback(F.ROOT/key,pin)',"F.readback(WORK/'t5'/key,pin)")
stages=('decode',*phases.values(),'serialize')
types=('ValueError','RuntimeError','TypeError','KeyError','IndexError','AttributeError','NameError','AssertionError','PermissionError','FileNotFoundError','FileExistsError','OSError','TimeoutError','MemoryError','ImportError','ModuleNotFoundError','OverflowError','ZeroDivisionError','SystemExit','KeyboardInterrupt')
b+="""\n_phase='decode'
def failure07(exc):
    kind='Other'
    for allowed in ("""+','.join(types)+"""):
        if type(exc) is allowed:
            kind=allowed.__name__
            break
    phase=_phase if type(_phase) is str and _phase in """+repr(stages)+""" else 'unknown'
    return 'ND07_FAIL '+phase+' '+kind
"""
main=delta(orig.name,'foreground07.py',a,b)
save(D/'codes07.txt',repr((stages+('unknown',),types+('Other',)))+'\n')
print('built new foreground and joining modules; no order or activation')
