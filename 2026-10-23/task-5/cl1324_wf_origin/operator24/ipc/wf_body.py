"""Appended to wire24.py by static packaging. Main for the single WF pane."""
def wf_main():
    import types
    harden()
    need(len(sys.argv)==2 and sys.argv[0]==str(CODE/'wf_main.py'))
    layout=sys.argv[1]
    m=check_code(layout)
    me=physical(os.getpid(),True,layout)
    need(not list(STATE.iterdir()))
    entry=types.ModuleType('_o_operator_entry')
    exec(compile(exact(CODE/'operator_entry24.py',m['operator_entry24.py']),
                 'operator_entry24.py','exec',dont_inherit=True),vars(entry))
    parent=exact(CODE/'wf_parent24.py',m['wf_parent24.py'])
    event=exact(CODE/'event241.py',m['event241.py'])
    peer=None
    tag=None
    def await_original(reg):
        nonlocal peer,tag
        check_reg(reg,me,m['wf_main.py'])
        with channel() as listener:
            listener.bind(SOCK)
            listener.listen(1)
            ready=publish('READY',dict(registration=reg,physical=me,challenge=secrets.token_hex(32),
                    host='newslab-server-241',role=OP,run=RUN,at=time.time_ns()))
            conn,_=listener.accept()
        conn.setsockopt(socket.SOL_SOCKET,socket.SO_PASSCRED,1)
        peer=Peer(conn,False,layout)
        nonce=secrets.token_hex(32)
        tag=dict(nonce=nonce,ready=ready,registration=reg,operator=me,producer=peer.identity)
        peer.send(tag)
        msg=peer.receive()
        need(set(msg)=={'tag','anchor'} and msg['tag']==tag)
        anchor=msg['anchor']
        need(anchor['registration']==reg and anchor['ready']==ready and digest(anchor['decision']))
        need(anchor['authority']==COORD and anchor['run']==RUN)
        origin=intent(anchor,peer.identity['leader'],layout)
        saved=publish('COMMITMENT',dict(channel=tag,anchor=anchor,intent=origin,at=time.time_ns()))
        peer.send(dict(nonce=nonce,anchor=sha(wire(anchor)),commitment=saved))
        packet=decode(peer.receive(),anchor)
        need(intent(anchor,peer.identity['leader'],layout)==origin)
        peer.live()
        need(physical(os.getpid(),True,layout)==me)
        check_reg(reg,me,m['wf_main.py'])
        check_code(layout)
        publish('DELIVERY',dict(channel=tag,decision=anchor['decision'],at=time.time_ns()))
        return packet
    try:
        result=entry.serve_once(m['wf_main.py'],parent,event,await_original)
        peer.live()
        record=publish('WF_RETURN',dict(result=result,channel=tag,at=time.time_ns()))
        peer.send(dict(receipt=record,channel=tag))
        need(peer.receive()==dict(ack=record,nonce=tag['nonce']))
        peer.live()
        peer.send(dict(end=record))
    finally:
        if peer is not None:peer.close()

if __name__=='__main__':
    try:wf_main()
    except BaseException:
        try:publish('WF_HOLD',dict(at=time.time_ns(),pid=os.getpid()))
        except BaseException:pass
        sys.exit(41)
