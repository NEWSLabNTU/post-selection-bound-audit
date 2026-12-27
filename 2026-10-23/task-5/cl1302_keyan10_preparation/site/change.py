"""Generate independent draft copies from pinned program text. Never run them."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'work'))
from base import *
a,b,c=(identify(k).read_text('utf8') for k in ('B02','B07','B06'))
body='''def _strict_archive(root, system, pending):
    """Private, exclusive run tree required. No listing or file open of any result."""
    import stat
    import socket
    name='s%d'%system
    old='pending_'+name
    if pending != os.path.join(root,'private',old):
        raise ValueError('archive identity')
    walk=os.O_PATH|os.O_DIRECTORY|os.O_NOFOLLOW|os.O_CLOEXEC
    parent=os.open(root,walk)
    try:
        src=os.open('private',walk,dir_fd=parent)   # 0300; no read access assumed
        try:
            dst=os.open('sealed',os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW|os.O_CLOEXEC,dir_fd=parent)
            try:
                # Destination absence plus OS-enforced sole writer for both directories.
                try:os.stat(name,dir_fd=dst,follow_symlinks=False)
                except FileNotFoundError:pass
                else:raise ValueError('archive conflict')
                held=os.open(old,walk,dir_fd=src)
                try:
                    identity=os.fstat(held)
                    if not stat.S_ISDIR(identity.st_mode) or stat.S_IMODE(identity.st_mode)!=0o300:
                        raise ValueError('pending identity')
                    os.rename(old,name,src_dir_fd=src,dst_dir_fd=dst)
                    def match():
                        got=os.stat(name,dir_fd=dst,follow_symlinks=False)
                        if not os.path.samestat(identity,got):
                            raise ValueError('archive identity')
                        return stat.S_IMODE(got.st_mode)
                    match()
                    os.chmod(name,0,dir_fd=dst)
                    if match()!=0 or stat.S_IMODE(os.fstat(held).st_mode)!=0:
                        raise ValueError('archive mode')
                finally:os.close(held)
                os.fsync(dst)                 # strict; a failure or close error prevents the packet
            finally:os.close(dst)
        finally:os.close(src)
    finally:os.close(parent)
    with socket.socket(fileno=61) as ch:
        ch.setblocking(False)
        payload=b'ARCHIVE_COMPLETE'
        if ch.send(payload,socket.MSG_NOSIGNAL)!=len(payload):
            raise ValueError('archive not attested')


'''
c1=once(c,'def main(argv):',body+'def main(argv):')
c1=once(c1,"    binding_path, run_root, launch_id, system =","    os.set_inheritable(61,False)   # never pass to the worker\n    binding_path, run_root, launch_id, system =")
start=c1.index("    sealed = os.path.join(run_root, 'sealed', 's%d' % system)")
end=c1.index("\n\n\nif __name__",start)
c1=c1[:start]+"    _strict_archive(run_root,system,pending)"+c1[end:]
b1=once(b," root=P(b['run_root'])",""" # Endpoint armed by a separately authorized collector. No worker access.
 import socket as sk
 with sk.socket(fileno=os.dup(61)) as endpoint:
  need(endpoint.family==sk.AF_UNIX and endpoint.type==sk.SOCK_SEQPACKET)
  endpoint.getpeername()
 need(os.get_inheritable(61))
 root=P(b['run_root'])""")
# Draft changes the release path, not the original operational copy.
for oldpath,newpath in [('/home/thsxw/cl788/wf1206','/home/thsxw/cl788/wf1302b')]:
    b1=once(b1,oldpath,newpath)
    a1=once(a,oldpath,newpath)
sh=identify('B08').read_text('utf8')
sh1=once(sh,oldpath,newpath)
a1=once(a1,'wf1206_exit_cl1273','wf1302b_exit')
a1=once(a1,sha(identify('B08')),hashlib.sha256(sh1.encode()).hexdigest())
a1=once(a1,sha(identify('B14')),'UNBOUND_REQUIRES_NEW_SIGNED_ARGUMENTS')
a1=once(a1,'launcher_return_line66','reviewed_launcher_exit_two_origin')
a1=once(a1,'        empty = dict(pid=', '        sender = None\n        empty = dict(pid=')
a1=once(a1,'            argv = [','''            sender = custody.unique_send_only_seqpacket(identity,ticket)
            check(sender.fileno()>2 and sender.fileno()!=61 and not os.get_inheritable(sender.fileno()))
            check(custody.sender_bound_to_armed_challenge(identity,sender) is True)
            argv = [''')
a1=once(a1,'for i in (0, 1, 2)], setsid=True,','''for i in (0, 1, 2)]+[
                                      (os.POSIX_SPAWN_DUP2,sender.fileno(),61),
                                      (os.POSIX_SPAWN_CLOSE,sender.fileno())], setsid=True,''')
a1=once(a1,'        digest = persist(d, attempt + ".json"', '''        if sender is not None:
            sender.close()   # allow independent EOF check before private reconciliation
        digest = persist(d, attempt + ".json"''')
a1=once(a1,'    finally:\n        os.close(d)\n\n\ndef reconcile_exit','''    finally:
        try:
            if 'sender' in locals() and sender is not None:
                sender.close()
        finally:
            os.close(d)


def reconcile_exit''')
items=[('B02','outer_wait93_r3.py',a,a1),('B07','launch241.py',b,b1),('B06','cl449/supervisor.py',c,c1),
       ('B08','launch/blindfit_launch.sh',sh,sh1),(None,'custody.py','',identify('Y08').read_text('utf8'))]
diff=''; rows=[('old','file','old_digest','draft','draft_digest','change')]
for k,name,x,y in items:
    if k:put('site/b/'+name,y)
    if name.endswith('.py'):ast.parse(y)
    diff+=delta(x,y,name)
    rows.append((str(identify(k)) if k else 'new',name,sha(identify(k)) if k else '-',str(E/'site/b'/name),
                 sha(E/'site/b'/name),'draft only, no authority'))
put('site/B.diff',diff)
table('site/CHANGES.tsv',rows)
man=doc('B21')
rows=[('previous_line','component','old_sha256','draft_sha256','treatment')]
for i,line in enumerate(man,1):
    h,name=line.split()
    if i in (5,43):
        key={5:'B06',43:'B08'}[i]
        assert h==sha(identify(key))
        new=sha(E/'site/b'/name)
    else:new=h
    rows.append([i,name,h,new,'changed, rebind' if h!=new else 'reuse after final exact-byte check'])
table('site/CODE43.tsv',rows)
original=identify('B10').read_text('utf8')
text=original.splitlines(True)
for i in [28,39]:text[i-1]=once(text[i-1],'科研（9）','科研（10）')
# Purely illustrative fragment. No signed original is replaced.
put('site/O4.diff',delta(original,''.join(text),'O4_role_reference_only.md'))
print('files',len(items),'code lines',len(man),'changed',sum(r[-1].startswith('changed') for r in rows))
print('new exit location',[(i,s) for i,s in enumerate(b1.splitlines(),1) if 'os._exit(2)' in s])
