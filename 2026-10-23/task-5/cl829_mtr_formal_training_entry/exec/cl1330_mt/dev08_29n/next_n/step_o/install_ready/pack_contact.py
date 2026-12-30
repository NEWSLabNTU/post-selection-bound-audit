"""Emit two separate requests. No shell or station launch API."""
from pathlib import Path
import ast, json, shlex, sys, base64, textwrap
from hashlib import sha256
H=Path(__file__).resolve().parent
PREFIX=("nvidia-smi --help >/dev/null || exit 70\n"
        "set -eu\numask 077\nulimit -c 0\n"
        "export CUDA_VISIBLE_DEVICES='' OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1\n")
ARCHIVE="ebd0c30200e1f627bf018c07ab2c788bc11ff478a1827edc29462ce59f748116"
MANIFEST="2a0d39219edf823ba9c6d0042a84881b1ada759f38c05568b1943aa53472a7d4"
PROGRAM="e216f6a2bc6a0bb8f1f8c0b3df062ba4f2e593fea5ab753fbfc10a54169f14f5"
ADMIN="2ca6e0885f170652890647d73729bd40cbe127485ec525409230f0a6c4f06c26"
def sha(b):
    return sha256(b).hexdigest()
def check(label,x,y):
    print(label,"observed=",x,"expected=",y,flush=True)
    if x!=y:raise SystemExit(1)
def read(p,version):
    raw=p.read_bytes()
    check(p.name,sha(raw),version)
    return raw
def blob(obj):
    return json.dumps(obj,ensure_ascii=True,indent=2,sort_keys=True).encode('ascii')+b'\n'
def write(name,b):
    with (H/name).open("xb") as f:
        f.write(b)
    print(name,len(b),sha(b))
    check('write '+name,(H/name).read_bytes()==b,True)
def wire(text):
    return (PREFIX+"builtin printf '%s\\n' "+shlex.quote(text.rstrip("\n"))+" | /usr/bin/python3 -IBS -\n").encode("ascii")
def assignment(src,key):
    value,=[s.value for s in ast.parse(src).body if isinstance(s,ast.Assign) and s.targets[0].id==key]
    return ast.literal_eval(value)
def check_return(contract,request,actual_exit,wrapper_exit,out,err):
    if type(actual_exit)!=int or type(wrapper_exit)!=int or actual_exit!=0 or wrapper_exit!=0:
        return False
    return (sha(request)==contract["wire_sha256"] and len(request)==contract["wire_bytes"]
            and out==contract["only_stdout"].encode("ascii") and err==b"")
def pack(own,plan,ticket):
    read(Path(__file__),own)
    read(H/'PLAN_CONTACT_08.md',plan)
    proof=read(H/'CLAIMS_PLAN_CONTACT_08.txt',ticket).decode("utf-8-sig").splitlines()
    check("receipt",proof[-1],"RESULT: PASS")
    check("filled","draft sha256 after fill: "+plan in proof,True)
    doc=json.loads(read(H.parent/'SOFTWARE_08.json',MANIFEST))
    archive=read(H.parent/'DEV08_SOFTWARE_PC.zip',ARCHIVE)
    source=read(H/'software_241.py',PROGRAM).decode("ascii").replace("\r\n","\n")
    note=read(H/'admin_receipt_241.py.in',ADMIN).decode("ascii").replace("\r\n","\n")
    versions={p:x['sha256'] for p,x in doc['members'].items()}
    check("members",len(versions),16)
    check("exact mapping",assignment(source,'EXPECTED')==versions,True)
    check("source archive",assignment(source,'ARCHIVE'),ARCHIVE)
    check("prior archive",doc['archive'],ARCHIVE)
    check("vacancies",[doc[k] for k in ("signature_A","permission","approved_deployment","ROOT","REAL_H5","REAL_SHA","prior")],[None]*7)
    check("no administrative file list",assignment(note,"RECEIPTS"),())
    payload=base64.b64encode(archive).decode("ascii")
    body=source.rstrip()+"\n\nraise SystemExit(main(\n"+''.join('    b"'+line+'"\n' for line in textwrap.wrap(payload,120)) + "))\n"
    request=wire(body)
    empty=wire(note.rstrip()+"\n\nraise SystemExit(receipt_main())\n")
    stamp=sha(json.dumps(versions,sort_keys=True,separators=(",",":")).encode('ascii'))
    contract=dict(scope="MTR nuPlan 08, PC candidate, software only",authorization=None,dispatch=None,
                  wrapper_ticket=None,wrapper_program=None,site_check=None,active_binding=None,
                  current_signature=None,production=None,pc_source=PROGRAM,manifest=MANIFEST,
                  host=assignment(source,"HOST"),user=assignment(source,"USER"),
                  destination="/".join(assignment(source,k) for k in ("HOME","PARENT","NEW")),
                  script="INSTALL_08_241.sh",transport="bash -s stdin, exact ASCII LF, no tty",wire_bytes=len(request),
                  wire_sha256=sha(request),archive_sha256=ARCHIVE,member_count=len(versions),
                  tree_sha256=stamp,only_stdout="SOFTWARE08 VERIFIED 16 "+ARCHIVE+" "+stamp+"\n",
                  only_stderr="",actual_exit=0,wrapper_exit=0,stop="no retry or cleanup",
                  administrative_template=dict(name="ADMIN_CONTACT_241.sh.in",sha256=sha(empty),dispatch=None,sources=[]))
    write("INSTALL_08_241.sh",request)
    write("ADMIN_CONTACT_241.sh.in",empty)
    write("INSTALL_CONTRACT_08.json",blob(contract))
    read(Path(__file__),own)
    print("PC REQUEST READY FOR REVIEW")
if __name__=="__main__":
    pack(*sys.argv[1:])
