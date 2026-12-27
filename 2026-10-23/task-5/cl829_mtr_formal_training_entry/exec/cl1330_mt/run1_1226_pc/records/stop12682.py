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

# Local stop record only. Use this session's own helper outputs and one SSH log, never connect.
d=root/'cl131_post_seed2_tools/phase_b/ssh_log/12682_10.4.42.241'
say('范围 本会话 LF 补单至 #12682 停报。来源为可见调用及本号原记录。非整机历史。')
inputs=[rec/'lf0.txt',rec/'insert_lf.txt',rec/'install_once_r2.txt']
for i,p in enumerate(inputs):
 b=p.read_bytes()
 say('前提',1 if i<2 else 2,p,'L1-'+str(len(b.splitlines())),sha(b))
 for line in b.decode('utf8').splitlines():
    if re.match(r'^(C\d+ )?D:\\.+ observed [0-9a-f]{64} expected',line):
        say('前提',1 if i<2 else 2,line.split(' observed ')[0])
    if line.startswith('command ['):say('工具',line)
for name in ['meta.json','request.txt','stdout.txt','stderr.txt']:
 p=d/name
 b=p.read_bytes()
 say('前提 2',p,'L1-'+str(len(b.splitlines())) if b else 'empty',sha(b))
 if name in ['meta.json','stderr.txt']:say(b.decode('utf8'))
say('工具 LF helper, insert_lf, install_once_r2, ssh_log, stop12682 and local file display/hash/patch. Background: C75 and original C65 text, prior step0, skills.')
say('新增 PC 输出 lf0.py, records/lf0.txt, records/insert_lf.py, records/insert_lf.txt, install_once_r2.py, records/install_once_r2.txt, records/stop12682.py and records/stop12682.txt, SSH #12682 wrapper logs.')
say('未覆盖完整会话事件库。人工补点为当前轮 PowerShell 读本号日志、生成脚本、取摘要、运行本机助手。无第二次发送。')
pattern=re.compile(r'(?i)\b(?:remove-item|move-item|rm|rmdir|mv|kill|sudo|unlink|rmtree|replace-file|stop-process|truncate)\b')
for p in [home/'lf0.py',rec/'insert_lf.py',home/'install_once_r2.py',d/'request.txt']:
 lines=p.read_text('utf8').splitlines()
 say('scan',p,'L1-'+str(len(lines)),'candidate lines',[n for n,x in enumerate(lines,1) if pattern.search(x)])
say('本号请求未连通。请求内原批新建和受限写入不等于远端执行。')
ck('after',sha(src.read_bytes()),sys.argv[1])
