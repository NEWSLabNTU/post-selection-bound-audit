from base26 import *
import difflib
cb=Y/'coordB2'
assert h(C/'registrar.py')=='c4c9edb7b1e5e145d9391636031d5d634e29355f3be7edfab469da7319fc7bc4'
assert h(C/'event26.json')=='92453f08dee4628d7925d8dd6d8ce1fec1b339fc072de179b8ca692ec060823c'
assert h(log(9742))=='2c94961f83c24f17007649497c4dd29f7562f8765671768dee8154548897659c'
delta=[]
def step(k,s):
 old=t(C/k)
 s=s.replace("'/home/thsxw/WF_COORD26'","'/home/thsxw/WF_COORD26B'").replace("+'-coord'","+'-coord26'")
 s=s.replace("contract.RUN+'-coord '","contract.RUN+'-coord26 '")
 delta.extend(difflib.unified_diff(old.splitlines(True),s.splitlines(True),fromfile='old/'+k,tofile='new/'+k))
 ast.parse(s if k.endswith('.py') else s.split("<<'ONLY'\n")[1].split('\nONLY')[0])
 put(cb/k,s)
 print(k,h(cb/k))
s=t(C/'registrar.py')
s=s.replace("    for ext in (",'''    # First coordinator retained; never resume a formal issue.
    old=HOME/'WF_COORD26'
    read(old/'event26.json','92453f08dee4628d7925d8dd6d8ce1fec1b339fc072de179b8ca692ec060823c')
    need(run('/usr/bin/tmux','-N','-L','WFO1307a01','display-message','-p','-t','%1',
        '#{session_name} #{pid} #{pane_pid} #{pane_dead} #{pane_dead_status}')=='WF-O-CL1307-a01-coord 503573 2548266 1 47')
    for ext in (''')
s=s.replace("    need(obs['k6']['increment']<=budget['other_ram'])\n    need(obs['free']>budget['other_ram']+budget['memory']+budget['reserve'])","    need(obs['free']>max(obs['k6']['increment'],budget['other_ram'])+budget['memory']+budget['reserve'])")
s=s.replace('    except BaseException:sys.exit(47)',"""    except BaseException as err:
        tb=err.__traceback__
        where=[]
        while tb:
            code=tb.tb_frame.f_code
            where.append((Path(code.co_filename).name,code.co_name,tb.tb_lineno))
            tb=tb.tb_next
        print('WF26B_ADMIN_FAULT',type(err).__name__,json.dumps(where),flush=True)
        sys.exit(47)""")
step('registrar.py',s)
step('launch.template',t(C/'launch.template'))
put(cb/'changes.diff',''.join(delta))
print(h(cb/'changes.diff'))
