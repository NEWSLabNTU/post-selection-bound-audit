"""Synthetic comparison and printed R10 arithmetic only. No reader and no per-window file."""
from pathlib import Path
from hashlib import sha256
import difflib,re,sys
here=Path(__file__).parent
def lines(f,expect=None):
    data=f.read_bytes()
    h=sha256(data).hexdigest()
    print(f.name,'observed',h,'expected',expect or 'report digest of local file')
    if expect:assert h==expect
    return data.decode('utf-8-sig').splitlines()
reference=lines(Path(r'cl_mainline_private_20261226\cl_dg_1227\both_ends_and_gate_check.txt'),'b4f7472a1ee870fb51d3228f3b9d8fbd9ecc77de7f32de2c727d9ef97dd49d15')
replay=lines(here/'records'/'replay.txt')
print('output line counts expected and observed',len(reference),len(replay))
print('comparison is printed precision; exact text except timings. Also print numerical deltas when environment changes.')
for no,(a,b) in enumerate(zip(reference,replay),1):
    if no==7:a,b=(re.sub(r'; [0-9]+ s$','',x) for x in (a,b))
    if no in (1,17,18,19):
        print('environment or timing',no,'original',a,'observed',b)
    elif a==b:
        print('same line',no,'expected=observed',a)
    else:
        print('line difference',no,'original',a,'observed',b)
        rx=r'[-+]?\d+\.?\d*(?:e[-+]?\d+)?'
        print('numbers diff',[float(v)-float(u) for u,v in zip(re.findall(rx,a),re.findall(rx,b))])
r=lines(Path(r'cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r10_THREE_TABLES.md'),'3f840ce0e47efcffb85c73ddaa187c6d02b0dd4bd1080fc9e08a1a646b7c468e')
for ids,exp in [([91,92,93],[300,48,48,10,9,0]),([101,102],[200,198,198,181,198,138])]:
    vals=[list(map(int,re.findall(r'\d+',r[i-1].split('|',2)[-1]))) for i in ids]
    print('lines',ids,'counts; arithmetic only. expected',exp,'observed',list(map(sum,zip(*vals))))
print('F0 vs CG is a comparator definition, not a gate toggled on same parameters')
for i in (18,19):
    p,h=[["cl1329_keyan11\\da29\\r2\\collect_01\\fit29\\cl298_core.py","9fd6ea7099520865658a11ed7e69f6f1ea9faf876ed0be0392ec96b2d83a4468"],["cl1329_keyan11\\ndp_s5_port\\nl04\\code\\tree\\cl436_womd_reader_implementation\\s12\\records\\cl885_candidate_and_A\\candidate\\dev35\\cl298\\cl298_core.py","a197e7db61ed39fbb4892c5fd5087c33bb7f90d49deda76b003ea8ae34772fc6"]][i-18]
    a=lines(Path(p),h)
    for row,s in [(224,'chC = Q.select_lam_alpha(cC)'),(226,'chG = K5.select_joint3(cG, tol)'),(231,'repl.copy()')]:
        print(row,'expected',s,'observed',a[row-1].strip(),'contains?',s in a[row-1])
print('diff support control')
print('\n'.join(difflib.unified_diff(lines(here/'support_split.py'),lines(here/'support_split_r2.py'),lineterm='')))
print('END')