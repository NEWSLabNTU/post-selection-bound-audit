"""Inside the authenticated original A23 operator's current process only.
The original operator supplies the reference of the actual exclusive handover
at verified load time. No permission is derived from a file or caller-set flag.
"""
from contextlib import contextmanager
from datetime import datetime
from hashlib import sha256
from pathlib import Path
from types import SimpleNamespace
import ctypes as C
import json
import os
import re
import sys
import threading
import time

T=Path('D:/Codex/2026-10-23/task-5')
HERE=T/'cl1328_wf_origin/aux_28i_parent/step_q/step_q4/step_q5/step_q7/step_30b/step_30d/host'
RUNTIME='07c96337729e3c4c986e8f5660a97cb475c4c04842606be2654b37892af57de9'
IMAGE='0beabeba30226d5827debab34d911603805151e66a7a7ed0bee8288a2aa8210f'
ORIGINAL='a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2'
REQUEST='914e950288653fcffca53d339e81da14183b7797ece54088eb64e53c4ca08cee'
PIN={
    36:('cl1328_wf_origin/aux_28i_parent/parent28i.py','f14e30a18b0b802b7444525a081350b41d3133963be2790d50daafd01d9757d3'),
    24:('cl1328_wf_origin/aux_parent_direct28/direct28_final.py','2f33162562674ff46400d0df35fc34b05b4550f24f6c1cfe5ce5b3eecfa4a273'),
    21:('cl1328_wf_origin/custody_pc41/supervisor41_final.py','990f687a81f9fbbb6d2c494005bf95a753b112c7f27f5d5e67e4b39e40249703'),
    22:('cl1328_wf_origin/custody_pc41/parent41_final.py','57a26a0a966338d0f80cdfefe77e057d58d69f7bd0925c6936cde723490e1070'),
    23:('cl1328_wf_origin/aux_parent_direct28/custody28.py','affe56e774b1148f2c4cc1ef657bf7a9c04337a9f93318fe0ec15edc3ba9214c'),
    20:('cl1328_wf_origin/custody_probe39/handles39.py','83de860919f605cba382efde34023ad2701f870db68de5f3d6f1c6f621f2db8a'),
    7502:('cl1328_wf_origin/aux_28i_parent/step_q/loader_q.py','e89276a9fb57a17f1ccb8914abb51626cf21e882a96ee3d7c0af747f37db5449'),
    7651:('cl1328_wf_origin/aux_28i_parent/step_q/step_q4/held_q4.py','a5056cdb467cb3419b58f86f7aba4bcfeab0c1b8f5e4ccb552a22e7d2cb2e8ff'),
    8811:('cl1328_wf_origin/aux_28i_parent/step_q/step_q4/step_q5/step_q7/step_30b/step_30d/window30d.py','a77fe8d98ceaea20c263225ea8bbbc1ac6a022bd6ed1309a3aa5f7fb9e4c8ca1'),
    8760:('cl1328_wf_origin/aux_28i_parent/step_q/step_q4/step_q5/step_q7/step_30b/records/observe30b_r2.txt','f772887d8127ce436da84d968c75c61a371c066650613f4c68089b811f7ca3b7'),
    8416:('cl1328_wf_origin/custody_pc41/writer41.py','110596605aed98af645e90671f31422aae8b930ebf6654277a2cbd25a2e1b363'),
    8852:('cl1328_wf_origin/custody_pc41/WRAPPER41.diff.txt','c81ddc1ee2dda4bf55810ccd92d5618e5726a2c8be700abb9d5790aaeeb6c66b'),
    8422:('cl1328_wf_origin/evidence_link_pc_1228/once28/pc_receipt.py','0cf4a85196fafa0435d27a66555fb334903d9c78400192fc679fab6b017c8728'),
    8191:('cl_mainline_coord_resume_20261226/takeover/READ_WF241_EXISTING_SUMMARY_CONDITIONAL_20261228.md','84b01d5b141ff3ddd7228d8bf1c467a9b4da8276bcb042d45f74134dfb8535e4'),
    3081:('cl_mainline_coord_resume_20261226/takeover/records/owner_wfsummary28.json','765f2a1ecf5b89f8205ea831f60e6abdd94a7730c1b02e1bf9a25dbf27287292'),
    8281:('cl_mainline_coord_resume_20261226/takeover/AUX_NEXT_29Q7.md','9db761439fcf47f4a6c25e135e0c031294374426a0d6af38b0020c03a0c6ea41'),
    8424:('cl1328_wf_origin/grant28.py','78860cbb12665c2dd04b5a98c8534b1432338d62aa5200083d927d10b957b9cb'),
    8221:('cl1328_wf_origin/evidence_link_pc_1228/once28/HANDOFF_WF241_IDENTITY_AM28_r2.md','c10d19e711a6991cc620424ad839c605bf6c5f36f2f4e8b26258a418286c19f8'),
    8273:('cl1328_wf_origin/aux_28i_parent/step_q/step_q4/step_q5/step_q7/step_30b/HANDOFF_WF_30B.md','351f383f60f88324b39c9d4fe973a228fd48628113c3c98132c39152f4ad7ebb'),
    8826:('cl1328_wf_origin/aux_28i_parent/step_q/step_q4/step_q5/step_q7/step_30b/step_30d/HANDOFF_WF_30D.md','300725cb7a06a4dd28e112db2cdbb77d7d3d2f6c917475f6e96a414aca6b4d2d'),
    7198:('cl_mainline_coord_resume_20261226/takeover/DISPATCH_A23_PARENT_28I.md','fb7ba3bac196d94d2acd010229331db4dd71a3f8ff9b8b17236b5aecb3f12059'),
    8800:('cl_mainline_coord_resume_20261226/takeover/PARALLEL_PORTS_30D.md','5ac34154d9ed0e189717122d6ef3ccf85102249b9043ca99eb94a915445249c4'),
    7652:('cl1328_wf_origin/aux_28i_parent/step_q/step_q4/LOCK_Q4.tsv','29710eb886353bd6705510c754ae5574b9a17df570892dfbc5250f0c192f3e4f'),
    8819:('cl1328_wf_origin/aux_28i_parent/step_q/step_q4/step_q5/step_q7/step_30b/step_30d/PORT_D.tsv','cd1250c0dfa010aec2155b8d360ab49c9471fac4fae20d342b97a7852eb0f55b'),
    8860:('cl_mainline_coord_resume_20261226/takeover/records/a23_30e_decision.json','5f2ba26280c7b79cba36496eb5a429e5eaaa759af25373215541add6972e4436'),
    8861:('cl_mainline_coord_resume_20261226/takeover/records/a23_30e_submission.json','14f6b951a678b8d0f124ae8968db4895b01f2e40772b8750ca68ad48bd929c77'),
    8862:('cl_mainline_coord_resume_20261226/takeover/records/a23_30e_public.json','a72fba27a0fd43fe0ae56a12ca1022eeec9288180cb9e146f5039962b4b4977b'),
    8863:('cl_mainline_coord_resume_20261226/takeover/records/a23_30e_control.txt','fab131bd5ad024da472d4563b0a3398645baf1d57cc59c66961e3689109e70d9'),
}
ORDER=(36,24,21,22,23,20,7502,7651)
BASIS=(3081,8424,8221,8191,7198,8281,8273,8800,8826,7652,8819)
TX='782b11dffe1eaa70a0af96bcc9633fda480d4ef8e232221006a095903c55ad91'
TRANSPORT='5c509dcd9183ab945037d6cfb1c9cab172ff0d3b46edbdaba96c99ca44ab8825'
PERIOD=(1798600868029650200,1798608068029650200)
OP='01a27483-73bf-7a93-9cc9-e91ebdeb2a23'
CHAIN='WF-MAIN-CL1313-a01'
_SESSION=globals().pop('__a23_session__',None)
_MUTEX=threading.Lock()
_HOLD=('HOLD',None,None)


