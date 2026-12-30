nvidia-smi --help >/dev/null || exit 70
set -eu
umask 077
ulimit -c 0
export CUDA_VISIBLE_DEVICES='' OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 LC_ALL=C
builtin printf '%s\n' 'import base64, hashlib, os, pwd, resource, socket, stat, sys

HOST = "newslab-server-241"
PARTS = ("home","thsxw","cl829_mtr_scoring","p06_cl149_29q7_01")
NAMES = ("cl149_gate.py",)
SPEC = {"cl149_gate.py": [8172, "04f1bd4b92cb20b7a4225b351f052d71361caaaebc3ae1acc62e05f5944fbe14"]}
RELEASE = "87685c77d872a231056b2e5cbfd78a3c289528fc83ec33a6b9943e6f355b4d6a"
D = os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW | os.O_CLOEXEC
W = os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW | os.O_CLOEXEC
R = os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK | os.O_CLOEXEC
stage = 71

def need(test):
    if not test:
        raise ValueError("installation stopped")

def h(b):
    return hashlib.sha256(b).hexdigest()

def checked(buf):
    b=base64.b64decode(buf,validate=True)
    need([len(b),h(b)]==SPEC[NAMES[0]])
    return {NAMES[0]: b}

def same(fd,parent,name):
    a=os.fstat(fd)
    b=os.stat(name,dir_fd=parent,follow_symlinks=False)
    need((a.st_dev,a.st_ino,a.st_mode)==(b.st_dev,b.st_ino,b.st_mode))

def directory(fd,level):
    s=os.fstat(fd)
    need(stat.S_ISDIR(s.st_mode))
    if level>=2:
        need(s.st_uid==os.getuid() and not s.st_mode & 0o022)
    if level>=4:
        need(stat.S_IMODE(s.st_mode)==0o700)

def file_key(fd,parent,name,raw):
    s=os.fstat(fd)
    need(stat.S_ISREG(s.st_mode) and stat.S_IMODE(s.st_mode)==0o600)
    need(s.st_nlink==1 and s.st_uid==os.getuid() and s.st_size==len(raw))
    same(fd,parent,name)
    return (s.st_dev,s.st_ino,s.st_size,s.st_mtime_ns,s.st_ctime_ns)

