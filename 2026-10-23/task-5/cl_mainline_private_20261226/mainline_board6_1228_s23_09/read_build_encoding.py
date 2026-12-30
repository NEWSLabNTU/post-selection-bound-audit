from pathlib import Path
from hashlib import sha256
import io,tokenize,sys
p=Path(__file__).with_name("build.py")
b=p.read_bytes()
print("python",sys.version)
print("file",p.name,sha256(b).hexdigest(),len(b))
print("declared",tokenize.detect_encoding(io.BytesIO(b).readline))
print("utf8 reencode",b.decode("utf-8",errors="replace").encode("utf-8")==b)
for j,s in enumerate(b.splitlines(),1):
    if j==10 or len(s)>1024:
        print("line",j,"bytes",len(s),"raw bounds",s[:35],s[-35:])
        for n in (512,1024,2048,4096,8192):
            if n<len(s):
                print(n,"offset +/- 8",s[n-8:n+8].hex(" "))
print("raw first failure",p.with_name("records").joinpath("build.txt").read_bytes())
print("dir files own",sorted(x.name for x in p.parent.iterdir()))