def need(x):
    if not x:
        raise ValueError('HOLD')


def pin(x):
    return type(x) is str and re.fullmatch(r'[0-9a-f]{64}',x) and len(set(x))>1


def sha(raw):
    need(type(raw) is bytes)
    return sha256(raw).hexdigest()


def wire(value):
    return json.dumps(value,sort_keys=True,ensure_ascii=True,separators=(',',':'),allow_nan=False).encode()


def checked(b,h):
    need(pin(h) and sha(b)==h)
    return b


def part(i):
    name,h=PIN[i]
    return checked((T/name).read_bytes(),h)


def measured(i,raw,**bound):
    path=T/PIN[i][0]
    ns=dict(__name__='a23_verified_'+str(i),__file__=str(path),**bound)
    exec(compile(checked(raw,PIN[i][1]),str(path),'exec',dont_inherit=True),ns)
    return SimpleNamespace(**ns)


def image(base,patch,writer):
    # PC41 audit41.py 31-50, immutable hunks. Only the exact approved image may leave this function.
    origin=checked(base,ORIGINAL).decode().splitlines()
    delta=checked(patch,PIN[8852][1]).decode().splitlines()
    checked(writer,PIN[8416][1])
    output=[]
    pos=0
    for line in delta[2:]:
        if line.startswith('@@ '):
            at=int(line.split()[1][1:].split(',')[0])-1
            need(pos<=at<=len(origin))
            output.extend(origin[pos:at])
            pos=at
            continue
        need(line and line[0] in '-+ ')
        if line[0] in '- ':
            need(pos<len(origin) and line[1:]==origin[pos])
            pos+=1
        if line[0] in '+ ':
            output.append(line[1:])
    output.extend(origin[pos:])
    return checked(writer+b'\n'+('\n'.join(output)+'\n').encode(),IMAGE)


