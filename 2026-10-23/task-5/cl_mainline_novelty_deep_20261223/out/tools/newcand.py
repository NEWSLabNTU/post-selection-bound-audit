"""Candidates that have neither a card nor an entry in reviewed.txt."""
import re,io,os,subprocess,sys
sys.stdout.reconfigure(encoding='utf-8')
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
t=subprocess.run([sys.executable,'-I',os.path.join(R,'tools','uncarded.py')],capture_output=True,encoding='utf-8',env={**os.environ,'PYTHONIOENCODING':'utf-8'}).stdout
old=set(io.open(os.path.join(R,'records','main','reviewed.txt'),encoding='utf-8').read().split())
for l in t.splitlines():
    k=re.match(r"\[.*?\] (\S+)",l)
    if k and k.group(1) not in old and not k.group(1).startswith('?'): print(l[:360])
