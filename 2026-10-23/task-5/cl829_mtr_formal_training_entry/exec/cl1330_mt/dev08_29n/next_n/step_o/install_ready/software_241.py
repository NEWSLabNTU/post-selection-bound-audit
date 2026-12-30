"""08 software-only installation candidate. Sent as source on stdin via bash -s.
No access to inputs, no imports from the delivered software, no replacement.
"""
import base64
import hashlib
import io
import json
import os
import pwd
import resource
import socket
import stat
import sys
import zipfile

HOST = "newslab-server-241"
USER = "thsxw"
HOME = "/home/thsxw"
PARENT = "cl829_mtr_scoring"
NEW = "dev08_29o_software_01"
ARCHIVE = "ebd0c30200e1f627bf018c07ab2c788bc11ff478a1827edc29462ce59f748116"
EXPECTED = {
    "access_io.py": "62e7a10f5daa43ded0f161656526858ba1684921d331f3bf1814a712ae00112e",
    "boundary08.py": "7547714bda514aeec5b6dbb277b37490e1dd44648a5dbab1da017872ecebb902",
    "cl807_forward.py": "2bcc7ed73f4bfa4d6159f85c401b1c73db6e2b42607bf84df89f4ede2ca51d5d",
    "dev08_entry.py": "971fe9e6642c56357f21eec4f7c29820e54ff7f4fedbd5fb4303d2d9b4411a6c",
    "f3_inputs.py": "efc0049c918068dd12a9adffbb21aa0fcb84c2b40244fcfa9cb7d9a3cfa27998",
    "joint08.py": "030925d0c152af0228f4033eac71678ee9f096ad08694cb7bdd315aad9705850",
    "mtr_binding.py": "af875d0eab5f22258b2bd0a464eaabccd47ca4a0cceda302dcd2d63ba3231447",
    "order_gate.py": "1af2c709543e5be5ecece7b2150b4760c333a2f9ef3eee6ab8f5937a6dad21ed",
    "packing_gate.py": "9119af799c85100e1df7f6c95dbbefdf98fdfa5f6047986f6a6c51cceda10b45",
    "preconditions.py": "f16d687fd0378a01af7ecd1a05c3771ae61d24a577c00804f694209c058f0d60",
    "scoring_entries.py": "8358608423e3acfeaaadfcb3f33a6c44dc80c481300e9770d7cb2d44d1a5ceca",
    "wfledger/__init__.py": "1f9523a29713d72c57c91355d1159d03ef577a22f7d5c60e8f1768f27ad50782",
    "wfledger/history.py": "14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f",
    "wfledger/ledger.py": "feea10688b83e40c69594fbe72fe0cd0e971ec6a7f9b7fbd365be47f0a265567",
    "wfledger/packing.py": "6be592d34b77bff88a830bab083bd6aec306feef8326541aceba4dbe92c58457",
    "wfledger/storage.py": "3cc9ddaa5fa62276485ecfc46a34a9a0ccd09a6d286f7eeaa362cfa7a91e2c65"
}
D = os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW
R = os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK
W = os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW
REFUSE = 71


def need(test):
    if not test:
        raise ValueError("contact stopped")


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def stamp(versions):
    return sha(json.dumps(versions, sort_keys=True, separators=(",", ":")).encode("ascii"))


def preflight():
    need(sys.platform == "linux" and sys.version_info[:2] >= (3, 8))
    need(sys.flags.isolated and sys.flags.no_site and sys.dont_write_bytecode)
    need(socket.gethostname().split(".")[0] == HOST and os.getuid() == os.geteuid() != 0)
    p = pwd.getpwuid(os.getuid())
    need((p.pw_name, p.pw_dir) == (USER, HOME))
    need(os.environ.get("CUDA_VISIBLE_DEVICES") == "" and resource.getrlimit(resource.RLIMIT_CORE)[0] == 0)
    need(os.path.realpath(HOME) == HOME)
    need(os.umask(0o077) == 0o077)


def directory(fd, fresh=False):
    st = os.fstat(fd)
    need(stat.S_ISDIR(st.st_mode) and st.st_uid == os.getuid())
    need(stat.S_IMODE(st.st_mode) == 0o700 if fresh else not st.st_mode & 0o022)


