from base26 import *
room=t(C/'room26.py')
old=t(g(9))
source=room+'\nimport hashlib,types,json,base64,sys\n'
source+=old[old.index('ROOT='):old.index('    order=os.environ')].replace('WF_COORD25','WF_COORD26').replace('BRIDGE=', 'CONTRACT=').replace('a1fffe05100f8fd2ccc3f51d24735f65be520707beb9cbb3e93c744166a1cddd',h(W/'contract26.py'))
source+=r'''    order=os.environ.pop('WFO241_AUTHENTICATED_ORDER')
    raw=read(ROOT/'event26.json',order)
    ev=json.loads(raw)
    need(wire(ev)==raw and set(ev)=={'layout','anchor','decision','originals','allocation'})
    layout=ev['layout']
    lp=read(ROOT/'LAYOUT.json',layout)
    pins=json.loads(lp)
    need(wire(pins)==lp and pins['contract26.py']==CONTRACT)
    read(ROOT/'registrar.py',pins['registrar.py'])
    def module(name):
        p=ROOT/(name+'.py')
        obj=types.ModuleType(name)
        obj.__file__=str(p)
        sys.modules[name]=obj
        exec(compile(read(p,pins[p.name]),str(p),'exec',dont_inherit=True),vars(obj))
        return obj
    contract=module('contract26')
    b=module('bridge26')
    d=ev['decision']
    decision=wire(d)
    anchor=wire(ev['anchor'])
    original={k:base64.b64decode(v,validate=True) for k,v in ev['originals'].items()}
    need(contract.project({k:d[k] for k in contract.FIELDS},original,pins['FILES.json'],layout)==decision)
    need(contract.anchor_for(decision)==anchor and d['gpu']==GPU)
    need(sha(original['shared'])==contract.OWNER and sha(original['pc_off'])==contract.OFF)
    a=ev['allocation']
    boot=Path('/proc/sys/kernel/random/boot_id').read_text().strip()
    need(a==contract.assignment_fields(decision,anchor,boot,d['from_ns'],d['until_ns']))
    pid=os.getpid()
    def live():
        need(pid==os.getpid() and time.time_ns()<d['until_ns'])
        need(read(ROOT/'event26.json',order)==raw)
    def authenticate(kind,x,y,z):
        live()
        return kind=='WF-O' and (x,y,z)==(anchor,decision,original)
    def assign(leader,x,y):
        live()
        need((x,y)==(anchor,decision) and leader['boot']==boot and leader['pid']==pid)
        pp=Path('/proc/self')
        need(int((pp/'stat').read_bytes().rsplit(b')',1)[1].split()[19])==leader['tick'])
        need(sha((pp/'cmdline').read_bytes())==leader['argv'])
        need(time.time_ns()+d['budget']['seconds']*10**9<d['until_ns'])
        assignment=wire(dict(a,pid=pid))
        return sha(assignment),assignment
    need(d['from_ns']<=time.time_ns() and time.time_ns()+d['budget']['seconds']*10**9<d['until_ns'])
    need(os.environ['TMUX'].split(',')[:2]==['/tmp/tmux-1000090/WFO1307a01','503573'])
    need(run('/usr/bin/tmux','-N','-L','WFO1307a01','display-message','-p','-t',os.environ['TMUX_PANE'],
        '#{session_name} #{pane_pid} #{pane_dead}')==contract.RUN+'-coord '+str(pid)+' 0')
    for ext in ('.coord','.code','.slot24'):
        need(not os.path.lexists(HOME/'cl131/cl1005_multiobj/heldout'/('HP07-a01'+ext)))
    need(not os.path.lexists(HOME/'cl131/cl1005_multiobj/heldout/pair1303/HP07-a01'))
    obs=preflight()
    budget=d['budget']
    need(obs['k6']['increment']<=budget['other_ram'])
    need(obs['free']>budget['other_ram']+budget['memory']+budget['reserve'])
    need(min(int(x['info'][4]) for x in obs['gpu'])>=sum(d['vram'].values()))
    live()
    body,reply,pin=b.on_slot(layout=layout,anchor=anchor,decision=decision,
        originals=original,authenticate=authenticate,assign=assign,order=order)
    live()
    need(reply['body']==sha(wire(body)) and body['downstream_release'] is False)
    need(body['status']=='O_RECEIVED_ONLY' and len(set(body['exits']))==6)
    print('O_RECEIVED_ONLY',order,reply['body'],pin,flush=True)
if __name__=='__main__':
    try:main()
    except BaseException:sys.exit(47)
'''
ast.parse(source)
put(C/'registrar.py',source)
print(h(C/'registrar.py'))
