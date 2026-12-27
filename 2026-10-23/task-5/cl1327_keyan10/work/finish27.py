from base27 import *
a=t(O/'registrar_r2.py')
s=a.replace("WF_COORD27","WF_COORD27R")
s=change(s,'def k6():','def once_k6():')
s=change(s,'    price=k6()','    price=once_k6()')
s=change(s,'def predecessor():','''def k6():
    # Bridge only. No re-entry and no modification of its lock. The caller
    # remeasures site memory and checks room/time after this call.
    deadline=time.monotonic_ns()+90*10**9
    while True:
        need(time.time_ns()+(14400+10)*10**9<BRIDGE_END and time.monotonic_ns()<deadline)
        try:price=once_k6()
        except Closing:
            time.sleep(2)
            continue
        need(time.time_ns()+14400*10**9<BRIDGE_END)
        return price

def predecessor():''')
s=change(s,'    body,reply,pin=b.on_slot','    global BRIDGE_END\n    BRIDGE_END=d["until_ns"]\n    body,reply,pin=b.on_slot')
ast.parse(s)
z=t(O/'launch.template')
v=z.replace("WF_COORD27","WF_COORD27R")
for key,data in [('registrar_r3.py',s),('launch_r3.template',v),('r3.diff',diff(a,s,'registrar.py')+diff(z,v,'launch.template'))]:
 put(O/key,data);print(key,h(O/key))