def runtime():
    need(sys.platform=='win32' and sys.version_info[:2]==(3,9) and sys.flags.isolated
         and sys.dont_write_bytecode and sys.flags.utf8_mode and Path.cwd()==T)
    need(Path(__file__).absolute()==HERE/'host30.py')
    exe=Path(sys.executable)
    need(exe.is_absolute())
    kernel=C.WinDLL('kernel32',use_last_error=True)
    get_name=kernel.GetModuleFileNameW
    get_name.argtypes=[C.c_void_p,C.c_wchar_p,C.c_uint32]
    get_name.restype=C.c_uint32
    buf=C.create_unicode_buffer(32768)
    n=get_name(None,buf,len(buf))
    need(0<n<len(buf) and Path(buf.value)==exe)
    return sha(checked(exe.read_bytes(),RUNTIME))


def inputs(public,keeper,api,d,now):
    # Retain the two distinct sources of authority. Require external
    # pins, interval and transport independently of both canonical file contents.
    need(type(public) is type(keeper) is tuple and len(public)==8 and len(keeper)==9)
    decision,submission,dp,sp,once,transport,first,last=public
    op,acct,task,purpose,ref,tx,current,begin,end=keeper
    need((op,acct,task,purpose)==(api.OP,'thsxw',api.CHAIN,api.PURPOSE))
    need((ref,tx)==(dp,once))
    need(all(pin(h) for h in (dp,sp,once,transport,current)))
    need(len({dp,sp,once,transport,current})==5)
    need(all(type(v) is int for v in (begin,first,now,last,end)))
    need(0<begin<=first<=now<last<=end)
    fixed=d.scope(api,once)
    expected=dict(issuer=d.COORD,decision='ALLOW_ONCE',directive=d.DIRECTIVE,original=d.ORDER,
                  fixed=fixed,path_ref='C3213',direct=PIN[24][1],support=PIN[23][1],
                  supervisor=PIN[21][1],parent=PIN[22][1],writer=PIN[8416][1],handles=PIN[20][1],
                  timeout=120,interpreter_flags=['-IB','-X','utf8'],runtime=RUNTIME,
                  transport_receipt=transport,exclusive=True,unused=True,no_inflight=True,
                  unrevoked=True,downstream_release=False,protected_marks=['spent','closed'],
                  not_before_ns=first,until_ns=last)
    need(checked(decision,dp)==wire(expected))
    need(checked(submission,sp)==wire(fixed))
    return dp,api.NS,1,once,sp,PIN[36][1],PIN[7502][1],RUNTIME


def local_record(api,keeper,anchor,principal,proc,exe,basis):
    op,acct,task,purpose,dp,once,current,begin,end=keeper
    # A single permanent component per approved instance. No change with PID,
    # clock, decision, transport or transaction. The existing parent owns FILE_CREATE.
    leaf='bound_'+sha(wire([api.NS,api.CHAIN,api.PURPOSE,1]))[:40]
    obj=dict(scope=purpose,account=acct,operator=op,custody_basis=basis,fixed_pin=dp,
             once=once,principal=principal,process=proc,parent_id=anchor,root_leaf=leaf,
             approved_runtime=exe,protected_ancestry=True,retain_after_close=True,
             single_original_call=True)
    raw=wire(obj)
    return raw,(sha(raw),dp,once,basis,anchor,leaf,begin,end)


@contextmanager
def observe_original(witness,receipt,d):
    # A read-attributes-only prebinding plus READ_CONTROL for the exact ACL.
    # Five non-delete-shared handles and this metadata reference survive the
    # whole call. 30D itself independently takes the exclusive directory handle.
    a,nt,cu,loan=witness.original()
    stamp=witness.birth(receipt)
    with a.CheckedStack() as stack:
        owner,sid,label=nt.my_user(stack)
        upper=witness.OpenChain(nt,a,stack)
        for k,name in enumerate(a.P.parts):
            upper.take(k,name)
        parents=tuple(upper.handles)
        need(len(parents)==5)
        leaf=a.component(a.leaf_for(label))
        buf=C.create_unicode_buffer(leaf)
        name=nt.Name(len(leaf.encode('utf-16-le')),C.sizeof(buf),C.addressof(buf))
        attrs=nt.Attrs(C.sizeof(nt.Attrs),parents[-1],C.pointer(name),0x40,None,None)
        h,io=nt.H(),nt.IO()
        rc=nt.create(nt.ref(h),0x00120080,nt.ref(attrs),nt.ref(io),None,0,3,1,0x00200021,None,0)
        need(rc==0)
        stack.callback(nt.close,h)
        need(io.information==1)
        def inspect():
            rows=tuple(a.observe(nt,v) for v in parents+(h.value,))
            ids=a.validate_chain(rows,6)
            rules=tuple(a.parent_acl(nt,v,sid) for v in parents)
            a.bind_prior(rows,label,rules,stamp)
            cu.bind(nt,h.value,sid,ids[-1])
            loan._match(nt,h.value,ids[-1])
            grant,pending,folder=witness.metadata(nt,h.value)
            need(grant & 0x00120080==0x00120080 and not grant & 0x10000 and not pending and folder==1)
            return ids[-1],label,d.process(nt)
        real=inspect()
        try:
            yield real
        finally:
            need(inspect()==real)
    need(stack.registered==stack.released==7)


