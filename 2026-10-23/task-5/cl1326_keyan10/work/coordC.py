from base26 import *
import difflib
old=Y/'coordB2'
out=Y/'coordC'
changes=[]
def write(k,v):
 v=v.replace('WF_COORD26B','WF_COORD26C').replace("'-coord26 ","'-coord26c ").replace("'-coord26'","'-coord26c'").replace('WF26B_ADMIN_FAULT','WF26C_ADMIN_FAULT')
 ast.parse(v if k.endswith('.py') else v.split("<<'ONLY'\n")[1].split('\nONLY')[0])
 changes.extend(difflib.unified_diff(t(old/k).splitlines(True),v.splitlines(True),fromfile='B2/'+k,tofile='C/'+k))
 put(out/k,v)
 print(k,h(out/k))
s=t(old/'registrar.py')
s=s.replace("    need(available>other+28*G)\n","")
a=s.index('    obs=preflight()')
b=s.index('    body,reply,pin=',a)
# No admission or event dispatch while waiting for memory. Preserve both historical sessions.
s=s[:a]+'''    read(HOME/('WF_COORD26'+'B')/'event26.json','1c53cb79aba20298caf20d8595e144e7d0e8f6d98cdb6dd8cc2b5ee093144e65')
    need(run('/usr/bin/tmux','-N','-L','WFO1307a01','display-message','-p','-t','%2',
        '#{session_name} #{pid} #{pane_pid} #{pane_dead}')=='WF-O-CL1307-a01-coord 503573 2979329 1'.replace('-coord ','-coord26 '))
    budget=d['budget']
    need(budget['memory']==24*G and budget['reserve']==4*G and budget['other_ram']==0)
    # Dynamic K6 charge at admission and again in the bridge. Never repeat a claim.
    start=time.monotonic_ns()
    maxwait=d['until_ns']-time.time_ns()-(budget['seconds']+120)*10**9
    success=False
    announced=False
    while True:
        live()
        need(time.monotonic_ns()-start<maxwait and time.time_ns()+(budget['seconds']+90)*10**9<d['until_ns'])
        obs=preflight()
        other=obs['k6']['increment']
        required=other+budget['memory']+budget['reserve']
        fits=(obs['free']>required and min(int(x['info'][4]) for x in obs['gpu'])>=sum(d['vram'].values()))
        if fits and success:
            print('WF26C_ADMIT',time.time_ns(),obs['free'],other,required,flush=True)
            break
        if not fits and not announced:
            print('WF26C_ROOM',time.time_ns(),obs['free'],other,required,flush=True)
            announced=True
        success=fits
        time.sleep(5 if fits else 60)
    live()
'''+s[b:]
write('registrar.py',s)
write('launch.template',t(old/'launch.template'))
put(out/'changes.diff',''.join(changes))
print(h(out/'changes.diff'))
