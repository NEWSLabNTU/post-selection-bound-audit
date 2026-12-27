from context6 import *
import difflib,ast
# CL1302 already has the exact strict archive and a write-only final packet.
# Only alter the external collector dependency. No shell or root change assumed.
a=identify('OB55').read_text('utf8')
s=a[:a.index('    """Process boundary only')]+'''    """Only the launch-side evidence of B. Custody = original authenticated dispatch.
    The reviewed controller separately authenticates sources, reservation and desktop.
    No local event is an independent acknowledgment or permission to proceed."""
'''+a[a.index('    check(seed in'):];s=s.replace('        sender = None','        receiver = sender = None')
s=s.replace('            sender = custody.unique_send_only_seqpacket(identity,ticket)','''            receiver,sender=socket.socketpair(socket.AF_UNIX,socket.SOCK_SEQPACKET)
            receiver.shutdown(socket.SHUT_WR)
            sender.shutdown(socket.SHUT_RD)''')
s=s.replace('            check(custody.sender_bound_to_armed_challenge(identity,sender) is True)','            check(receiver.fileno()!=61 and not os.get_inheritable(receiver.fileno()))')
s=s.replace('            sender.close()   # allow independent EOF check before private reconciliation','''            sender.close()
        result['archive_declaration']='UNCONFIRMED'
        if receiver is not None:
            try:
                receiver.setblocking(False)
                data,ancillary,flags,_=receiver.recvmsg(17)
                if (data==b'ARCHIVE_COMPLETE' and not ancillary and not flags and
                    receiver.recv(1)==b'' and result.get('child_record_sha') and
                    result.get('exit_code')==0 and not result.get('signal')):
                    result['archive_declaration']='DECLARED'
            except OSError:
                pass
            finally:
                receiver.close()''')
s=s.replace('        check(custody.acknowledge_after_sync(identity, digest) is True)\n        return digest','''        # A sealed outer record is only the server half. No continuation or second launch.
        return dict(server_evidence=digest,independent_status="PENDING")''')
s=s.replace("            if 'sender' in locals()","            if 'receiver' in locals() and receiver is not None:receiver.close()\n            if 'sender' in locals()")
ast.parse(s)
out('nuplan/outer.py',s)
df=[]
for k,t in [('B06',identify('OB37').read_text('utf8')),('OB55',s)]:
 df.extend(difflib.unified_diff(doc(k),t.splitlines(),k,('strict_supervisor' if k=='B06' else 'outer'),lineterm=''))
out('nuplan/B.diff','\n'.join(df)+'\n')
print(sha(identify('OB57')),row('OB55',16))
