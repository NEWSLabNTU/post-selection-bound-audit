import sys,re
seen=set()
for f in sys.argv[1:]:
    t=open(f,encoding='utf-8').read().split('\n- ')
    for x in t[1:]:
        if re.search(r'(input|rainfall|precipitation|state)[^.]{0,120}(output|error (correct|predict|updat)|autoregress|post-?process)|updating (methods|procedures|techniques|strateg)',x,re.I):
            k=x.split(' | ')[0]
            if k in seen: continue
            seen.add(k); print('- '+x.split('\n')[0][:200])
