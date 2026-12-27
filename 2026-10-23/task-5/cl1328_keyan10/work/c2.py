from base28 import *
fullcheck(A)
p=t(q(10))
p=change(p,"status=int(rc) if rc.isdigit() else None)", "status=int(rc) if rc.isdigit() else None,**({'literal_blank':rc==''} if pane=='%3' else {}))")
p=change(p,"    if coord['dead']:\n        # Missing","    history=raw\n    events=None\n    if coord['dead']:\n        # Missing")
p=change(p,"    if not coord or not coord['dead'] or coord['status']!=0:return 6", """    if not coord or not coord['dead']:return 6
    if coord['status']==0:return 0
    if not (FINAL and LAYOUT==C2 and coord['status'] is None and coord['literal_blank'] and events==[]):return 6
    need(coord['pane']=='%3' and coord['pid']==3289404 and leader['tick']==16066735)
    need(bh=='ff98a90b61fcd5e278bd0c6c101d82cb2582c7b2cb894f5531e58e64c804a2d1')
    need(pin(L/'RETURN25')=='d533914c7f69458bc861357400290e6c270c0343ed4c9636b4bba01c40a9e1b0')
    need([z.strip() for z in history.splitlines() if z.strip().startswith('O_RECEIVED_ONLY')]==
         [' '.join(('O_RECEIVED_ONLY',order,bh,pin(L/'RETURN25')))])
    def blank():
        v=cmd('/usr/bin/tmux','-N','-L','WFO1307a01','display-message','-p','-t','%3',
            '#{session_name}|#{pid}|#{pane_id}|#{pane_pid}|#{pane_dead}|#{pane_dead_status}|#{pane_dead_signal}|x')
        need(v==RUN+'-coord26c|503573|%3|3289404|1|||x')
    blank()
    z=Path('/proc/3289404/stat')
    if exists(z):
        fields=z.read_bytes().rsplit(b')',1)[1].split()
        need(fields[:2]==[b'Z',b'503573'] and fields[19]==b'16066735')
    blank()
    ruling='@RULING@'
    need(re.fullmatch('[0-9a-f]{64}',ruling) and len(set(ruling))>1)
    emit('C2_EXCEPTION',ruling=ruling,order=order,body=bh,returned=pin(L/'RETURN25'),status=None)""")
p=p.replace('@FINAL@','True').replace('@ORDER@',h(O/'event26.json')).replace('@DECISION@',sha(wire(json.loads(t(O/'event26.json'))['decision'])))
put(R/'final28.src',p)
u=t(q(11))
u=change(u,"        need(pane['dead']==1 and type(pane['status']) is int and pane['status']==0)", """        need(pane['dead']==1)
        if pane['status'] is None:
            need(suffix=='-coord26c' and pane['literal_blank'] is True and sole('PREDECESSOR')==pane)
            need(sole('ADMIN_FAULT')=={'normalized':[]})
            ruling=self.a['C2_ruling']
            need(digest(ruling) and ruling==self.pins['first_read'])
            need(sole('C2_EXCEPTION')==dict(ruling=ruling,order=reg['order'],status=None,
                body=sha(wire(b)),returned=p['RETURN25']))
            need(sha(wire(b))=='ff98a90b61fcd5e278bd0c6c101d82cb2582c7b2cb894f5531e58e64c804a2d1')
            need(p['RETURN25']=='d533914c7f69458bc861357400290e6c270c0343ed4c9636b4bba01c40a9e1b0')
            v=t.run('/usr/bin/tmux','-N','-L','WFO1307a01','display-message','-p','-t','%3',
                '#{session_name}|#{pid}|#{pane_id}|#{pane_pid}|#{pane_dead}|#{pane_dead_status}|#{pane_dead_signal}|x')
            need(v in (s.RUN+'-coord26c|503573|%3|3289404|1|||x',s.RUN+'-coord26c|503573|%3|3289404|1|0||x'))
        else:need(type(pane['status']) is int and pane['status']==0)""")
put(R/'control24.py',u)
put(R/'delta.diff',diff(t(q(10)),p,'receipt26.src')+diff(t(q(11)),u,'control24.py'))
ast.parse(u);ast.parse(p.split("<<'WF_ADMIN_ONLY'\n")[1].split('\nWF_ADMIN_ONLY')[0])
print(h(R/'delta.diff'),h(R/'final28.src'),h(R/'control24.py'))
