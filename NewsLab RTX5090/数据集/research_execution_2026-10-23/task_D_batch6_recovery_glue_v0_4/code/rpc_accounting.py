"""Existing v1.2 RPC only. Every immutable D evidence file has its own charge.

No long-lived control ACTIVE token is kept across C recording admission. Stream
logs stay in bounded memory while the child runs; they are authorized and written
after it exits. Container directories use the already-counted fixed overhead.
"""
import hashlib
import json
import socket
from pathlib import Path


class RPC:
    def __init__(self, endpoint, timeout=30):
        self.endpoint, self.timeout = endpoint, timeout

    def call(self, op, **payload):
        e = self.endpoint
        s = socket.socket(socket.AF_UNIX if e['kind']=='unix' else socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(self.timeout)
        try:
            s.connect(e['path'] if e['kind']=='unix' else (e['host'],e['port']))
            s.sendall((json.dumps({'op':op,**payload},sort_keys=True)+'\n').encode())
            with s.makefile('rb') as f: answer=json.loads(f.readline(16<<20))
        finally:s.close()
        if not answer.get('ok'):raise RuntimeError('RPC '+op+' rejected: '+str(answer.get('error')))
        return answer['result']


class AccountedFiles:
    def __init__(self, endpoint, namespace, plan_sha, sizing, maximum_file_bytes=33554432):
        self.rpc=RPC(endpoint);self.root=Path(namespace).resolve();self.plan_sha=plan_sha
        self.sizing=sizing;self.maximum=maximum_file_bytes;self.receipts=[]

    def store(self, path, data):
        path=Path(path).resolve()
        if self.root not in path.parents or path.exists() or path.is_symlink():
            raise RuntimeError('accounted evidence output is existing/outside namespace')
        if len(data)>self.maximum:raise RuntimeError('bounded control evidence file limit exceeded')
        # Parent dirs carry only directory metadata, covered once by fixed overhead.
        path.parent.mkdir(parents=True,exist_ok=True)
        rel=path.relative_to(self.root).as_posix()
        task='d-control-'+self.plan_sha[:12]+'-'+hashlib.sha256(rel.encode()).hexdigest()[:20]
        size=self.sizing.reservation_for_logical_limit(logical_limit_bytes=len(data))
        r=self.rpc.call('reserve',task_id=task,stage='scenes',component='d_control_evidence_file',
                        output_root=str(path),bytes_requested=size.reservation_bytes)
        token=r['token'];commit_attempted=False
        try:
            self.rpc.call('authorize_write',token=token,actual_written_bytes=0,
                          next_write_bytes=size.reservation_bytes)
            with path.open('xb') as f:f.write(data)
            st=path.stat();actual=st.st_blocks*512 if hasattr(st,'st_blocks') else st.st_size
            if actual>size.reservation_bytes:raise RuntimeError('control allocated bytes exceed reservation')
            commit_attempted=True
            receipt=self.rpc.call('commit',token=token,actual_allocated_bytes=actual,
                                  artifact_path=str(path),sha256=hashlib.sha256(data).hexdigest())
            self.receipts.append(receipt)
            return receipt
        except BaseException:
            # Lost commit responses are uncertain, never retried or overwritten.
            # A definite pre-commit failure may be marked HELD only after status.
            if not commit_attempted:
                try:
                    rows=[x for x in self.rpc.call('status')['reservations'] if x['token']==token]
                    if len(rows)==1 and rows[0]['state']=='ACTIVE':
                        st=path.stat() if path.exists() else None
                        actual=(st.st_blocks*512 if hasattr(st,'st_blocks') else st.st_size) if st else 0
                        self.rpc.call('hold',token=token,actual_written_bytes=actual,reason='D evidence write failed; no retry')
                except Exception:pass
            raise