def install(buf):
    global stage
    need(sys.platform=="linux" and sys.version_info[:2]>=(3,8))
    need(sys.flags.isolated and sys.flags.no_site and sys.dont_write_bytecode)
    need(socket.gethostname()==HOST and os.geteuid()==os.getuid()==1000090)
    acct=pwd.getpwuid(os.getuid())
    need((acct.pw_name,acct.pw_dir)==("thsxw","/home/thsxw"))
    need(os.environ.get("CUDA_VISIBLE_DEVICES")=="" and resource.getrlimit(resource.RLIMIT_CORE)[0]==0)
    need(os.umask(0o077)==0o077)
    stage=72
    data=checked(buf)
    stage=73
    dirs=[]
    opened=[]
    try:
        dirs.append(os.open("/",D))
        for level,name in enumerate(PARTS,1):
            if level==4:
                fs=os.fstatvfs(dirs[-1])
                unit=fs.f_frsize or fs.f_bsize
                need(unit>0 and fs.f_bavail>=2+sum((len(x)+unit-1)//unit for x in data.values()))
                need(not fs.f_files or fs.f_favail>=len(data)+2)
            if level>=4:
                stage=74
                os.mkdir(name,0o700,dir_fd=dirs[-1])
            dirs.append(os.open(name,D,dir_fd=dirs[-1]))
            directory(dirs[-1],level)
            same(dirs[-1],dirs[-2],name)
        p=dirs[-1]
        stage=75
        saved={}
        for name,b in data.items():
            fd=os.open(name,W,0o600,dir_fd=p)
            try:
                view=memoryview(b)
                while view:
                    n=os.write(fd,view)
                    need(n>0)
                    view=view[n:]
                os.fsync(fd)
                saved[name]=file_key(fd,p,name,b)
            finally:
                os.close(fd)
        for fd in dirs[-2:]:
            os.fsync(fd)
        stage=76
        lines=["MT241-Q7 STATIC1 "+RELEASE,"/"+"/".join(PARTS)]
        for name,b in data.items():
            fd=os.open(name,R,dir_fd=p)
            opened.append((fd,name))
            need(file_key(fd,p,name,b)==saved[name])
            got=bytearray()
            while len(got)<len(b):
                part=os.read(fd,len(b)-len(got))
                need(part)
                got.extend(part)
            need(not os.read(fd,1) and got==b and h(got)==SPEC[name][1])
            lines.append("%s %d %s" % (name,len(got),h(got)))
        need(set(os.listdir(p))==set(NAMES))
        for fd,name in opened:
            need(file_key(fd,p,name,data[name])==saved[name])
        for i,name in enumerate(PARTS,1):
            directory(dirs[i],i)
            same(dirs[i],dirs[i-1],name)
        return "\n".join(lines+["END MT241-Q7",""])
    finally:
        for fd,name in reversed(opened):
            os.close(fd)
        for fd in reversed(dirs):
            os.close(fd)

def main(frame):
    try:
        reply=install(frame)
    except Exception:
        print("MT241-Q7 STOP %d" % stage,file=sys.stderr,flush=True)
        return stage
    sys.stdout.write(reply)
    sys.stdout.flush()
    return 0

raise SystemExit(main(
"IiIiQ0wxNDkgaW50ZXJmYWNlLCBRNiByZXZpZXcgY2FuZGlkYXRlLiBObyBpc3N1ZXIsIGxhdW5jaGVyLCBvdXRwdXQgb3IgYWNj"
"ZXNzIGdyYW50LgoKVGhlIG9yaWdpbmFsIENMODEyIGNhbGxlciB2YWxpZGF0ZXMgc291cmNlIGJpbmRpbmdzLCBmb3JtYWwgbGVk"
"Z2VyIGFuZCBBMSwgb3BlbnMgdGhlCmF1dGhvcml6ZWQgcmVhZGVyIGFuZCBvd25zIGFsbCBvdXRwdXRzLiBDTDEwMCBhbG9uZSBp"
"bXBsZW1lbnRzIHRoZSBkZWNpc2lvbi4gVGhpcwp2ZXJzaW9uIGFjY2VwdHMgZXhwbGljaXQgdGltZXN0YW1wcyBhbmQgZXhwbGlj"
"aXQgcmVjb3JkaW5nL2RheSBwYWlycyBvbmx5LgoiIiIKaW1wb3J0IGNzdgppbXBvcnQgZ3ppcAppbXBvcnQgaGFzaGxpYgppbXBv"
"cnQgaW8KaW1wb3J0IHJlCmltcG9ydCBzeXMKZnJvbSBudW1iZXJzIGltcG9ydCBJbnRlZ3JhbApmcm9tIHBhdGhsaWIgaW1wb3J0"
"IFBhdGgKCmltcG9ydCBudW1weSBhcyBucApmcm9tIGNsMTMxIGltcG9ydCBjYWNoZV9idWlsZCBhcyBDQiwgbmF0aXZlX3Jvd3Mg"
"YXMgTlIsIHNjb3JpbmcKZnJvbSBjbDEzMS5jb21tb24gaW1wb3J0IGNhbm9uaWNhbF9qc29uLCBndWFyZF9wYXRoLCB3aW5kb3df"
"aWQKClZFUlNJT04gPSAnY2wxNDktZjMtcTYtcmV2aWV3LTEnClNDT1JFUiA9ICcyYzQyMmI4MzAyYzg0MzY5OTQxZGE2ZDE1ZWI0"
"MmNjYzVjOTBjM2NlM2M2YTI4MDM1NzE5ZTY1YTkzMWM3YmI1JwpSRUZFUkVOQ0UgPSAnYzc0MmVhZTVmMjg5YjliMWRmNWUzYzg2"
"Y2FmOGIzMzk0YjQwODM3ZTVhYWU5MzI5ODBjYzYwZWY3ZGM2ZDliYicKRUxJR0lCSUxJVFkgPSAnMGRlNTczMDE2NjM4ZGRiNDMx"
"NWI3OTYxZDE2MTE1NjU5MjZmYmE5MzNjMDI5MDk0NmY5ODQ2ZTlmMjcyNzk0NScKUFVSUE9TRSA9ICdtaW5pbXVtX3VzYWJpbGl0"
"eV9nYXRlJwoKCmRlZiBfcmVxdWlyZShvaywgcmVhc29uKToKICAgIGlmIG5vdCBvazoKICAgICAgICByYWlzZSBWYWx1ZUVycm9y"
"KHJlYXNvbikKCgpkZWYgX2hhc2goZGF0YSk6CiAgICByZXR1cm4gaGFzaGxpYi5zaGEyNTYoZGF0YSkuaGV4ZGlnZXN0KCkKCgpk"
"ZWYgX3RleHQodmFsdWUpOgogICAgX3JlcXVpcmUoaXNpbnN0YW5jZSh2YWx1ZSwgc3RyKSBhbmQgdmFsdWUgYW5kIHZhbHVlID09"
"IHZhbHVlLnN0cmlwKCksICdpZGVudGlmaWVyJykKICAgIHJldHVybiB2YWx1ZQoKCmRlZiBfZGlnZXN0KHZhbHVlKToKICAgIF9y"
"ZXF1aXJlKHJlLmZ1bGxtYXRjaCgnWzAtOWEtZl17NjR9JywgX3RleHQodmFsdWUpKSwgJ2RpZ2VzdCcpCiAgICByZXR1cm4gdmFs"
"dWUKCgpkZWYgX2JvdW5kKHBhdGgsIGV4cGVjdGVkKToKICAgIHJlYWwgPSBQYXRoKGd1YXJkX3BhdGgocGF0aCkpLnJlc29sdmUo"
"c3RyaWN0PVRydWUpCiAgICByYXcgPSBQYXRoKGd1YXJkX3BhdGgocmVhbCkpLnJlYWRfYnl0ZXMoKQogICAgX3JlcXVpcmUoX2hh"
"c2gocmF3KSA9PSBfZGlnZXN0KGV4cGVjdGVkKSwgJ2ZpbGUgdmVyc2lvbicpCiAgICByZXR1cm4gcmF3CgoKZGVmIF9sb2FkX3Bh"
"aXIoZGlyZWN0b3J5KToKICAgICIiIkZvbGxvdyB0aGUgcmVsZWFzZWQgQ0wxMzEgQSBsb2FkZXIgYW5kIHZlcmlmeSB0aGUgYWN0"
"dWFsIFJQIG9yaWdpbi4iIiIKICAgIGJhc2UgPSBQYXRoKGd1YXJkX3BhdGgoZGlyZWN0b3J5KSkucmVzb2x2ZShzdHJpY3Q9VHJ1"
"ZSkKICAgIHRhcmdldCA9IGJhc2UgLyAnZWdvX3Njb3Jlci5weScKICAgIHJlZmVyZW5jZSA9IGJhc2UgLyAncmVmZXJlbmNlX3By"
"ZWRpY3RvcnMucHknCiAgICBfcmVxdWlyZSgoc2NvcmluZy5FR09fU0NPUkVSX1NIQTI1Niwgc2NvcmluZy5SRUZFUkVOQ0VfUFJF"
"RElDVE9SU19TSEEyNTYpID09CiAgICAgICAgICAgICAoU0NPUkVSLCBSRUZFUkVOQ0UpLCAnQ0wxMzEgcGlucycpCiAgICBfcmVx"
"dWlyZSh0YXJnZXQucmVzb2x2ZSgpID09IHRhcmdldCBhbmQgcmVmZXJlbmNlLnJlc29sdmUoKSA9PSByZWZlcmVuY2UsICdzb3Vy"
"Y2UgYWxpYXMnKQogICAgX2JvdW5kKHRhcmdldCwgU0NPUkVSKQogICAgX2JvdW5kKHJlZmVyZW5jZSwgUkVGRVJFTkNFKQogICAg"
"aWYgJ3JlZmVyZW5jZV9wcmVkaWN0b3JzJyBpbiBzeXMubW9kdWxlczoKICAgICAgICBfcmVxdWlyZShQYXRoKHN5cy5tb2R1bGVz"
"WydyZWZlcmVuY2VfcHJlZGljdG9ycyddLl9fZmlsZV9fKS5yZXNvbHZlKCkgPT0gcmVmZXJlbmNlLAogICAgICAgICAgICAgICAg"
"ICdyZWZlcmVuY2Ugb3JpZ2luJykKICAgIG1vZHVsZSA9IHNjb3JpbmcubG9hZF9lZ29fc2NvcmVyKHN0cihiYXNlKSkKICAgIF9y"
"ZXF1aXJlKFBhdGgobW9kdWxlLl9fZmlsZV9fKS5yZXNvbHZlKCkgPT0gdGFyZ2V0IGFuZAogICAgICAgICAgICAgUGF0aChtb2R1"
"bGUuUlAuX19maWxlX18pLnJlc29sdmUoKSA9PSByZWZlcmVuY2UgYW5kCiAgICAgICAgICAgICBtb2R1bGUuRUxJR19TSEEgPT0g"
"RUxJR0lCSUxJVFksICdzY29yZXIgb3JpZ2luJykKICAgIF9ib3VuZCh0YXJnZXQsIFNDT1JFUikKICAgIF9ib3VuZChyZWZlcmVu"
"Y2UsIFJFRkVSRU5DRSkKICAgIHJldHVybiBtb2R1bGUKCgpkZWYgbG9hZF9lZ29fc2NvcmVyKGRpcmVjdG9yeSwgZWxpZ2liaWxp"
"dHkpOgogICAgcGF0aCA9IFBhdGgoZ3VhcmRfcGF0aChlbGlnaWJpbGl0eSkpLnJlc29sdmUoc3RyaWN0PVRydWUpCiAgICBfYm91"
"bmQocGF0aCwgRUxJR0lCSUxJVFkpCiAgICBzY29yZXIgPSBfbG9hZF9wYWlyKGRpcmVjdG9yeSkKICAgIGF1dGhvcml0eSA9IHNj"
"b3Jlci5sb2FkX2VsaWdpYmlsaXR5KHBhdGgpCiAgICBfcmVxdWlyZShhdXRob3JpdHkgaXMgc2NvcmVyLkUgYW5kIFBhdGgoYXV0"
"aG9yaXR5Ll9fZmlsZV9fKS5yZXNvbHZlKCkgPT0gcGF0aCwgJ2VsaWdpYmlsaXR5IG9yaWdpbicpCiAgICBfYm91bmQocGF0aCwg"
"RUxJR0lCSUxJVFkpCiAgICByZXR1cm4gc2NvcmVyLCBhdXRob3JpdHkKCgpkZWYgX3RhYmxlKHBhdGgsIGV4cGVjdGVkLCBjb2x1"
"bW5zKToKICAgIHJhdyA9IF9ib3VuZChwYXRoLCBleHBlY3RlZCkKICAgIGlmIHN0cihwYXRoKS5lbmRzd2l0aCgnLmd6Jyk6CiAg"
"ICAgICAgcmF3ID0gZ3ppcC5kZWNvbXByZXNzKHJhdykKICAgIHJvd3MgPSBjc3YuRGljdFJlYWRlcihpby5TdHJpbmdJTyhyYXcu"
"ZGVjb2RlKCd1dGYtOC1zaWcnKSwgbmV3bGluZT0nJyksIHN0cmljdD1UcnVlKQogICAgaGVhZGVyID0gcm93cy5maWVsZG5hbWVz"
"IG9yIFtdCiAgICBfcmVxdWlyZShsZW4oaGVhZGVyKSA9PSBsZW4oc2V0KGhlYWRlcikpIGFuZCBzZXQoY29sdW1ucykgPD0gc2V0"
"KGhlYWRlciksICd0YWJsZSBoZWFkZXInKQogICAgdmFsdWVzID0gbGlzdChyb3dzKQogICAgX3JlcXVpcmUodmFsdWVzIGFuZCBh"
"bGwoTm9uZSBub3QgaW4gcm93IGFuZCBOb25lIG5vdCBpbiByb3cudmFsdWVzKCkgZm9yIHJvdyBpbiB2YWx1ZXMpLAogICAgICAg"
"ICAgICAgJ3RhYmxlIHNoYXBlJykKICAgIHJldHVybiB2YWx1ZXMKCgpkZWYgc3BsaXRfdmVoaWNsZV9kYXkoZGF5KToKICAgIGRh"
"dGUsIHNlcCwgdmVoaWNsZSA9IF90ZXh0KGRheSkucGFydGl0aW9uKCdfJykKICAgIF9yZXF1aXJlKHNlcCA9PSAnXycsICd2ZWhp"
"Y2xlIGRheScpCiAgICByZXR1cm4gX3RleHQodmVoaWNsZSksIF90ZXh0KGRhdGUpCgoKZGVmIGlkZW50aXR5KHJvdyk6CiAgICBy"
"ZWMgPSBfdGV4dChyb3dbJ3JlY29yZGluZ19pZCddKQogICAgYW5jaG9yID0gcm93WydhY3R1YWxfYW5jaG9yX3RpbWVzdGFtcF91"
"cyddCiAgICBfcmVxdWlyZSgoaXNpbnN0YW5jZShhbmNob3IsIEludGVncmFsKSBhbmQgbm90IGlzaW5zdGFuY2UoYW5jaG9yLCBi"
"b29sKSkgb3IKICAgICAgICAgICAgIChpc2luc3RhbmNlKGFuY2hvciwgc3RyKSBhbmQgcmUuZnVsbG1hdGNoKCdbMC05XSsnLCBh"
"bmNob3IpKSwgJ2FuY2hvciB1bml0cycpCiAgICByZXR1cm4gcmVjLCBpbnQoYW5jaG9yKSwgX2RpZ2VzdChyb3dbJ21vZGVsX3Rp"
"bWVzdGFtcHNfc2hhMjU2J10pCgoKZGVmIHdpZF9vZihyb3cpOgogICAgcmVjLCBhbmNob3IsIF8gPSBpZGVudGl0eShyb3cpCiAg"
"ICByZXR1cm4gd2luZG93X2lkKHJlYywgYW5jaG9yKQoKCmRlZiByZWFkX3dpbmRvd19saXN0KHBhdGgsIGV4cGVjdGVkKToKICAg"
"IHJvd3MgPSBfdGFibGUocGF0aCwgZXhwZWN0ZWQsICgncmVjb3JkaW5nX2lkJywgJ2FjdHVhbF9hbmNob3JfdGltZXN0YW1wX3Vz"
"JywKICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAnbW9kZWxfdGltZXN0YW1wc19zaGEyNTYnLCAndmVoaWNsZV9k"
"YXknKSkKICAgIHNlZW4gPSBzZXQoKQogICAgZm9yIHJvdyBpbiByb3dzOgogICAgICAgIHNwbGl0X3ZlaGljbGVfZGF5KHJvd1sn"
"dmVoaWNsZV9kYXknXSkKICAgICAgICB3aWQgPSB3aWRfb2Yocm93KQogICAgICAgIF9yZXF1aXJlKHdpZCBub3QgaW4gc2Vlbiwg"
"J3JlcGVhdGVkIHdpbmRvdycpCiAgICAgICAgc2Vlbi5hZGQod2lkKQogICAgcmV0dXJuIHJvd3MKCgpkZWYgcmVhZF9tYXRjaGVk"
"KHBhdGgsIGV4cGVjdGVkKToKICAgICIiIkV4cGxpY2l0IENTViBvciBDU1YuZ3ogb2YgbWF0Y2hlZCByZWNvcmRpbmdfaWQsdmVo"
"aWNsZV9kYXkgb25seS4iIiIKICAgIHJvd3MgPSBfdGFibGUocGF0aCwgZXhwZWN0ZWQsICgncmVjb3JkaW5nX2lkJywgJ3ZlaGlj"
"bGVfZGF5JykpCiAgICByZXN1bHQgPSB7fQogICAgZm9yIHJvdyBpbiByb3dzOgogICAgICAgIHJlYyA9IF90ZXh0KHJvd1sncmVj"
"b3JkaW5nX2lkJ10pCiAgICAgICAgX3JlcXVpcmUoc2V0KHJvdykgPT0geydyZWNvcmRpbmdfaWQnLCAndmVoaWNsZV9kYXknfSwg"
"J21hdGNoZWQgcHJvamVjdGlvbicpCiAgICAgICAgX3JlcXVpcmUocmVjIG5vdCBpbiByZXN1bHQsICdyZXBlYXRlZCByZWNvcmRp"
"bmcnKQogICAgICAgIHNwbGl0X3ZlaGljbGVfZGF5KHJvd1sndmVoaWNsZV9kYXknXSkKICAgICAgICByZXN1bHRbcmVjXSA9IHJv"
"d1sndmVoaWNsZV9kYXknXQogICAgcmV0dXJuIHJlc3VsdAoKCmRlZiBhdXRob3JpdHlfZnJvbV9zY2VuZShzY2VuZSwgYW5jaG9y"
"KToKICAgICIiIlJlYWQgb25seSBhbiBleHBsaWNpdCBhYnNvbHV0ZSA4MS10aW1lIHZlY3RvciBhbmQgZWdvIGVsaWdpYmlsaXR5"
"IGZpZWxkcy4KICAgIE5vIGludGVycG9sYXRpb24sIHJlbGF0aXZlIHRpbWUgY29udmVyc2lvbiwgb3IgaW5mZXJyZWQgc2FtcGxp"
"bmcgY2xvY2suCiAgICAiIiIKICAgIG1ldGEgPSBzY2VuZVsnbWV0YWRhdGEnXQogICAgc2lkID0gbWV0YVsnc2RjX2lkJ10KICAg"
"IHRyYWNrID0gc2NlbmVbJ3RyYWNrcyddW3NpZF0KICAgIHRpbWVzID0gbWV0YVsndGltZXN0YW1wc191cyddCiAgICBfcmVxdWly"
"ZShsZW4odGltZXMpID09IDgxIGFuZCBhbGwoaXNpbnN0YW5jZSh0LCBJbnRlZ3JhbCkgYW5kCiAgICAgICAgICAgICBub3QgaXNp"
"bnN0YW5jZSh0LCBib29sKSBmb3IgdCBpbiB0aW1lcyksICdhYnNvbHV0ZSB0aW1lc3RhbXBzJykKICAgIHRpbWVzID0gW2ludCh0"
"KSBmb3IgdCBpbiB0aW1lc10KICAgIF9yZXF1aXJlKHRpbWVzWzIwXSA9PSBhbmNob3IgYW5kIGFsbChhIDwgYiBmb3IgYSxiIGlu"
"IHppcCh0aW1lcywgdGltZXNbMTpdKSksICdzY2VuZSBhbmNob3InKQogICAgdmFsaWQgPSBucC5hc2FycmF5KHRyYWNrWydzdGF0"
"ZSddWyd2YWxpZCddWzo1MV0pLmNvcHkoKQogICAgX3JlcXVpcmUodmFsaWQuc2hhcGUgPT0gKDUxLCkgYW5kIG5wLmlzaW4odmFs"
"aWQsICgwLCAxKSkuYWxsKCksICd2YWxpZGl0eSB2ZWN0b3InKQogICAgZWdvID0gZGljdCh0eXBlPXRyYWNrWyd0eXBlJ10sIHN0"
"YXRlPWRpY3QodmFsaWQ9dmFsaWQpKQogICAgcmV0dXJuIGRpY3QodGltZXN0YW1wc191cz10aW1lc1s6NTFdLAogICAgICAgICAg"
"ICAgICAgbW9kZWxfdGltZXN0YW1wc19zaGEyNTY9X2hhc2goY2Fub25pY2FsX2pzb24odGltZXMpLmVuY29kZSgndXRmLTgnKSks"
"CiAgICAgICAgICAgICAgICBzY2VuYXJpbz1kaWN0KG1ldGFkYXRhPWRpY3Qoc2RjX2lkPXNpZCksIHRyYWNrcz17c2lkOiBlZ299"
"KSkKCgpkZWYgX2NoZWNrX2Fzc2VtYmx5KGVzLCBhc20pOgogICAgcm93cyA9IGFzbVsnZXZhbF9saXN0J10KICAgIGtleXMgPSBb"
"aWRlbnRpdHkocm93KSBmb3Igcm93IGluIHJvd3NdCiAgICB3aWRzID0gW3dpZF9vZihyb3cpIGZvciByb3cgaW4gcm93c10KICAg"
"IF9yZXF1aXJlKGtleXMgYW5kIGxlbihzZXQoa2V5cykpID09IGxlbihrZXlzKSA9PSBsZW4oc2V0KHdpZHMpKSwgJ3dpbmRvdyB1"
"bmlxdWVuZXNzJykKICAgIF9yZXF1aXJlKF9oYXNoKGNhbm9uaWNhbF9qc29uKFtsaXN0KGspIGZvciBrIGluIGtleXNdKS5lbmNv"
"ZGUoJ3V0Zi04JykpID09CiAgICAgICAgICAgICBhc21bJ2lkZW50aXRpZXNfc2hhMjU2J10sICdpZGVudGl0eSBvcmRlcicpCiAg"
"ICBmb3IgbmFtZSBpbiAoJ2hpc3QnLCAnYXV0aG9yaXR5JywgJ21vZGVsX291dHB1dHMnKToKICAgICAgICBfcmVxdWlyZShzZXQo"
"YXNtW25hbWVdKSA9PSBzZXQoa2V5cyksICdhc3NlbWJseSBrZXlzJykKICAgIGRheXMgPSB7fQogICAgZm9yIHJvdywga2V5IGlu"
"IHppcChyb3dzLCBrZXlzKToKICAgICAgICBfcmVxdWlyZShlcy5pZGVudGl0eShyb3cpID09IGtleSwgJ3Njb3JlciBpZGVudGl0"
"eScpCiAgICAgICAgZGF5ID0gcm93Wyd2ZWhpY2xlX2RheSddCiAgICAgICAgX3JlcXVpcmUoZGF5cy5zZXRkZWZhdWx0KGtleVsw"
"XSwgZGF5KSA9PSBkYXkgYW5kIHNwbGl0X3ZlaGljbGVfZGF5KGRheSkgPT0KICAgICAgICAgICAgICAgICAocm93Wyd2ZWhpY2xl"
"X2lkJ10sIHJvd1snZGF0ZSddKSwgJ2RheSBiaW5kaW5nJykKICAgICAgICBhdXRoID0gYXNtWydhdXRob3JpdHknXVtrZXldCiAg"
"ICAgICAgX3JlcXVpcmUoYXV0aFsnbW9kZWxfdGltZXN0YW1wc19zaGEyNTYnXSA9PSBrZXlbMl0gYW5kCiAgICAgICAgICAgICAg"
"ICAgYXV0aFsndGltZXN0YW1wc191cyddWzIwXSA9PSBrZXlbMV0sICdhdXRob3JpdHkgaWRlbnRpdHknKQogICAgcmV0dXJuIGxp"
"c3QoemlwKGtleXMsIHdpZHMpKQoKCmRlZiByZWhlYXJzZShlcywgZWxpZywgYXNtKToKICAgICIiIkExIGlkZW50aXR5IGFuZCBl"
"bGlnaWJpbGl0eSBjaGVja3Mgb25seS4gTm8gdHJ1dGggcmVhZGVyIG9yIHNjb3JpbmcuIiIiCiAgICBfcmVxdWlyZShlbGlnIGlz"
"IGVzLkUgYW5kIGVsaWcgaXMgbm90IE5vbmUsICdlbGlnaWJpbGl0eSBiaW5kaW5nJykKICAgIHBhaXJzID0gX2NoZWNrX2Fzc2Vt"
"Ymx5KGVzLCBhc20pCiAgICBmb3Iga2V5LCBfIGluIHBhaXJzOgogICAgICAgIF9yZXF1aXJlKG5wLmFsbChlcy5hdXRob3JpdHlf"
"bWFzayhhc21bJ2F1dGhvcml0eSddW2tleV0sIGtleSkpLCAnYXV0aG9yaXR5IGNvbXBsZXRlbmVzcycpCiAgICByZXR1cm4gZGlj"
"dChpZGVudGl0aWVzX3NoYTI1Nj1hc21bJ2lkZW50aXRpZXNfc2hhMjU2J10sIHdpbmRvd3M9bGVuKHBhaXJzKSkKCgpkZWYgcnVu"
"X2dhdGUoZXMsIGFzbSwgcmVhZGVyKToKICAgICIiIkNvbnN1bWUgb25seSB0aGUgQ0w4MTIgY2FsbGVyJ3MgYWxyZWFkeSBjaGVj"
"a2VkIHJlYWRlci4gTm8gZ3JhbnQgaGVyZS4iIiIKICAgIGdhdGUgPSByZWFkZXIuZ2F0ZQogICAgX3JlcXVpcmUoZ2F0ZVsncHVy"
"cG9zZSddID09IFBVUlBPU0UsICdyZWFkZXIgcHVycG9zZScpCiAgICBpZiBnYXRlWydzcGxpdCddID09ICdzeW50aGV0aWMnOgog"
"ICAgICAgIF9yZXF1aXJlKGdhdGVbJ3VubG9ja2VkJ10gaXMgRmFsc2UsICdzeW50aGV0aWMgZ2F0ZScpCiAgICBlbHNlOgogICAg"
"ICAgIF9yZXF1aXJlKGdhdGVbJ3NwbGl0J10gPT0gJ2RldicgYW5kIGdhdGVbJ3VubG9ja2VkJ10gaXMgVHJ1ZSwgJ3JlYWRlciBz"
"cGxpdCcpCiAgICAgICAgX2RpZ2VzdChnYXRlWydyZWdpc3RyYXRpb25fc2hhMjU2J10pCiAgICBfcmVxdWlyZShlcy5FIGlzIG5v"
"dCBOb25lIGFuZCBlcy5FTElHX1NIQSA9PSBFTElHSUJJTElUWSwgJ2VsaWdpYmlsaXR5IGJpbmRpbmcnKQogICAgcGFpcnMgPSBf"
"Y2hlY2tfYXNzZW1ibHkoZXMsIGFzbSkKICAgIHJlY29yZHMgPSB7fQogICAgZm9yIGtleSwgd2lkIGluIHBhaXJzOgogICAgICAg"
"IGd0LCBtYXNrID0gcmVhZGVyLmdldCh3aWQpCiAgICAgICAgcmVjb3Jkc1trZXldID0gZGljdChhc21bJ2hpc3QnXVtrZXldLCBj"
"ZW50ZXJfZ3RfdHJhanM9Z3QsIGNlbnRlcl9ndF90cmFqc19tYXNrPW1hc2spCiAgICByZXR1cm4gZXMuc2NvcmUoYXNtWydldmFs"
"X2xpc3QnXSwgcmVjb3JkcywgYXNtWydhdXRob3JpdHknXSwgYXNtWydtb2RlbF9vdXRwdXRzJ10pLCBsZW4ocmVjb3JkcykK"
))' | /usr/bin/python3 -IBS -
