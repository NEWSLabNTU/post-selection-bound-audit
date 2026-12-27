from pathlib import Path
import sys,hashlib,json,re
src=Path(__file__).resolve()
home=src.parent.parent
root=home.parents[3]
mt=home.parent
rec=home/'records'
rec.mkdir(exist_ok=True)
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])
f=root/'cl_mainline_coord_resume_20261226/takeover/ORDER_MTR_WOMD_241_CONNECT01_20261226.md'
c=f.with_name('CLAIMS_'+f.stem+'.txt')
ck(c,c.is_file(),True)
raw=c.read_bytes()
ck('claims',sha(raw),'29de8c8313e649e5c1a27c0b9ed1849fb2d4713bb6be952cca904df0059a09fe')
l=raw.decode('utf-8-sig').splitlines()
ck('last',l[-1],'RESULT: PASS')
ck('filled',[s for s in l if s.startswith('draft sha256 after fill: ')],['draft sha256 after fill: 4a0072cd4abfeb98e29ceed45f49b6167e2ec08c3fdb74776be6690451a89a1d'])
b=f.read_bytes()
ck(f,sha(b),'4a0072cd4abfeb98e29ceed45f49b6167e2ec08c3fdb74776be6690451a89a1d')
for n,line in enumerate(b.decode('utf-8-sig').splitlines(),1):say(n,line)
ck('after',sha(src.read_bytes()),sys.argv[1])

ck('first page',sha((rec/'connect01_session_page1.json').read_bytes()),'3218b74a87df141a7f8dfaad26e36bc11dddb07e81837cff3e7af8ee7dac7b26')
ck('first error',sha((rec/'connect01_scan_cursor_error.txt').read_bytes()),'825871c907d79f36e4f8226caaa1feeb35a558ce6d13df1071da6c64445e8f23')
ck('unchanged admin',sha((rec/'admin_connect.py').read_bytes()),'a56f1b066850b062c4a6085bba756490aa10bba370c8378be242ee6625f02ab3')
ck('after',sha(src.read_bytes()),sys.argv[1])
