import re,sys
L=open(sys.argv[1],encoding='utf-8').read().split('\n')
out=[];seenD=0
for l in L:
    if re.fullmatch(r'[+-]\d+',l) or l.startswith('Edited ') or l.startswith('Worked') or l.startswith('cl829_mtr_formal_training_entry/exec/'): continue
    if l.startswith('D 检索范围。'):
        seenD+=1
        if seenD>1: out.append('[D 检索范围 同文]'); continue
    if l=='Sent by ChatGPT from another chat': l='>>>'
    out.append(l)
t='\n'.join(out); open(sys.argv[2],'w',encoding='utf-8',newline='\n').write(t); print(len(t),len(out))
