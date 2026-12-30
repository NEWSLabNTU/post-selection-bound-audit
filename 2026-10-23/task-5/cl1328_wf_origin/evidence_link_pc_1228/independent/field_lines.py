"""Only additional line ranges needed for exact scalar keys, suppression, key encoding and exit links."""
from basis import D,T,sha,base64,io,re,json,zipfile
ranges={'parent':[(144,166),(211,216)],'receipt':[(1,75)],'supervisor':[(108,135),(195,211),(263,272)],
        'readers39/items18_k31':[(1,900)],'readers39/main':[(1,16)]}
with (D/'records/keys.txt').open('x',encoding='utf-8',newline='\n') as out:
    raw=(T/'cl1328_keyan10/wf/cpu28/inactive28.sh').read_bytes()
    pin='7d25b56ae3a0da6c6955bec523323cea5781c0bbf08525e46ffd360930d82af2'
    print('software shell expected',pin,'observed',sha(raw),file=out,flush=True)
    if sha(raw)!=pin: raise SystemExit('HOLD')
    outer=base64.b64decode(raw.split(b"<<'STAGE24'")[1].splitlines()[1],validate=True)
    with zipfile.ZipFile(io.BytesIO(outer)) as a:
        j=json.loads(a.read('wf24/WF21.json'))['code']
        with zipfile.ZipFile(io.BytesIO(a.read('wf24/WF21_tree.zip'))) as z:
            for k,rs in ranges.items():
                n='wf16/'+k+'.py'
                if n not in j or n not in z.namelist():
                    print(k,'no established path',file=out);continue
                b=z.read(n)
                print(k,'code vs map expected True observed',sha(b)==j[n],file=out,flush=True)
                if sha(b)!=j[n]:raise SystemExit('HOLD')
                for i,l in enumerate(b.decode('utf-8').splitlines(),1):
                    if not l.strip() or not any(s<=i<=e for s,e in rs):continue
                    l=re.sub(r'\b[a-f0-9]{20,}\b','<fixed>',l)
                    l=re.sub(r'/(?:home|mnt|root|data|media|opt|srv)/[^ \t\'"]+','<path>',l)
                    print(k,i,l.rstrip()[:350],file=out)
