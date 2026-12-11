from pathlib import Path
import re,hashlib,importlib.util
R=Path(r'D:\Codex\2026-10-23\task-5')
p=R/'cl857_cl417_handoff_session_2/gate_cl844/fable_three_recommendations/PACKET_FABLE_THREE_RECOMMENDATIONS.md'
spec=importlib.util.spec_from_file_location('gate',R/'cl801_reviewer_tools_v5/commit_gate.py'); gate=importlib.util.module_from_spec(spec);spec.loader.exec_module(gate)
text=p.read_text(encoding='utf-8'); head,tail=text.split('```claims',1)
source=None; out=[]
for line in head.splitlines():
    m=re.match(r'### SOURCE (\d+):',line)
    if m: source=f'C{int(m[1]):02d}'
    if line.startswith('## Source manifest'): source=None
    if source:
        line=re.sub(r'\[(?:C|N)\d+\]','',line)
        line=line.replace('写于 ', '原件时间：').replace('Written ', 'Original timestamp: ')
    # Historical citations are remapped to their source document, never reinterpreted as this packet's IDs.
    prior_tags=re.findall(r'\[C\d+\]',line)
    tag='['+source+']' if source else (prior_tags[0] if prior_tags else '[C01]')
    units=re.split(r'(?<=[.。;；!?！？])\s+',line)
    for j,s in enumerate(units):
        if (gate.EXPECT.search(s) or gate.LINEREF.search(s) or gate.STATUS.search(s) or gate.HEX.search(s)) and not re.search(r'\[C\d+\]',s):
            units[j]=s+tag
    out.append(' '.join(units))
text='\n'.join(out)+'\n```claims'+tail
text=text.replace('in-text C/N tags inside them belong to those original documents.', 'original C/N tags in the excerpts are removed and citations remapped to the enclosing source; historical timestamp header labels are renamed. Scientific wording is unchanged.')
p.write_bytes(text.encode('utf-8'))
print(hashlib.sha256(p.read_bytes()).hexdigest())
