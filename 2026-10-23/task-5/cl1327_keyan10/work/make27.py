from base27 import *
orig=t(j(7))
guard=t(Z/'guard27.src')
guard=guard.replace("        s=p.lstat()\n        need(s.st_size<=65536)\n        return json.loads(read(p,sha(p.read_bytes())))","""        s=p.lstat()
        need(stat.S_ISREG(s.st_mode) and p.resolve(strict=True)==p and 0<s.st_size<=65536)
        return json.loads(read(p,sha(p.read_bytes())))""")
guard=guard.replace("while True:\n        if os.path.lexists(LINK", "while True:\n        need(time.time_ns()<1797614307965364500)\n        if os.path.lexists(LINK")
guard=guard.replace("    race=frames", """    reap=frames[1:3]==[('main',177),('preflight',57)] and frames[-2:]==[('identity',25),('need',87)]
    race=frames""").replace('or drain))','or drain or reap))')
guard=guard.replace("    need(pane()==a)","""    if race or drain or reap:
        need(not os.path.lexists('/proc/531296') or kind=='RuntimeError' or frames[3][1] in (31,35,39,40))
    need(pane()==a)""")
guard=guard.replace("    if race or drain or reap:\n        need(not os.path.lexists('/proc/531296') or kind=='RuntimeError' or frames[3][1] in (31,35,39,40))","""    if race or drain or reap:
        # Demand actual closure before treating an exit race as resolved.
        while True:
            need(time.time_ns()<1797652800000000000)
            if not os.path.lexists('/proc/531296') and not os.path.lexists('/proc/531294'):
                try:settled_k6();break
                except Closing:pass
            time.sleep(10)""")
# Maximum 20h from original duty start, expires Dec19 at 14:00 Taipei instead.
guard=guard.replace('1797652800000000000',str(int(datetime.datetime(2026,12,19,9,57).timestamp())*10**9))
s=orig.replace("WF_COORD26C","WF_COORD27").replace("'-coord26c ","'-coord27 ").replace("WF26C_","WF27_")
s=change(s,'def k6():','def sample_k6():')
s=change(s,"        need(not Path('/proc/531294').exists())\n        return dict(active=False,increment=0)","        if Path('/proc/531294').exists():raise Closing()\n        return settled_k6()")
s=change(s,"        need(p.stat().st_uid==1000090 and st[0] not in (b'Z',b'X'))","        if st[0] in (b'Z',b'X'):raise Closing()\n        need(p.stat().st_uid==1000090)")
s=change(s,'    need(len(banks)==3)','    if len(banks)<3:raise Closing()\n    need(len(banks)==3)')
s=change(s,'def main():',guard+'\ndef main():')
s=change(s,"    contract=module('contract26')","""    need(sha(base64.b64decode(ev['originals']['shared'],validate=True))=='"""+h(G)+"""')
    need(json.loads(base64.b64decode(ev['originals']['custody'],validate=True))['extension']=='"""+h(J)+"""')
    need(Path('/proc/sys/kernel/random/boot_id').read_text().strip()==ev['allocation']['boot'])
    need(os.environ['TMUX'].split(',')[:2]==['/tmp/tmux-1000090/WFO1307a01','503573'])
    # No issuer loaded until verified death. A single irreversible handoff.
    if not predecessor():return
    contract=module('contract26')""")
s=change(s,"    budget=d['budget']","""    m=b.load('_wf_pre27',b.LINK/'code'/'send24.py',b.SEND)
    b.waiting(m)
    state=b.STATE
    need(all(not os.path.lexists(state/k) for k in ('O.event','O.HOLD','O.handover.json')))
    need(all(not os.path.lexists(LINK/k) for k in ('REGISTRAR25 SCHEDULE25 BRIDGE25 BRIDGE25_HOLD RETURN25 COORD_INTENT COORD_HOLD WF_HOLD COMMITMENT DELIVERY WF_RETURN COORD_RETURN COORD_WAIT COORD_SIGNED COORD_ALLOCATION COORD_ENDORSED COORD_SETTLED').split()))
    budget=d['budget']""")
s=change(s,"        obs=preflight()","""        try:obs=preflight()
        except Closing:
            success=False
            time.sleep(10)
            continue""")
s=change(s,"    need(min(int(x['info'][4]) for x in (a,b))>=12288)\n    need(abs(int(a['info'][4])-int(b['info'][4]))<=4096)","    if abs(int(a['info'][4])-int(b['info'][4]))>4096:raise Closing()")
s=change(s,"        if fits and success:","        if fits and success and success==('ok',obs['k6']['active']):")
s=change(s,'        success=fits','        success=("ok",obs["k6"]["active"]) if fits else False')
launch=t(C/'launch.template').replace('WF_COORD26C','WF_COORD27').replace('-coord26c','-coord27').replace('REGISTRAR_LAUNCHED','PASSIVE_GATE_LAUNCHED')
launch=change(launch,"p=root/'event26.json'", """need(not os.path.lexists('/home/thsxw/WF_O_LINK24/state/REGISTRAR25'))
p=root/'event26.json'""")
for k,v in [('registrar.py',s),('launch.template',launch),('delta.diff',diff(orig,s,'registrar.py')+diff(t(C/'launch.template'),launch,'launch.template'))]:
 if k.endswith('.py'):ast.parse(v)
 put(O/k,v);print(k,h(O/k))
