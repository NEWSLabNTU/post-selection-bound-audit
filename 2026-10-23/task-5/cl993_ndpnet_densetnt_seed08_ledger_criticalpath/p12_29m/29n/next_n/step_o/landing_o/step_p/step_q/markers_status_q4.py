"""Independent record of custody markers at the existing pre-issue stop.
No check rerun, gate, history, wrapper, registration, private input or station access.
"""
from pathlib import Path
import json,sys,hashlib,traceback,stat,datetime
D=Path(__file__).resolve().parent
O=D.parents[2]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def main():
    if sha(O/'private_o.py')!='6a54723a86b539edd8006df663a2c6f34fee65114ab665de5411e02724296314' or sha(Path(__file__))!=sys.argv[1]:
        print('STOP PROGRAM')
        return
    sys.path.insert(0,str(O))
    import private_o as p
    usr=p.s.owner()
    origin=p.private_root(usr)
    support=origin.with_name(origin.name+'_support')
    safe=support/'control_r4'
    rec=safe/'records'
    def exists(path):
        try:s=path.lstat()
        except FileNotFoundError:return False
        return stat.S_ISREG(s.st_mode) and s.st_nlink==1
    with p.held(support,usr),p.held(safe,usr),p.held(rec,usr):
        p.write(rec/'observed_stop.pre',p.jsonb(dict(before=sha(Path(__file__)),purpose='direct values for existing named administrative markers, no retry')),usr)
        try:
            loc=[safe/'verified.json']+[rec/name for name in ('driver.pre','v6.exit','context.json','receipt.intent','driver.post','diagnose_bound.pre','diagnose_bound.post')]
            vals=[exists(x) for x in loc]
            seen=[sha(D/name) for name in ('active_duty_q4.py','diagnose_bound_q4.py')]
            source=(D/'active_duty_q4.py').read_text('utf8').splitlines()
            lines={i:r for i,r in enumerate(source,1) if any(token in r for token in
                ('checks.append(dict(field','ordered binding','verified.json','context.json','driver.post','receipt.intent','a.on_shift'))}
            code=None
            if vals[2]:
                with p.held(loc[2],usr,False):
                    code=loc[2].read_bytes()
            p.write(rec/'observed_stop.post',p.jsonb(dict(after=sha(Path(__file__)),seen=seen,
                observed=dict(zip((x.name for x in loc),vals)),gate=str(code),original=lines,
                message=['STOP BOUND','STOP RECORD'],local_time=datetime.datetime.now().astimezone().isoformat())),usr)
            print('OBSERVED',''.join(str(int(v)) for v in vals),'V6_ZERO' if code==b'0' else 'V6_UNKNOWN')
        except BaseException:
            p.write(rec/'observed_stop.error',traceback.format_exc().encode('utf-8'),usr)
            raise
if __name__=='__main__':
    try:main()
    except BaseException as exc:
        print('STOP',type(exc).__name__,traceback.extract_tb(exc.__traceback__)[-1].lineno);sys.exit(1)
