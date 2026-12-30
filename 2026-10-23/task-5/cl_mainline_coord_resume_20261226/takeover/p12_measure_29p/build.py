"""PC-only derivation from pinned read-only sources. No shell invocation."""
from pathlib import Path
from hashlib import sha256
import sys

HERE = Path(__file__).resolve().parent
T5 = HERE.parents[2]
S = T5/"cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o"
K = T5/"cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o"
def same(key,actual,expected):
    print(key,"actual",actual,"expected",expected,flush=True)
    if actual != expected:raise ValueError(key)
def read(file,pin):
    b=file.read_bytes()
    same(file.name,sha256(b).hexdigest(),pin)
    return b.decode()
def source(file,pin):
    s=read(file,pin)
    prefix,py=s.split(" -c '",1)
    return prefix,py.split('if __name__=="__main__":')[0]
def make():
    prefix,core=source(S/"capacity_29o.sh","fca4b4cbc9bbb9cfe54214fb7a9622b45c7c819ae0666e5a83c18c38220782a8")
    pq,quota=source(S/"quota_o/ready2/P12_HOME_EFFECTIVE_29O.sh","064507542809db0db5c9b89d55912ac5a472ba89db2737b21d1b3e6adf6e5ec8")
    same("same header and interpreter",pq==prefix,True)
    core=core[:core.index("def directory():")]+core[core.index("def room(rec):"):]
    # Read both samples against the directory descriptor owned by measure().
    def replace(a,b):
        nonlocal quota
        same(a,quota.count(a),1)
        quota=quota.replace(a,b)
    replace("def check(x):\n    if not x:raise ValueError(\"scope\")\n","")
    replace("def measure(abi,io,clock):","def measure(abi,io,clock,read,affinity,soft_limits,who):")
    replace("        start=clock()",'''        start=clock()
        place=location(read,who())
        start_pool=sorted(affinity())
        start_limits=soft_limits()''')
    replace("        def room():",'''        units=[]
        def volume():
            v=io.fstatvfs(fd)
            check(not v.f_flag&io.ST_RDONLY)
            units.append(v.f_frsize)
            return st.st_dev,st.st_ino,v.f_frsize,v.f_bavail,v.f_favail,v.f_blocks,v.f_files
        def room():''')
    replace("            return v.f_bavail*v.f_frsize,v.f_favail",'''            units.append(v.f_frsize)
            return v.f_bavail*v.f_frsize,v.f_favail''')
    replace("        a=room()",'''        a=room()
        frame=collect(read,affinity,soft_limits,clock,who,volume)
        check(frame["placement"]==place and frame["affinity"]==start_pool and frame["sample"]["soft_limits"]==start_limits)
        q_start=clock()''')
    replace("        b=room()","        q_end=clock()\n        b=room()")
    replace("        free=[min(x,y) for x,y in zip(a,b)]",'''        check(len(units)==4 and min(units)==max(units) and type(units[0]) is int and units[0]>0)
        h=frame["home"]
        free=[min(a[0],b[0],h["free_bytes"]),min(a[1],b[1],h["free_inodes"])]
        h["free_bytes"],h["free_inodes"]=free''')
    replace("        end=clock()",'''        check(location(read,who())==place and sorted(affinity())==start_pool and soft_limits()==start_limits)
        end=clock()''')
    replace('        check(0<start<=end)\n        return dict(scope="P12_HOME_29O",interval=[start,end],device=st.st_dev,inode=st.st_ino,','''        s=frame["sample"]
        inner=[s["start_ns"],s["end_ns"]]
        check(0<start<=inner[0]<=inner[1]<=q_start<=q_end<=end)
        s.update(start_ns=start,end_ns=end)
        q=dict(interval=[q_start,q_end],device=st.st_dev,inode=st.st_ino,''')
    replace("            policy=None)","""            policy=None)
        return dict(scope="P12_COMBINED_29P",frame=frame,core_interval=inner,unit=units[0],quota=q)""")
    py=core+quota+'''if __name__=="__main__":
    try:
        out=measure(Linux(),os,time.time_ns,get,lambda:os.sched_getaffinity(0),soft,identity)
    except Exception as exc:
        print(json.dumps(dict(state="unverified",error=type(exc).__name__,errno=getattr(exc,"errno",None))))
        raise SystemExit(1)
    print(json.dumps(out,separators=(",",":"),allow_nan=False))
'''
    same("embedded shell quote","'" in py,False)
    compile(py,"combined_29p","exec")
    return (prefix+" -c '"+py+"'\n").encode("ascii")

if __name__=="__main__":
    read(HERE/"build.py",sys.argv[1])
    for name in ("P12_HOME_OBSERVE_29O_r2","P12_EFFECTIVE_SPACE_29O","P12_BUDGET_29N","PRIMARY_HANDOFF_BOUNDARIES_29O"):
        lines=(HERE.parent/("CLAIMS_"+name+".txt")).read_text(encoding="utf8").splitlines()
        same(name,lines[-1],"RESULT: PASS")
        same(name,lines[1],"draft sha256 after fill: "+sha256((HERE.parent/(name+".md")).read_bytes()).hexdigest())
    read(S/"resource_o.py","14e0de458f360777209b7bf3ce658a53340f03d34896bc9d131cbbce6c340b40")
    read(K/"SHIFT_O.txt","5a663f6a12f884791dcd396e129b98a15e943145af2d83b00070f55098280953")
    read(K/"desk_o.py","89097db33764166efb9648ac8e0fbd0890200ff98859b2247aaea7a6bc4dd926")
    b=make()
    with (HERE/"combined_29p.sh").open("xb") as f:f.write(b)
    print("DERIVED",sha256(b).hexdigest(),len(b))
    read(HERE/"build.py",sys.argv[1])
