"""Render the read-only administrative selector. Bind actual order separately."""
def adapt(r,layout,old,ev,dec):
    def swap(a,b):
        nonlocal r
        if r.count(a)!=1:raise ValueError(a)
        r=r.replace(a,b)
    swap("LAYOUT='"+old+"'","C2='"+old+"'\nNEXT='"+layout+"'")
    swap("'/usr/bin/tmux','-L'","'/usr/bin/tmux','-N','-L'")
    swap("""    coord=pane(RUN+'-coord26c')
    need(coord and coord['pane'] not in ('%0','%1','%2') and coord['pid'] not in (2548266,2979329))""","""    predecessor=pane(RUN+'-coord26c')
    need(predecessor and predecessor['pane']=='%3' and predecessor['pid']==3289404)
    emit('PREDECESSOR',**predecessor)
    scope=record(L/'REGISTRAR25')
    LAYOUT=scope['layout'] if scope is not None else NEXT
    need(LAYOUT in (C2,NEXT))
    if LAYOUT==C2:
        order='"""+ev+"""'
        decision='"""+dec+"""'
        root=HOME/'WF_COORD26C'
        prefix='WF26C_'
        coord=predecessor
    else:
        order='@ORDER@'
        decision='@DECISION@'
        root=HOME/'WF_COORD27R'
        prefix='WF27_'
        coord=pane(RUN+'-coord27')
        need(coord and coord['pane'] not in ('%0','%1','%2','%3') and coord['pid'] not in (2548266,2979329,3289404))
        if scope is not None:
            need(predecessor['dead']==1 and predecessor['status']==47)
            need(not exists(Path('/proc/3289404')))
    # Never reinterpret a missing, stale or unrecognized order as a valid route.
    event=record(root/'event26.json')
    need(pin(root/'event26.json')==order and event['layout']==LAYOUT)
    need(sha(wire(event['decision']))==decision and event['decision']['run']==RUN)
    need(sha(read(root/'LAYOUT.json'))==LAYOUT)
    need(event['decision']['budget']['seconds']==14400)
    emit('ROUTE',layout=LAYOUT,order=order,decision=decision,until_ns=event['decision']['until_ns'])""")
    swap("    notice=None\n    try:","    notice=None\n    passive=verified=False\n    try:")
    swap("            match=re.fullmatch(r'WF26C_(ROOM|ADMIT)", """            if LAYOUT==NEXT:
                entry=re.fullmatch(r'PASSIVE_PREDECESSOR ([0-9]{1,20}) ([0-9]{1,10})',line.strip())
                if entry:
                    need(int(entry[2])==coord['pid'] and 0<int(entry[1])<=time.time_ns())
                    passive=True
                entry=re.fullmatch(r'PREDECESSOR_VERIFIED ([0-9]{1,20}) ([0-9a-f]{64})',line.strip())
                if entry:
                    need(predecessor['dead']==1 and predecessor['status']==47 and 0<int(entry[1])<=time.time_ns())
                    verified=True
                    emit('VERIFIED_EXIT',pid=3289404,at_ns=int(entry[1]),fault_sha=entry[2])
            match=re.fullmatch(prefix+r'(ROOM|ADMIT)""")
    swap("        raw=''\n        notice=None","        raw=''\n        notice=None\n        passive=verified=False")
    swap("line.startswith('WF26C_ADMIN_FAULT ')","line.startswith(prefix+'ADMIN_FAULT ')")
    swap("""    order='@ORDER@'
    decision='@DECISION@'
    root=HOME/'WF_COORD26C'
    expected=[PY,'-I','-B',root/'registrar.py']
    scope=record(L/'REGISTRAR25')""","""    expected=[PY,'-I','-B',root/'registrar.py']""")
    swap("""            event=record(root/'event26.json')
            need(pin(root/'event26.json')==order and event['layout']==LAYOUT)
            need(sha(wire(event['decision']))==decision and event['decision']['run']==RUN)
            need(pane(RUN+'-coord26c')==coord and not exists(L/'REGISTRAR25'))""","""            need(pane(coord['session'])==coord and not exists(L/'REGISTRAR25'))""")
    swap("            if not FINAL and notice and notice['kind']=='ROOM':","""            if not FINAL and passive and not verified and not predecessor['dead']:
                need(notice is None and LAYOUT==NEXT)
                prev=live(3289404,[PY,'-I','-B',HOME/'WF_COORD26C'/'registrar.py'],503573,16066735)
                need(prev and prev['argv_sha']=='b1b5d78c23e0bc8f71675cc189e835f09fda2384ec0377a88285c357f2ea24b3')
                need(not exists(L/'REGISTRAR25'))
                emit('PASSIVE_PREDECESSOR',original=prev,successor=proc,registered=False,terminal_unknown=True)
                return 0
            if not FINAL and verified and notice is None:
                emit('PREDECESSOR_CLEARED',registered=False,terminal_unknown=True)
                return 0
            if not FINAL and verified and notice and notice['kind']=='ROOM':""")
    swap("    if assigned and alloc:\n        leader=assigned['leader']","""    if assigned and alloc:
        leader=assigned['leader']
        if LAYOUT==C2:need(leader['tick']==16066735)""")
    return r
