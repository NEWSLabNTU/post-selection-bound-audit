"""Carriers of the scripts approved by CL1189. usage: python -I -B make_carriers.py"""
import base64, hashlib
from pathlib import Path
E = Path(__file__).resolve().parent.parent; I = "cl1172_r_full/install4/"
sha = lambda b: hashlib.sha256(b).hexdigest()
OK = {"install_r4.sh": "4a32f1369a527a783c6785c4651084a933069cba95aa0faa43a8a1c0fe4cbc20", "resume_241_r4.sh": "31d4077df1d7b124a25616cabd1e49832c4ca7c6244a3b749350b44731b037a7"}
for name, src, arg in (("c_install4_06.sh", "install_r4.sh", "241_06"), ("c_install4_08.sh", "install_r4.sh", "241_08"), ("c_resume4.sh", "resume_241_r4.sh", "resume"), ("c_release4_g0.sh", "resume_241_r4.sh", "release_g0")):
    raw = (E / I / src).read_bytes(); assert sha(raw) == OK[src]
    b = base64.b32encode(raw).decode(); body = "\n".join(b[i:i + 120] for i in range(0, len(b), 120))
    t = "set -u\n# carrier of the approved %s, argument %s (CL1189)\nT=$(base32 -d <<'B32'\n%s\nB32\necho x)\nT=${T%%x}\n[ \"$(printf '%%s' \"$T\" | sha256sum | cut -d' ' -f1)\" = %s ] || { echo BAD_DIGEST; exit 3; }\necho CARRIER_DIGEST_OK\nprintf '%%s' \"$T\" | bash -s %s; echo \"CARRIER_RC $?\"\n" % (src, arg, body, OK[src], arg)
    (E / "cl1189_run" / name).write_bytes(t.encode()); print(sha(t.encode()), name)