def assemble(reference,api,d,now):
    # Only the entrusted operator can attest the actual handover, completed checks
    # of role, current source, one remaining use, exclusivity and no revocation.
    # The reference records that event. It does not grant a role or authorize use.
    need(pin(reference) and reference not in {h for _,h in PIN.values()}
         and reference not in (TX,TRANSPORT,RUNTIME,IMAGE,REQUEST,ORIGINAL))
    first,last=PERIOD
    need(first<=now<last)
    decision,submission,seal,record=tuple(part(i) for i in (8860,8861,8862,8863))
    dp,sp=PIN[8860][1],PIN[8861][1]
    # Independent date and transaction pins were received separately from these bytes.
    public=(decision,submission,dp,sp,TX,TRANSPORT,first,last)
    keeper=(OP,'thsxw',CHAIN,PIN[3081][1],dp,TX,reference,first,last)
    coordinator=inputs(public,keeper,api,d,now)
    need(seal==wire(coordinator))
    return coordinator,keeper,decision,submission,sha(record)


def _original(reference):
    rt=runtime()
    src=tuple(part(i) for i in ORDER)
    d=measured(24,src[1])
    api=measured(21,src[2])
    need(os.environ.get('CODEX_THREAD_ID') in (None,api.OP))
    coordinator,keeper,decision,submission,control=assemble(reference,api,d,time.time_ns())
    need(coordinator[-1]==rt)
    docs={i:part(i) for i in BASIS}
    evidence=tuple((i,sha(docs[i])) for i in BASIS)
    order=docs[8191]
    need(sha(docs[3081])==api.PURPOSE)
    need((d.IMAGE,api.ORIGINAL,api.REQ)==(IMAGE,ORIGINAL,REQUEST))
    active=d.original_path(order,api)
    receipt=part(8760)
    window=part(8811)
    witness=measured(8811,window)
    witness.source_set(src)
    basis=sha(wire(('A23-current-role',keeper,evidence,sha(receipt),sha(window),rt,control)))
    with observe_original(witness,receipt,d) as (anchor,principal,proc):
        custody,local=local_record(api,keeper,anchor,principal,proc,sys.executable,basis)
        # Validate both recorded authorities and the relation before touching even
        # the single pinned request. No attempted repair or second invocation.
        parent=measured(36,src[0])
        trust,key,component,once=parent._join(coordinator,local,
                (sha(src[0]),sha(src[6]),rt),decision,custody,submission,time.time_ns())
        original=measured(24,src[1],__a23_original_binding__=trust)
        fixed,authorized,period=original.authorities(api,decision,custody,
                os.environ.get('CODEX_THREAD_ID'),submission,anchor,principal,proc)
        need(key==anchor and authorized==component and fixed['once']==once)
        reader=part(8422)
        payload=image((T/'cl131_post_seed2_tools/phase_b/ssh_log.py').read_bytes(),part(8852),part(8416))
        request=checked(Path(active).read_bytes(),REQUEST)
        caller=measured(8811,window,__a23_30d_host__=(coordinator,local,rt,src,receipt))
        need(period[0]<=time.time_ns()<period[1])
        result=caller.receive(decision=decision,custody=custody,submission=submission,
                   original_order=order,active_script=active,reader=reader,request=request,image=payload)
        witness.finished(result)
    return result


def once():
    global _SESSION
    try:
        with _MUTEX:
            reference,_SESSION=_SESSION,None
        need(pin(reference))
        result=_original(reference)
        verdict,events,available=result
        # Output is reduced once more to normalized, bounded administrative fields.
        begin,end=(datetime.fromisoformat(x) for x in events[:2])
        need(begin.tzinfo and end.tzinfo and begin<=end)
        return verdict,(begin.isoformat(),end.isoformat(),0,0),available
    except BaseException:
        return _HOLD
