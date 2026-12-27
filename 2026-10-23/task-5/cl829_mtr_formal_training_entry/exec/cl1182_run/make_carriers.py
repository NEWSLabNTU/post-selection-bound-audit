"""Carriers for 241: each holds one approved script, compares its digest and runs it with its argument. usage: python -I -B make_carriers.py"""
import base64, hashlib
from pathlib import Path
E = Path(__file__).resolve().parent.parent
sha = lambda b: hashlib.sha256(b).hexdigest()
PRE = '''echo "MULTI $(pgrep -u thsxw -af 'cl1005_multiobj/[w]omd' | wc -l)"
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader
if pgrep -u thsxw -f 'cl1005_multiobj/[w]omd' > /dev/null; then echo "NOT_STARTED the multi-object run is there"; exit 3; fi
'''
for name, src, arg, pre in (("c_start_rows.sh", "cl1172_pos06/start_rows_241.sh", "start", PRE), ("c_install_06.sh", "cl1172_r_full/install/install_r3.sh", "241_06", ""),
                            ("c_install_08.sh", "cl1172_r_full/install/install_r3.sh", "241_08", ""), ("c_resume.sh", "cl1172_r_full/install/resume_241_r3.sh", "resume", ""), ("c_release_g0.sh", "cl1172_r_full/install/resume_241_r3.sh", "release_g0", "")):
    raw = (E / src).read_bytes()
    b = base64.b32encode(raw).decode()
    body = "\n".join(b[i:i + 120] for i in range(0, len(b), 120))
    t = "set -u\n# carrier of the approved %s, argument %s (CL1182)\n%sT=$(base32 -d <<'B32'\n%s\nB32\necho x)\nT=${T%%x}\n[ \"$(printf '%%s' \"$T\" | sha256sum | cut -d' ' -f1)\" = %s ] || { echo BAD_DIGEST; exit 3; }\necho CARRIER_DIGEST_OK\nprintf '%%s' \"$T\" | bash -s %s; echo \"CARRIER_RC $?\"\n" % (src.split("/")[-1], arg, pre, body, sha(raw), arg)
    (E / "cl1182_run" / name).write_bytes(t.encode())
    print(sha(t.encode()), name)
