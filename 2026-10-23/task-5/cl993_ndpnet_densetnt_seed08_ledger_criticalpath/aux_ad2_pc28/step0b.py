"""AD2 28B, new administrative step zero. No imports of project code."""
from pathlib import Path
from hashlib import sha256
from stat import S_ISREG

root = Path.cwd() / "cl_mainline_coord_resume_20261226" / "takeover"

def require(label, actual, expected):
    print(label, "observed=",actual,"expected=",expected, flush=True)
    if actual != expected:
        raise SystemExit(2)

def admin(relative, pin):
    path=root / relative
    st=path.lstat()
    require(relative+" ordinary",S_ISREG(st.st_mode) and path.resolve(strict=True)==path and not(getattr(st,"st_file_attributes",0)&1024),True)
    b=path.read_bytes()
    require(relative,sha256(b).hexdigest(),pin)
    return b.decode("utf-8-sig")

def compare(name, expected, adjacent):
    verdict=admin("CLAIMS_"+name+".txt", adjacent).splitlines()
    require(name+" last",verdict[-1],"RESULT: PASS")
    require(name+" after fill",verdict[1],"draft sha256 after fill: "+expected)
    admin(name+".md",expected)

compare("DISPATCH_AUX_RECEIPT_CHECK_28B","89f9ca488ff25ebc3fafd6839763c7249b3c70a6f616b5e477b5e56fb31e96b2","ca76cfe49feb6c675cb4b9ca1503634796e72a85e934fa5787e19be50c988a03")
compare("DISPATCH_AUX_ENGINEERING_WOMD_28A","c09b653e3807dc70ae1e3cbdb84c9c90b8141bbf6fd7f82d559d819efde472e4","53e929b323500cb2eb1a9582db95bcf45ad298e3b788e2136b6c1caa579932ad")
authority=admin("OWNER_1308_20261226.txt","e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c")
require("coordination","01a2b0bf-f980-7873-aa98-d3d18493af92" in authority,True)
request=admin("records/owner_aux_matrix28.json","1acd744353c8153b761c1d742d4c60ca760dd8a7aefe7d8d1eebcbcd894df76b")
require("auxiliary order","01a2ba70-318a-73c0-ba7f-b333b81d6c13" in request,True)
print("AD2 28B administrative identity checks complete.")
