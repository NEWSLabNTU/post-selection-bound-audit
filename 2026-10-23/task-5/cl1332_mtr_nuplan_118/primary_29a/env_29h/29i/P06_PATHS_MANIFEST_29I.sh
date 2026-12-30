nvidia-smi --help >/dev/null 2>&1 || exit $?
export CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1
exec /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python3.10 -IBS -X utf8 -c '
import hashlib, json, os, stat, sys

paths = {"home":"/home/thsxw/cl829_mtr_scoring/dev0607_26","evo":"/mnt/evo/thsxw/cl829_mtr_scoring/dev0607_26","control":"/home/thsxw/cl829_mtr_scoring/site_20261225/dev0607_control/01_s06_f3"}
bundle = "/home/thsxw/cl829_mtr_scoring/site_20261225/r3/bundle_s06/candidate_01"
expected = (
    ("S03_INPUTS.json", "56e7527fdb2db98f58fb2b1314dccbd59bfa53d8f5ec675986c7ba85ef1a9af9"),
    ("access_io.py", "bfd80d4318b20d7963af8cea7f77dbc6747eccb0b92d6c28d9acaef7a9039ecb"),
    ("candidate_manifest.json", "06ba8b10a989ac8b6b627cfbfb9c5b4058e3d365dce281c426b276caac3596cc"),
    ("cl807_forward.py", "2bcc7ed73f4bfa4d6159f85c401b1c73db6e2b42607bf84df89f4ede2ca51d5d"),
    ("dev_bindings.json", "426ff289fa7094ebc193e9f20a1f9eea62a775cc5ffcdb801a84338066bd45ec"),
    ("f3_inputs.py", "8a0ba0883c1305e366ebd538aad13d4f4ad2d00f4c50c0ef9e27ce6958d60064"),
    ("index_mtr_ledger.py", "f81198cc1dc11c0f6db8e229508e2a2c2e6be9c2757b30cc5cb2364d68eb379e"),
    ("log-format.md", "ea1aca206b410100559713371caa9d0a9e57eec7eab70f4a1cda383e139446a6"),
    ("mtr_binding.py", "e0e3b3c5b0de9e2d69e91504cee377ddc81750a9dee47be38aaa5f7b43698bde"),
    ("oracle_mtr.py", "aa392545bcdff3b12ad247e6897e0d8ce749593fd6a4c1698136bba4d034fccc"),
    ("order_gate.py", "1af2c709543e5be5ecece7b2150b4760c333a2f9ef3eee6ab8f5937a6dad21ed"),
    ("packing_gate.py", "9119af799c85100e1df7f6c95dbbefdf98fdfa5f6047986f6a6c51cceda10b45"),
    ("preconditions.py", "f16d687fd0378a01af7ecd1a05c3771ae61d24a577c00804f694209c058f0d60"),
    ("registered_scores.py", "74459d6e5716784bdb3c448908eecfb132f72e04295888a5fe9cebfccee887f9"),
    ("rehearsal_faults.py", "94b0105b33a3aa1cea2468cdfd84dfc384e0c6f2b5c1fbcba253a846451447a2"),
    ("rehearse_mtr.py", "f4a559317e3e59732cf4ac18c0ed19ec3465eb8ba7b25af4d459347845b52fb7"),
    ("run_cl807.py", "1d3daf719b049ca00a2ce4dfeab642dca78d9d352cfec52b8e2d24a4a360c057"),
    ("scoring_entries.py", "c9097faceb75cfebbaafc4cf5f75bb026c6459cebf3738ad62ed26d899e5dcc3"),
    ("wfledger/__init__.py", "1f9523a29713d72c57c91355d1159d03ef577a22f7d5c60e8f1768f27ad50782"),
    ("wfledger/history.py", "14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f"),
    ("wfledger/ledger.py", "feea10688b83e40c69594fbe72fe0cd0e971ec6a7f9b7fbd365be47f0a265567"),
    ("wfledger/packing.py", "6be592d34b77bff88a830bab083bd6aec306feef8326541aceba4dbe92c58457"),
    ("wfledger/radii.py", "d528264fd298ca8728b451a0ef90c602ae8c0ef643981b6d8eae494d6cb9ddfc"),
    ("wfledger/scoring.py", "0b5cd29df584a2491e69c55aa114da418c5a4c683398e1fcacc778013f9fd07e"),
    ("wfledger/storage.py", "3cc9ddaa5fa62276485ecfc46a34a9a0ccd09a6d286f7eeaa362cfa7a91e2c65"),
)
flags = os.O_PATH | os.O_NOFOLLOW | os.O_DIRECTORY | os.O_CLOEXEC

