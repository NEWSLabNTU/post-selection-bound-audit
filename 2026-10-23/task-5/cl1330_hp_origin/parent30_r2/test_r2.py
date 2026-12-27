"""Run pinned external synthetic cases through ac2 Remote/Endpoint and kernel credential frames."""
import sys,os,hashlib
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
D=Path(__file__).resolve().parent
sys.path[:0]=[str(D),str(D.parent/'ac2'),str(D.parents[1]/'cl1330_keyan10/q6')]
from custody30.channel import H,C,send,recv,pair,Link,decode
from custody30 import RECEIVER,Peer
from wire30 import Remote,Endpoint
T=D.parents[1]/'cl1330_keyan10/q6/test30_r2.py'
assert H(T.read_bytes())=='568e8c8a6492584f32fc593ce3bd2e24c0460a466faa5fe95cacce17d9bfdea2'
assert H(T.with_name('receiver30_r2.py').read_bytes())==RECEIVER
src=T.read_text('utf8')
i=src.index('    class Channel:')
j=src.index('    p=NS(attest_isolated_namespace=',i)
src=src[:i]+'''    a,z=pair()
    who=(os.getpid(),os.getuid())
    a.settimeout(5)
    z.settimeout(5)
    peer=NS(link=Link(z,who))
    endpoint=Endpoint(desk)
    def exchange(raw):
        with ThreadPoolExecutor(max_workers=1) as pool:
            future=pool.submit(Peer.exchange,peer,raw)
            nonce,k,body=recv(a,who)
            assert k=='account' and C(body)==raw
            try:
                out=endpoint.invoke(raw)
            except Exception:
                send(a,[nonce,'held',None])
                raise
            if error=='lost' and body[2]=='start':
                z.shutdown(2)
                raise ConnectionError()
            send(a,[nonce,k,decode(out)])
            return future.result()
    cli=service.Accounting(b,g.counter_key,Remote(b,exchange))
'''+src[j:]
src=src.replace('    db.close()',"""    if error is None:
        seq=[json.loads(row[0])['event']['sequence'] for row in db.execute('select body from external30 order by rowid')]
        assert seq==[offset+1,offset+1,offset+2,offset+2]
        print('external30',seq,'reconciled')
    a.close()
    z.close()
    db.close()""")
exec(compile(src,'synthetic_r2_adapter','exec'),dict(globals(),__file__=str(T)))
