set -eu
/usr/bin/python3 -IBS - <<'WF_ADMIN'
import json,os,socket,sys,time
def need(x):
    if not x: raise ValueError('STOP')
def main():
    host=socket.gethostname()
    need(host=='newslab-server-241' and os.getuid()==os.geteuid()==1000090)
    need(sys.flags.isolated and sys.flags.no_site and sys.dont_write_bytecode and not sys.flags.optimize)
    flags=os.O_PATH|os.O_DIRECTORY|os.O_NOFOLLOW
    fd=os.open('/',flags)
    try:
        for part in ('home','thsxw'):
            nxt=os.open(part,flags,dir_fd=fd)
            os.close(fd)
            fd=nxt
        need(os.fstat(fd).st_uid==1000090)
        leaf='wf_nuplan_7b_241_a01'
        try:os.stat(leaf,dir_fd=fd,follow_symlinks=False)
        except FileNotFoundError:absent=True
        else:absent=False
        print(json.dumps(dict(host=host,uid=1000090,root='/home/thsxw/'+leaf,
            absent=absent,observed_ns=time.time_ns(),unused=None),sort_keys=True,separators=(',',':')))
        return 0 if absent else 2
    finally:os.close(fd)
try:code=main()
except Exception:print('STOP');code=2
sys.exit(code)
WF_ADMIN
