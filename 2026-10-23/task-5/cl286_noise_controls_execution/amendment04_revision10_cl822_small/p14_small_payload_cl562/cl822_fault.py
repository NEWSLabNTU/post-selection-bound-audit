"""CL822 harness: hand back the actual completed receipt, then exit nonzero."""
from pathlib import Path
import hashlib,json,os
def completed_then_exit(send,auth_args,create_roles,role,seed,epsilon,run_dir):
    import cl286_truth as T
    assert role=='A1'
    class Channel:
        def send(self,message):
            receipt,_=message
            assert receipt['status']=='completed'
            path=Path(run_dir)/(role+'.actual.json')
            initial=path.read_bytes()
            assert initial==T.document_bytes(receipt)
            send.send(message)
            case=Path(__file__).resolve().parent.name
            if case=='F2':
                changed=initial[:-1]+b' ' if initial.endswith(b'\n') else None
                assert changed and json.loads(changed)==receipt
                with path.open('r+b') as f:
                    f.seek(-1,2);f.write(b' ');f.flush();os.fsync(f.fileno())
            evidence=dict(delivered=True,case=case,role=role,original_sha256=hashlib.sha256(initial).hexdigest(),disk_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),changed_bytes=sum(a!=b for a,b in zip(initial,path.read_bytes())),exitcode=1)
            with (path.parent/'CL822_FAULT.json').open('x') as f:json.dump(evidence,f)
        def close(self):send.close()
    T.run_role(Channel(),auth_args,create_roles,role,seed,epsilon,run_dir)
    os._exit(1)
