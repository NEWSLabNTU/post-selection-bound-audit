"""Appended to wire24.py. Only the original 241 coordinator calls this producer."""
def sealed(name):
    import fcntl
    fd=int(os.environ.pop(name))
    need(fd>=3 and os.readlink('/proc/self/fd/'+str(fd))=='/memfd:'+name+' (deleted)')
    s=os.fstat(fd)
    need(stat.S_ISREG(s.st_mode) and s.st_uid==UID and s.st_nlink==0 and 0<s.st_size<=LIMIT)
    mask=fcntl.F_SEAL_SEAL|fcntl.F_SEAL_WRITE|fcntl.F_SEAL_GROW|fcntl.F_SEAL_SHRINK
    need(fcntl.fcntl(fd,fcntl.F_GET_SEALS)&mask==mask)
    data=os.pread(fd,s.st_size,0)
    os.close(fd)
    need(len(data)==s.st_size)
    return parse(data)
def send_one():
    harden()
    need(len(sys.argv)==2 and sys.argv[0]==str(CODE/'coord_once.py'))
    layout=sys.argv[1]
    m=check_code(layout)
    me=physical(os.getpid(),False,layout)
    anchor=sealed('WF_AUTH_PIN')
    bundle=sealed('WF_ADMIN_DATA')
    decode(bundle,anchor)
    origin=intent(anchor,me['leader'],layout)
    ready=parse(exact(STATE/'READY',anchor['ready']))
    need(ready['registration']==anchor['registration'] and ready['role']==OP and ready['run']==RUN)
    need(digest(ready['challenge']))
    check_reg(ready['registration'],ready['physical'],m['wf_main.py'])
    with channel() as s:
        s.connect(SOCK)
        peer=Peer(s,True,layout)
        try:
            need(peer.identity==ready['physical'])
            tag=peer.receive()
            need(digest(tag['nonce']) and tag==dict(nonce=tag['nonce'],ready=anchor['ready'],
                 registration=anchor['registration'],operator=peer.identity,producer=me))
            peer.send(dict(tag=tag,anchor=anchor))
            c=peer.receive()
            need(c['nonce']==tag['nonce'] and c['anchor']==sha(wire(anchor)))
            bound=parse(exact(STATE/'COMMITMENT',c['commitment']))
            need(bound['channel']==tag and bound['anchor']==anchor and bound['intent']==origin)
            peer.live()
            peer.send(bundle)
            reply=peer.receive()
            need(reply['channel']==tag)
            receipt=reply['receipt']
            out=parse(exact(STATE/'WF_RETURN',receipt))
            need(out['channel']==tag)
            result=out['result']
            need(set(result)=={'received','handover'})
            h=parse(exact(ORIG/'O.handover.json',result['handover']))
            r=parse(exact(HOME/(RUN+'.server23')/'received.json',result['received']))
            need(h['authority']==anchor['decision'] and h['received']==result['received'])
            need(h['order']==anchor['order'] and h['gpu']['apps']==[] and h['downstream_release'] is False)
            need(len(r['o_pins'])==39 and r['o_wait']['shell_rc']==r['o_wait']['outer_rc']==0)
            need(r['downstream_release'] is False and r['o_priority']['mtr06_release']==anchor['release'])
            peer.live()
            peer.send(dict(ack=receipt,nonce=tag['nonce']))
            need(peer.receive()==dict(end=receipt))
            publish('COORD_RETURN',dict(receipt=receipt,result=result,at=time.time_ns()))
        finally:peer.close()

if __name__=='__main__':
    try:send_one()
    except BaseException:
        try:publish('COORD_HOLD',dict(at=time.time_ns(),pid=os.getpid()))
        except BaseException:pass
        sys.exit(42)