def same(fd, parent, name):
    a = os.fstat(fd)
    b = os.stat(name, dir_fd=parent, follow_symlinks=False)
    need((a.st_dev, a.st_ino) == (b.st_dev, b.st_ino))


def unpack(frame):
    raw = base64.b64decode(frame, validate=True)
    need(sha(raw) == ARCHIVE and len(EXPECTED) == 16)
    result = {}
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        need(sorted(z.namelist()) == sorted(EXPECTED))
        for name, digest in EXPECTED.items():
            data = z.read(name)
            need(sha(data) == digest)
            result[name] = data
    return result


def separate(path, top, sub):
    if "/" in path:
        folder, leaf = path.split("/")
        need(folder == "wfledger")
        return sub, leaf
    return top, path


def regular(fd, size):
    st = os.fstat(fd)
    need(stat.S_ISREG(st.st_mode) and stat.S_IMODE(st.st_mode) == 0o600)
    need(st.st_nlink == 1 and st.st_uid == os.getuid() and st.st_size == size)


def save(parent, name, raw):
    fd = os.open(name, W, 0o600, dir_fd=parent)
    try:
        view = memoryview(raw)
        while view:
            sent = os.write(fd, view)
            need(sent > 0)
            view = view[sent:]
        os.fsync(fd)
        regular(fd, len(raw))
        same(fd, parent, name)
    finally:
        os.close(fd)


def readback(parent, name, size):
    fd = os.open(name, R, dir_fd=parent)
    try:
        regular(fd, size)
        data = bytearray()
        while len(data) <= size:
            piece = os.read(fd, min(65536, size + 1 - len(data)))
            if not piece:
                break
            data.extend(piece)
        need(len(data) == size)
        same(fd, parent, name)
        return sha(data)
    finally:
        os.close(fd)


def deploy(frame):
    global REFUSE
    REFUSE = 71
    preflight()
    REFUSE = 72
    data = unpack(frame)
    REFUSE = 73
    home = os.open(HOME, D)
    directory(home)
    parent = os.open(PARENT, D, dir_fd=home)
    directory(parent)
    fs = os.fstatvfs(parent)
    block = fs.f_frsize or fs.f_bsize
    need(block > 0)
    needed = 2 + sum((len(buf) + block - 1) // block for buf in data.values())
    need(fs.f_bavail >= needed and (not fs.f_files or fs.f_favail >= len(data) + 2))
    REFUSE = 74
    os.mkdir(NEW, 0o700, dir_fd=parent)
    root = os.open(NEW, D, dir_fd=parent)
    directory(root, True)
    os.mkdir("wfledger", 0o700, dir_fd=root)
    sub = os.open("wfledger", D, dir_fd=root)
    directory(sub, True)
    REFUSE = 75
    for path, buf in data.items():
        folder, name = separate(path, root, sub)
        save(folder, name, buf)
    for fd in (sub, root, parent):
        os.fsync(fd)
    REFUSE = 76
    actual = {}
    for path, buf in data.items():
        folder, name = separate(path, root, sub)
        actual[path] = readback(folder, name, len(buf))
    need(actual == EXPECTED)
    need(set(os.listdir(root)) == {"wfledger"} | {p for p in EXPECTED if "/" not in p})
    need(set(os.listdir(sub)) == {p.split("/")[1] for p in EXPECTED if "/" in p})
    for fd, parent_fd, name in ((sub, root, "wfledger"), (root, parent, NEW), (parent, home, PARENT)):
        directory(fd, fd != parent)
        same(fd, parent_fd, name)
    same(home, None, HOME)
    for fd in (sub, root, parent, home):
        os.close(fd)
    return "SOFTWARE08 VERIFIED %d %s %s" % (len(actual), ARCHIVE, stamp(actual))


def main(frame):
    try:
        line = deploy(frame)
    except Exception:
        print("SOFTWARE08 STOP %d" % REFUSE, file=sys.stderr)
        return REFUSE
    print(line, flush=True)
    return 0
