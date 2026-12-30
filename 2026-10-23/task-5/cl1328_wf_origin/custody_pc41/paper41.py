"""No wrapper, ssh client or shell. A synthetic local pipe pair with true OS exit."""
import subprocess as _sub, datetime as _dt
from types import SimpleNamespace as _NS
def now():return _dt.datetime.now().astimezone().isoformat(timespec='seconds')
def paper():
    preload41()
    cfg=_gl[0]
    _guard(cfg['instance'].startswith('PAPER41_'))
    args=_NS(host=_sys.argv[1],cmd=None,allow_term_own=False,script=_sys.argv[3],timeout=int(_sys.argv[5]))
    data=bound_request41(args)
    n=admit41(args,data)
    _guard(data==b'paper cranes\nblue ribbons\n')
    mode=cfg['instance']
    meta=dict(n=n,host=args.host,start=now(),request_sha256=_d(data))
    # This small, stand-alone child has no file or network API.
    worker="""import json,sys
if sys.stdin.buffer.read()!=b'paper cranes\\nblue ribbons\\n':sys.exit(52)
if sys.argv[1]=='PAPER41_INNER':
    sys.stdout.buffer.write(b'leaf\\x00\\n')
    sys.stderr.buffer.write(b'blue\\x00\\r\\n')
    sys.exit(41)
packet={'mode':'SUMMARY','rows':[['MISSING'] for i in range(906)],'downstream_release':False}
sys.stdout.buffer.write((json.dumps(packet,sort_keys=True,separators=(',',':'))+'\\n').encode('ascii'))
"""
    p=_sub.run([_sys.executable,'-IB','-S','-c',worker,mode],input=data,capture_output=True,
               close_fds=True,timeout=120,creationflags=_sub.CREATE_NO_WINDOW,check=False)
    so,se=p.stdout,p.stderr
    meta.update(end=now(),rc=p.returncode,stdout_sha256=_d(so),stderr_sha256=_d(se))
    deposit41(meta,so,se)
    return 17 if mode=='PAPER41_OUTER' else 0
if __name__=='__main__':
    try:_sys.exit(paper())
    except Exception as exc:
        # Only local paper fixture diagnosis. No values or exception messages.
        tb=exc.__traceback__
        while tb.tb_next:tb=tb.tb_next
        _sys.stderr.write(type(exc).__name__+' L'+str(tb.tb_lineno))
        _sys.exit(48)
