"""Harness and source edits after the first readers (walk/ on the PC). Each edit must match once."""
from pathlib import Path
from fix_q import edit,W
T=W.parent
if __name__=='__main__':
    edit(T/'ocert_src_r4/build.py',

    ("    if s=='07':\n        t=once(t,\"    import peer07\\n","    # A run takes about 2.8 h (request r2); one that cannot end inside the permitted window would only use up the number.\n"
     "    t=once(t,\"                if proof['ready']:break\\n\",\"                late=time.time_ns()+4*3600*10**9>=g['until_ns']\\n                if proof['ready'] and not late:break\\n\")\n"
     "    t=once(t,\"                if time.time_ns()+130*10**9>=g['until_ns']:\\n\",\"                if late:\\n\")\n"
     "    if s=='07':\n        t=once(t,\"    import peer07\\n"))
    edit(W/'pack08b.py',("B08=TAIL/'b08_r2'","B08=TAIL/'b08_r3'"))
    edit(W/'pack_ocert.py',("('ocert'+s+'_r3')","('ocert'+s+'_r4')"))
    edit(W/'compile39.py',("T/'b08_r2'/n","T/'b08_r3'/n"),("'receive08b.py')]","'receive08b.py','wire08b.py')]"),("'ocert08_r3':sorted((T/'ocert08_r3')","'ocert08_r4':sorted((T/'ocert08_r4')"),("'ocert07_r3':sorted((T/'ocert07_r3')","'ocert07_r4':sorted((T/'ocert07_r4')"))
    edit(W/'run08b.py',
    ("case=sys.argv[2] if len(sys.argv)>2 else 'normal'\n",""),
    ("def issue(tk,impl):return shell(T.packet(impl,tk,sha(tk),*documents()))\n","""def issue(tk,impl,seen):return shell(T.packet(impl,tk,sha(tk),*documents(),b'2026-12-22T00:00:00+08:00\\n'+enc(seen)+b'2026-12-22T00:00:01+08:00\\n'))
# scenario -> the row that the classifier must name, the state that the collector must report
WANT=dict(gpu=('RESOURCE_MARGIN','SEALED'),ram=('RESOURCE_MARGIN','SEALED'),driver=('CARD_OTHER','NOT_APPLICABLE'),diag=('EARLIER','NOT_APPLICABLE'),
          stage=('STAGE','NOT_APPLICABLE'),produce=('STAGE','NOT_APPLICABLE'),clean=('CLOSED','NOT_SENT'))
"""),
    ("    tk,impl=ticket(seen);rc,out,err=issue(tk,impl)\n","""    tk,impl=ticket(seen);scenario=json.loads((root/'fix.json').read_bytes())['scenario'];pc=None
    if WANT[scenario][0]!='RESOURCE_MARGIN':
        try:issue(tk,impl,seen);pc='sent'
        except ValueError:pc='refused on the PC'
        T.classified=lambda raw:sha(enc(seen))   # the program on the host must refuse by itself as well
    rc,out,err=issue(tk,impl,seen)
"""),
    ("    show('original_tree',unchanged=tree(root/'h/MT139-CL1311-08-a01')==before,","    same=tree(root/'h/MT139-CL1311-08-a01')==before\n    show('original_tree',unchanged=same,"),
    ("seconds=round(time.time()-began,1))\n","""seconds=round(time.time()-began,1))
    got=(seen and seen['row'],z and z['state']);ok=got==WANT[scenario] and same and pc in (None,'refused on the PC')
    print('PASS' if ok else 'FAIL','scenario',scenario,'| got',got,'| want',WANT[scenario],'| sender',pc);sys.exit(not ok)
"""))
    edit(W/'cases08b.py',
    (" ('one diagnostic missing',dict(after=lambda c:c.away(diag(7))),held('reconcile')),"," ('one diagnostic missing',dict(after=lambda c:c.away(diag(7))),refused('UNCLEAR')),"),
    ("c.write(TOP/'audit/diagnostics/9999.json',b'{}\\n')),held('reconcile')),","c.write(TOP/'audit/diagnostics/9999.json',b'{}\\n')),refused('UNCLEAR')),"),
    ("dict(after=lambda c:c.touch(diag(9))),held('seal')),","dict(after=lambda c:c.touch(diag(9))),refused('UNCLEAR')),"),
    ("dict(after=lambda c:c.touch(TOP/'certificate.json')),held('seal')),","dict(after=lambda c:c.touch(TOP/'certificate.json')),refused('UNCLEAR')),"),
    ("refused('CARD_OTHER')),\n]\n","""refused('CARD_OTHER')),
 ('the resource ticket had run out',dict(before=lambda c:c.edit(BASE/'reserved/received',lambda z:z['resource']['schedule'].update(expires_ns=(TOP/'HOLD').stat().st_mtime_ns))),refused('CARD_OTHER')),
 ('the resource ticket still ran',dict(before=lambda c:c.edit(BASE/'reserved/received',lambda z:z['resource']['schedule'].update(expires_ns=(TOP/'HOLD').stat().st_mtime_ns+10**9))),held('original')),
 ('an accepted file has a second name',dict(before=lambda c:(os.link(TOP/'release.json',root/'second'),c.undo.append(lambda:os.remove(root/'second')))),refused('UNCLEAR')),
 ('a window file has a second name',dict(before=lambda c:(os.link(diag(3),root/'second'),c.undo.append(lambda:os.remove(root/'second')))),refused('UNCLEAR')),
 ('a needed file is missing before the ticket',dict(before=lambda c:c.away(BOX/'cold/certificate/RUNTIME_END.json')),refused('UNCLEAR')),
]
# Tickets that the sender must refuse on the PC, where a refusal costs nothing.
def without(k):
    def f(z):del z[k]
    return f
PC=[('no '+k,without(k)) for k in sorted(T.KEYS)]+[('another key',lambda z:z.update(note='x')),('another run',lambda z:z.update(run='MT139-CL1311-08-a02')),('another scope',lambda z:z.update(scope='x')),
    ('another start record',lambda z:z['original'].update(START='1'*64)),('another mark',lambda z:z['original'].update(HOLD='1'*64)),('another classification',lambda z:z.update(classified='1'*64)),
    ('not PASS',lambda z:z.update(verdict='HOLD')),('another package',lambda z:z.update(implementation='1'*64)),('another ruling',lambda z:z.update(ruling='1'*64)),('another review',lambda z:z.update(independent_review='1'*64)),('another request',lambda z:z.update(request='1'*64))]
def sender():
    bad=0;s=seen();tk,impl=K.ticket(s);line=b'x\\n'+enc(s);give=lambda t,l=line:T.packet(impl,t,sha(t),*K.documents(),l)
    assert give(tk)
    for name,f in PC+[('saved classification of another row',None),('saved classification without its line',None),('two classification lines',None)]:
        z=json.loads(tk);l=line
        if f:f(z)
        elif 'another row' in name:o=dict(s,row='EARLIER');z['classified']=sha(enc(o));l=enc(o)
        elif 'without' in name:l=b'STOP ValueError\\n'
        else:l=line+enc(s)
        try:give(enc(z),l);r='sent'
        except (ValueError,KeyError) as e:r=type(e).__name__
        bad+=r=='sent';print('PASS' if r!='sent' else 'FAIL','sender',name,'|',r)
    return bad
"""),
    ("rcs,o,e=K.issue(tk,impl);","rcs,o,e=K.issue(tk,impl,s);"),
    ("    before=K.tree(TOP);bad=0;base=None\n","    before=K.tree(TOP);bad=sender() if part==0 else 0;base=None\n"))
    edit(W/'cases_ocert2.py',
    ("not got[1 if code!=47 else 2],","not got[1] and not got[2],"),
    ("        if 'free' in change:c.edit(","        if 'free' in change or 'blocks' in change:c.edit("),
    ("        sender_case('sender: first number of 08 exists'","""        sender_case('sender: the other old program has not ended','08',lambda c:c.away(OLD['07']/'EXIT'))
        sender_case('sender: the other old launcher has not ended','08',lambda c:c.away(Path(str(OLD['07'])+'_code')/'EXIT'))
        sender_case('sender: the other old certificate folder exists','08',mk(OLD['07']/'certificate'))
        sender_case('sender: misspelled key','08',nothing,{('authorty' if k=='authority' else k):v for k,v in G('08').items()})
        sender_case('sender: a digest that is none','08',nothing,G('08',old_hold='x'))
        sender_case('sender: first number of 08 exists'"""),
    ("        host_case('main C ledger changed'","""        host_case('room, but the run would pass the end of the window','08',card(ahead=1798473540000000000-time.time_ns()-3*3600*10**9),want('75',True))
        host_case('disk: 7 GiB, then 8','08',card(free=8192,blocks=7),DONE,during=later('07_absent',blocks=8))
        def slow(c):c.edit(old/'HOLD',lambda z:z.update(error='TimeoutExpired'))
        c=Change();slow(c);gg=G('08');c.back()
        host_case('old number ended while waiting for another reason, digest granted','08',slow,DONE,gg)
        host_case('main C ledger changed'"""),
    ("    sender_case('sender: memory added to the ruling','07'","""    sender_case('sender: the other old program has not ended','07',lambda c:c.away(OLD['08']/'EXIT'))
    sender_case('sender: the other old launcher has not ended','07',lambda c:c.away(Path(str(OLD['08'])+'_code')/'EXIT'))
    sender_case('sender: the other old certificate folder exists','07',mk(OLD['08']/'certificate'))
    sender_case('sender: misspelled key','07',nothing,{('old_hld' if k=='old_hold' else k):v for k,v in G('07').items()})
    sender_case('sender: memory added to the ruling','07'"""),
    ("if group=='f':\n","""def broken(age,cmdline=None):
    \"\"\"The folder of 08 that a broken-off delivery leaves behind.\"\"\"
    def f(c):
        CODE['08'].mkdir();t=time.time()-age;os.utime(CODE['08'],(t,t))
        if cmdline:proc(4248,cmdline=b'/bin/bash\\0'+str(CODE['08']).encode()+os.sep.encode()+b'job.sh\\0')(c)
    return f
if group=='f':
    host_case('delivery of 08 broke off long ago','07',together(broken(700),card(free=8192)),DONE)
    host_case('delivery of 08 is under way','07',together(broken(0),card(free=16383)),DONE,during=later('08B_passed',free=16384))
    host_case('08 waits in its folder for long','07',together(broken(700,True),card(free=16383)),DONE,during=later('08B_passed',free=16384))
    host_case('two places need 16 GiB of disk','07',card(free=16384,blocks=15),DONE,during=later('08B_passed',blocks=16))
"""))
    print('ok')
