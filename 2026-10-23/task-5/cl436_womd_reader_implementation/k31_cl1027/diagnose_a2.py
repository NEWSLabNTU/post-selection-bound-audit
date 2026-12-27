"""Only read the two already stored a2 synthetic output trees. No input generation or scoring."""
from pathlib import Path
import hashlib
import json
import difflib
import zipfile

root = Path(__file__).parent / "records/a2"
def files(name):
    return {p.relative_to(root/name).as_posix():p for p in (root/name).rglob("*") if p.is_file()}

left, right = files("baseline"), files("compat")
def digest(b):
    return hashlib.sha256(b).hexdigest()

def fields(x, y, path=""):
    if type(x) is not type(y):
        print("type differs", path)
    elif isinstance(x, dict):
        for key in sorted(set(x) | set(y)):
            fields(x.get(key), y.get(key), path+"/"+key)
    elif isinstance(x, list):
        if len(x)!=len(y):
            print("length", path,len(x),len(y))
        for i,(a,b) in enumerate(zip(x,y)):
            fields(a,b,path+"/"+str(i))
    elif x != y:
        print("field",path,"expected",str(x)[:100],"observed",str(y)[:100])

print("only baseline",left.keys()-right.keys(),"only compat",right.keys()-left.keys())
mismatches = []
for key in sorted(left.keys() & right.keys()):
    a, b = left[key].read_bytes(), right[key].read_bytes()
    print(key,"expected",digest(a),"observed",digest(b),"equal",a==b)
    if a==b:
        continue
    mismatches.append(key)
    if key.endswith(".json"):
        fields(json.loads(a),json.loads(b))
        if json.loads(a)==json.loads(b):
            print("parsed values identical")
    if key.endswith(".npz"):
        for file in [left[key], right[key]]:
            with zipfile.ZipFile(file) as z:
                print([(v.filename,v.date_time,v.CRC) for v in z.infolist()])
    start=next((k for k,(x,y) in enumerate(zip(a,b)) if x!=y),min(len(a),len(b)))
    print("offset",start,"expected",repr(a[max(0,start-60):start+100]),"observed",repr(b[max(0,start-60):start+100]))
print("total",len(left),len(right),"differing",mismatches)