def reason(exc):
    if isinstance(exc, FileNotFoundError):
        return "MISSING"
    if isinstance(exc, NotADirectoryError):
        return "NOT_DIRECTORY"
    if isinstance(exc, PermissionError):
        return "DENIED"
    return "HOLD"

def identity(st):
    return st.st_dev, st.st_ino

def descend(parent, name):
    before = os.stat(name, dir_fd=parent, follow_symlinks=False)
    if stat.S_ISLNK(before.st_mode):
        return None, "LINK"
    if not stat.S_ISDIR(before.st_mode):
        return None, "NOT_DIRECTORY"
    fd = os.open(name, flags, dir_fd=parent)
    if identity(before) != identity(os.fstat(fd)):
        os.close(fd)
        return None, "CHANGED"
    return fd, "PRESENT"

def location(path, read=None):
    fd = None
    depth = 0
    state = "PRESENT"
    try:
        fd = os.open("/", flags)
        for name in path.split("/")[1:]:
            try:
                child, state = descend(fd, name)
            except OSError as exc:
                state = reason(exc)
            if state != "PRESENT":
                break
            os.close(fd)
            fd = child
            depth += 1
        if read is not None:
            return read(fd) if state == "PRESENT" else dict(state=state, matched=0, at=0)
        info = dict(state=state, depth=depth)
        if state in ("MISSING", "PRESENT") and depth >= 2:
            info["anchor"] = list(identity(os.fstat(fd)))
            info["wx"] = os.access(".", os.W_OK | os.X_OK, dir_fd=fd, effective_ids=True)
        return info
    except OSError as exc:
        return dict(state=reason(exc), depth=depth)
    finally:
        if fd is not None:
            os.close(fd)

def revision(st):
    return identity(st), st.st_mode, st.st_size, st.st_mtime_ns, st.st_ctime_ns

def member(parent, name, pin):
    st = os.stat(name, dir_fd=parent, follow_symlinks=False)
    if not stat.S_ISREG(st.st_mode):
        return "NOT_REGULAR"
    handle = os.open(name, os.O_RDONLY | os.O_NONBLOCK | os.O_CLOEXEC | os.O_NOFOLLOW, dir_fd=parent)
    try:
        if revision(os.fstat(handle)) != revision(st):
            return "CHANGED"
        h = hashlib.sha256()
        while True:
            block = os.read(handle, 65536)
            if not block:
                break
            h.update(block)
        if (revision(os.fstat(handle)) != revision(st) or
                revision(os.stat(name, dir_fd=parent, follow_symlinks=False)) != revision(st)):
            return "CHANGED"
        return "MATCH" if h.hexdigest() == pin else "MISMATCH"
    finally:
        os.close(handle)

def package(fd):
    sub = None
    try:
        for index, (rel, pin) in enumerate(expected, 1):
            directory, _, name = rel.rpartition("/")
            try:
                state = "PRESENT"
                if directory and sub is None:
                    sub, state = descend(fd, directory)
                if state == "PRESENT":
                    state = member(sub if directory else fd, name, pin)
            except OSError as exc:
                state = reason(exc)
            if state != "MATCH":
                return dict(state=state, matched=index-1, at=index)
        return dict(state="ALL_LISTED_MATCH", matched=len(expected), at=None)
    finally:
        if sub is not None:
            os.close(sub)

if sys.platform != "linux":
    raise SystemExit(9)
results = {key:location(val) for key, val in paths.items()}
results["software"] = location(bundle, package)
frame = dict(kind="paths_manifest", origin="P06_29I_241_PATHS_MANIFEST_118", results=results)
sys.stdout.buffer.write((json.dumps(frame, sort_keys=True, separators=(",", ":"), allow_nan=False)+"\n").encode("utf-8"))
'
