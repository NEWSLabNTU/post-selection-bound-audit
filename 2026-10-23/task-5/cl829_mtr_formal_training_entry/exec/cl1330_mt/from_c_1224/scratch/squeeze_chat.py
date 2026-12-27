"""drop blank lines, 'Plain text', 'Show more'; put a bare 64-hex line behind the path line before it"""
import re,sys
L=[l.rstrip() for l in open(sys.argv[1],encoding='utf-8').read().split('\n')]
out=[]
for l in L:
    s=l.strip()
    if s in('','Plain text','Show more','Show less','```','```text'): continue
    if re.fullmatch(r'[0-9a-f]{64}',s) and out: out[-1]+=' ['+s[:12]+']'; continue
    s=s.replace('D:\\Codex\\2026-10-23\\task-5\\','T5\\').replace('cl829_mtr_formal_training_entry\\exec\\','E\\')
    out.append(s)
t='\n'.join(out); open(sys.argv[2],'w',encoding='utf-8',newline='\n').write(t); print(len(t),len(out))
