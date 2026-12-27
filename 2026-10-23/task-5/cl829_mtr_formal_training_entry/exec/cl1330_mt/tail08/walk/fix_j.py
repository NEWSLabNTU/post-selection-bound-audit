from pathlib import Path
W=Path(__file__).resolve().parent
p=W/'cases_ocert.py';s=p.read_text(encoding='utf-8')
def once(a,b):
    global s;assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b)
once("except subprocess.TimeoutExpired:p.kill();out=b'timeout'","except subprocess.TimeoutExpired:(CODE[s]/'COMMON_STOP').write_bytes(b'x');out,_=p.communicate(timeout=60);extra['bad_timeout']=True")
once("try:out,_=p.communicate(timeout=60)","try:out,_=p.communicate(timeout=30)")
p.write_bytes(s.encode());print('ok')
