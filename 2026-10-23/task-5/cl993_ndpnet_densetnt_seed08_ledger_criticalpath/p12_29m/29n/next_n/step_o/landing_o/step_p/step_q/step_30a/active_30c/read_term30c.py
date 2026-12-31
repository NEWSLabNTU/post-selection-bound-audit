"""Local reconciliation of the one issued administrative request. No sender."""
from pathlib import Path
import hashlib, sys, contextlib, io, json, datetime, traceback
D=Path(__file__).resolve().parent
T=D.parents[9]
def sha(b): return hashlib.sha256(b).hexdigest()
def pinned(p,h):
    if p.resolve()!=p or sha(p.read_bytes())!=h:raise ValueError('source')
def read():
    pinned(Path(__file__),sys.argv[1])
    pinned(D/'run_term30c.py','a6488a2247e9acf752a434dd0fc5448d0d15690f821713e468b2f1e611508b32')
    pinned(D/'instance_term30c.py','ef87494051606f8eafd0646d05f624685e6d5a7b1da37650243bc19c71f7c632')
    pinned(T/'cl_mainline_coord_resume_20261226/takeover/DT_TERM_31A_r2.md','269a4dc163b9c76ea556c43270fa3b7aa06bf14ef6052c77435f30ed0740ee8a')
    pinned(T/'cl_mainline_coord_resume_20261226/takeover/CLAIMS_DT_TERM_31A_r2.txt','171d4b00823f18de2b6176b2a9cfcb984f9378858bd62c38414f18241de895f6')
    sys.path.insert(0,str(D))
    import instance_term30c as z
    z.unchanged('ef87494051606f8eafd0646d05f624685e6d5a7b1da37650243bc19c71f7c632')
    u=z.p.s.owner()
    with z.held_tree(u) as (r,ids),z.p.held(r/'records',u):
        local=lambda k:z.x.read(r,u,k)
        rec=lambda k:z.x.read(r/'records',u,k)
        issued=json.loads(local('issued.json'))
        cmd=local('REQUEST_TERM.sh')
        notes=json.loads(rec('after.json'))
        diag=notes['diagnostics'].splitlines()
        group,ix=z.x.history(r/'ssh_log',u,1)
        item=group[0]
        meta=json.loads(item['meta.json'])
        out=item['stdout.txt']
        err=item['stderr.txt']
        x=json.loads(out) if out.startswith(b'{') and out.endswith(b'\n') else {}
        role=issued['slot']==list(z.reader.OBSERVATION_KEY)
        raw=bool(sha(cmd)==issued['request']==meta['request_sha256'] and item['request.txt']==z.j.win(cmd)
                 and cmd==rec('review.sh') and meta['n']==1 and meta['host']==z.j.HOST)
        streams=(sha(out)==meta['stdout_sha256'] and sha(err)==meta['stderr_sha256'] and
                 ix==z.j.win((json.dumps(meta)+'\n').encode()))
        kind=next((s for s in ['audit','meta','clock','pair','term-status','consumed'] if
                   diag and diag[-1]=='ValueError: '+s),'other')
        def ts(h):
            return datetime.datetime.fromisoformat(h).astimezone(datetime.timezone(datetime.timedelta(hours=8))).isoformat(timespec='milliseconds')
        linked=bool(x and x.get('control')==issued['control'] and x.get('generation')==issued['generation'] and x.get('operation')==z.LABEL)
        return dict(ordered=role,request_matches=raw,streams_match=streams,
             start=ts(meta['start']),end=ts(meta['end']),outer=json.loads(local('wait.json'))['outer'],
             inner=meta['rc'],no_out=not out,no_err=not err,no_outer_err=not local('outer.err'),
             received_signal_receipt=linked and x.get('sent') is True,
             worker_exit_seen=linked and x.get('worker_exited') is True,
             kind=kind,retained=bool(diag),issued=True)
if __name__=='__main__':
    try:
        buf=io.StringIO()
        with contextlib.redirect_stdout(buf),contextlib.redirect_stderr(buf): val=read()
        print(json.dumps(val,sort_keys=True))
    except BaseException as exc:
        print('STOP',type(exc).__name__,traceback.extract_tb(exc.__traceback__)[-1].lineno)
        sys.exit(1)
