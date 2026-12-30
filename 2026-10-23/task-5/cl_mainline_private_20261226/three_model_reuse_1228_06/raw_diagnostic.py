from pathlib import Path
import tokenize,io,sys
p=Path(__file__).with_name("documents.py")
b=p.read_bytes()
print("head",b[:100],"size",len(b),"opening",sys.version)
for i,l in enumerate(b.split(b'\n'),1):
    print(i,len(l),l[:15],l[-22:],l.count(b'\x00'),l.count(b'\r'))
    try:
        t=l.decode("utf8")
        if len(t)>3500: print("4096/8192/16384:",*[l[n-12:n+15] for n in (4096,8192,16384)])
    except UnicodeDecodeError as e: print("decode",e,repr(l[e.start-5:e.end+16]))
print("enc",tokenize.detect_encoding(io.BytesIO(b).readline))
print("tail",b[-800:])