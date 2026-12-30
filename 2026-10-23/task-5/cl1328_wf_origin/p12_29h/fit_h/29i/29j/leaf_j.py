"""Only new link lines. Exact named code, no run or archive enumeration."""
from pathlib import Path
import ast,io,zipfile,hashlib,re
D=Path(__file__).resolve().parent
T=D.parents[4]
FILES={
 "94": [
  "cl1327_wf_origin/r3/COLD27.sh",
  "08bd55753b10b07ef177b036914f8d6784d598d2421a1ed6f2217c96b1d2ab07"
 ],
 "99": [
  "cl992_wayformer_womd_training_package/s3_exec/p6_p7_cl1020/code/cl1038/make_main_release.py",
  "3d76d496af28dc76c54338d9e4e97d196029b9c88b2692c0a2584e62ad44170f"
 ],
 "100": [
  "cl992_wayformer_womd_training_package/s3_exec/p6_p7_cl1020/code/cl1162_home/make_main_release.py",
  "1ed667a7a86634c6f3dac2241d2f256cddf39bec9b65f0d1c110aa7ceb180b80"
 ],
 "147": [
  "cl992_wayformer_womd_training_package/s3_exec/p6_p7_cl1020/code/p7g/waiter.py",
  "62bdb63a13bf573dbb77aed633a79ac496a4d9a007f25f692406ee4da1c9d06c"
 ]
}
with (D/'records/leaf_j.txt').open('x',encoding='utf8',newline='\n') as o:
    for i,(p,h) in FILES.items():
        data=(T/p).read_bytes()
        observed=hashlib.sha256(data).hexdigest()
        print(i,'expected',h,'observed',observed,file=o,flush=True)
        if h!=observed:raise SystemExit(2)
        if i=='94':
            raw=ast.literal_eval(ast.parse(data.decode('utf8').splitlines()[13]).body[0].value)
            b=bytes.fromhex(raw['WF_O_ENTRY.zip'][1])
            with zipfile.ZipFile(io.BytesIO(b)) as z:lines=z.read('parent.py').decode('utf8').splitlines()
            selected=list(range(26,39))+list(range(59,82))
        else:
            lines=data.decode('utf8').splitlines()
            selected=[n for n,l in enumerate(lines,1) if re.search(r"waiter_reference|cfg\s*=|['\x22]python['\x22]|python=|set\(cfg\)|expected\s*=\s*\{",l)]
        for n in selected:
            row=re.sub(r"/(?:home|mnt|srv|var|tmp|opt|media|data)/[^\x22\x27\s]*",'<omitted>',lines[n-1])
            print(i,n,re.sub(r'[a-f0-9]{20,}','<id>',row),file=o)
    print('RESULT: PASS',file=o)
