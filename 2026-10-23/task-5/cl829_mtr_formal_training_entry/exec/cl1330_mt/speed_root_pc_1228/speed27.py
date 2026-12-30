"""MTR WOMD speed adapter, PC review only. No station or data opener.

The custodian provides verified independent pins and restricted in-memory projections.
The adapter cannot grant access, discover inputs or authenticate an operator.
Only controlled callbacks in the original domain may consume a roster. Do not log it.
"""
from dataclasses import asdict, dataclass
import ast
from hashlib import sha256
import io
import json
import math
from pathlib import Path
import re
import struct
from types import ModuleType
import zipfile
import zlib
import numpy as np

POST_SHA = "527b28de253313a97affcde67e4e8575cd7d6acb9db1a188dca83164409b27af"
RUN1 = "c03926121d22c94164fa4a17975b1982fde2dbefec9bd0f6593d9dd0c54f30c9"
MADE_CODE = "43617e0aa5526aa4e2aac70c4983e4dda2680128eb083edad3904737a9491533"
CASES = ("planted", "blank", "formal")
SEEDS = (20261006, 20261007, 20261008)
ROOTS = ("/mnt/evo/thsxw/cl1346_pre06_b01/run/planted/root",
         "/mnt/evo/thsxw/cl1346_pre06_b01/run/blank/root",
         "/home/thsxw/mtr_womd_first_read_run1/root")
TRAJ, MASK = "s0_obj_trajs.npy", "s0_obj_trajs_mask.npy"

class Halt(Exception):
    """Fixed codes. Do not send the foreign exception or stack outside custody."""

def need(valid, code):
    if not valid:
        raise Halt(code)

def pin(x):
    return type(x) is str and re.fullmatch("[0-9a-f]{64}", x) is not None

def sha(data):
    return sha256(data).hexdigest()

def post_module():
    # No historical test, original reader or executable entry point is imported.
    path = Path(__file__).resolve().parents[1] / "postjoint_pc_1227" / "post27.py"
    need(path.resolve(strict=True) == path, "post-origin")
    raw = path.read_bytes()
    need(sha(raw) == POST_SHA, "post-pin")
    m = ModuleType("_pinned_post_for_speed")
    m.__file__ = str(path)
    exec(compile(raw, str(path), "exec"), m.__dict__)
    need(m.partition.__code__.co_filename == str(path) and m.SEEDS == SEEDS, "post-origin")
    return m

# The manifest is authenticated as an opaque byte sequence first. Visit structure,
# never deserialize values of fields outside windows[].{meta.window_id,file,sha256}.
_STRING = re.compile(rb'"(?:[^"\\\x00-\x1f]|\\(?:["\\/bfnrt]|u[0-9A-Fa-f]{4}))*"')
_ATOM = re.compile(rb'(?:true|false|null|-?(?:0|[1-9][0-9]*)(?:\.[0-9]+)?(?:[eE][+-]?[0-9]+)?)')
_SPACE = re.compile(rb'[ \t\n\r]*')

class _ListReader:
    def __init__(self, data):
        self.b, self.i = data, 0

    def char(self):
        self.i = _SPACE.match(self.b, self.i).end()
        return self.b[self.i:self.i+1]

    def expect(self, c):
        need(self.char() == c, "input-json")
        self.i += 1

    def string(self, selected):
        need(self.char() == b'"', "input-field")
        m = _STRING.match(self.b, self.i)
        need(m is not None, "input-json")
        self.i = m.end()
        if selected:
            return json.loads(m.group().decode("utf8"))

    def skip(self, depth=0):
        need(depth < 80, "input-json")
        c = self.char()
        if c == b'"':
            self.string(False)
        elif c in (b'[', b'{'):
            end = b']' if c == b'[' else b'}'
            self.i += 1
            if self.char() != end:
                while True:
                    if c == b'{':
                        self.string(False)
                        self.expect(b':')
                    self.skip(depth+1)
                    if self.char() != b',':
                        break
                    self.i += 1
            self.expect(end)
        else:
            m = _ATOM.match(self.b, self.i)
            need(m is not None, "input-json")
            self.i = m.end()

    def fields(self, rules):
        self.expect(b'{')
        values = {}
        seen = set()
        while True:
            key = self.string(True)
            need(key not in seen, "duplicate-field")
            seen.add(key)
            self.expect(b':')
            if key in rules:
                values[key] = rules[key]()
            else:
                self.skip()
            if self.char() != b',':
                break
            self.i += 1
        self.expect(b'}')
        need(set(values) == set(rules), "manifest-fields")
        return values

    def windows(self):
        self.expect(b'[')
        result = []
        def value():
            return self.string(True)
        while True:
            item = self.fields({"meta":lambda: self.fields({"window_id":value}),
                                "file":value, "sha256":value})
            wid = item["meta"]["window_id"]
            name = "w/" + sha(wid.encode("utf8"))[:24] + ".npz"
            need(wid and item["file"] == name and pin(item["sha256"]), "manifest-member")
            result.append((wid, name, item["sha256"]))
            if self.char() != b',':
                break
            self.i += 1
        self.expect(b']')
        return tuple(result)

def manifest(parent, raw, post):
    need(type(raw) is bytes and sha(raw) == parent.manifest, "manifest-sha")
    j = _ListReader(raw)
    rows = j.fields({"windows":j.windows})["windows"]
    need(j.char() == b'' and len(rows) == parent.n, "manifest-size")
    ids = tuple(x[0] for x in rows)
    need(len(set(ids)) == len(set(r[1] for r in rows)) == parent.n
         and post.ids_digest(ids) == parent.order, "key-order")
    return rows

class _Prefix:
    """ZIP structures only. Inflate up to each requested byte, not to the array end.
    Skip bytes before a target physically if necessary, without decoding other numbers.
    The complete NPZ has already passed the release-led hash, no separate CRC pass.
    """
    def __init__(self, data, info, limit):
        off = info.header_offset
        h = struct.unpack_from("<4s5H3I2H", data, off)
        pos = off + 30
        start = pos + h[9] + h[10]
        end = start + info.compress_size
        need(0 <= off < pos <= start < end <= limit <= len(data)
             and h[0] == b'PK\x03\x04' and h[2] == info.flag_bits
             and not (h[2] & ~0x800) and h[3] == info.compress_type
             and h[3] in (zipfile.ZIP_STORED, zipfile.ZIP_DEFLATED)
             and h[6] == info.CRC and data[pos:pos+h[9]] == info.filename.encode("ascii"),
             "zip-layout")
        need(h[7] in (info.compress_size, 0xffffffff) and
             h[8] in (info.file_size, 0xffffffff), "zip-sizes")
        self.view = memoryview(data)[start:end]
        self.size, self.at, self.used = info.file_size, 0, 0
        self.inflate = zlib.decompressobj(-15) if h[3] == zipfile.ZIP_DEFLATED else None
        need(self.inflate is not None or len(self.view) == self.size, "zip-sizes")

    def take(self, count):
        need(0 <= count <= self.size-self.at, "payload-range")
        start = self.at
        self.at += count
        if self.inflate is None:
            return self.view[start:self.at].tobytes()
        chunks = bytearray()
        while len(chunks) < count:
            z = self.inflate
            source = z.unconsumed_tail
            if not source:
                source = self.view[self.used:self.used+4096]
                self.used += len(source)
            block = z.decompress(source, count-len(chunks))
            need(source or block, "truncated")
            need(not z.eof or self.at == self.size, "truncated")
            chunks.extend(block)
        return bytes(chunks)

    def selected(self, offset, length):
        need(offset >= self.at, "payload-order")
        if self.inflate is None:
            self.at = offset
        while self.at < offset:
            self.take(min(offset-self.at, 4096))
        return self.take(length)

def _layout(z, shape, descr, width):
    head = z.take(8)
    need(head[:6] == b'\x93NUMPY' and head[6:] in (b'\x01\0',b'\x02\0',b'\x03\0'), "npy-version")
    n = int.from_bytes(z.take(2 if head[6] == 1 else 4), "little")
    need(1 <= n <= 10000, "npy-header")
    b = z.take(n)
    need(b.endswith(b'\n'), "npy-header")
    expr = ast.parse(b.decode("ascii").strip(), mode="eval")
    need(isinstance(expr.body, ast.Dict) and len(expr.body.keys) == 3, "npy-header")
    h = ast.literal_eval(expr)
    need(set(h) == {"descr","shape","fortran_order"} and h["descr"] == descr
         and h["shape"] == shape and all(type(k) is int for k in h["shape"])
         and type(h["fortran_order"]) is bool and z.at + math.prod(shape)*width == z.size,
         "npy-layout")
    return z.at, h["fortran_order"]

def _velocity(raw):
    with zipfile.ZipFile(io.BytesIO(raw)) as book:
        infos = book.infolist()
        names = [j.filename for j in infos]
        need(len(set(names)) == len(names) and all(j.orig_filename == j.filename for j in infos)
             and {MASK,TRAJ} <= set(names), "zip-names")
        offsets = sorted(j.header_offset for j in infos) + [book.start_dir]
        need(len(set(offsets)) == len(offsets) and offsets[-1] == max(offsets), "zip-offsets")
        def channel(key):
            info = book.getinfo(key)
            return _Prefix(raw, info, offsets[offsets.index(info.header_offset)+1])
        mask = channel(MASK)
        start, f = _layout(mask, (32,21), "|b1", 1)
        need(mask.selected(start+(32*20 if f else 20),1) == b'\x01', "current-invalid")
        stream = channel(TRAJ)
        start, f = _layout(stream, (32,21,39), "<f4", 4)
        def component(k):
            i = (32*20+32*21*k) if f else (20*39+k)
            return struct.unpack("<f",stream.selected(start+4*i,4))[0]
        x, y = component(35), component(36)
        need(math.isfinite(x) and math.isfinite(y), "current-nonfinite")
        return float(np.hypot(np.float64(x),np.float64(y)))

def history(row, packet):
    wid, name, digest = row
    need(type(packet) is tuple and len(packet) == 2 and packet[0] == name, "source-order")
    raw = packet[1]
    need(type(raw) is bytes and sha(raw) == digest, "member-sha")
    return _velocity(raw)


@dataclass(frozen=True)
class Parent:
    # Separately admitted release projection plus the original order and index.
    manifest: str
    order: str
    index: str
    root_binding: str
    n: int

@dataclass(frozen=True)
class Entry:
    seed: int
    exit_rc: int
    check_rc: int
    head: str
    tail: str
    acceptance: int
    judged: str
    open_count: int
    evidence: str
    f: str
    acted_name: str
    acted: str

@dataclass(frozen=True)
class Case:
    role: str
    root: str
    release: str
    parent: Parent
    administrative: str
    programs: str
    design_proof: str
    prelabel_codes: tuple
    hold_count: int
    entries: tuple

@dataclass(frozen=True)
class Checkpoint:
    role: str
    case_pin: str
    review_pin: str
    mode: str
    seeds: tuple
    status: str

def fingerprint(case):
    """Join key, never a substitute for externally authenticated case references."""
    return sha(json.dumps(asdict(case), sort_keys=True, separators=(',',':'),
                          allow_nan=False,ensure_ascii=False).encode("utf8"))

def cleared(v):
    return type(v) is int and v == 0

def _case(c,k,parent,expected):
    need(type(c) is Case and c.role == CASES[k] and c.root == ROOTS[k], "case")
    need(type(c.parent) is Parent and c.parent == parent, "scope")
    need(pin(expected) and fingerprint(c) == expected, "case-pin")
    need(pin(c.release) and pin(c.administrative) and pin(c.programs)
         and pin(c.design_proof), "case-source")
    if k < 2:
        need(c.programs == MADE_CODE and c.release != RUN1, "made")
    else:
        need(c.release == RUN1, "formal-release")
    need(cleared(c.hold_count) and type(c.prelabel_codes) is tuple and
         len(c.prelabel_codes) == 3 and all(cleared(x) for x in c.prelabel_codes), "prelabel")
    seeds = SEEDS[:1] if k < 2 else SEEDS
    need(type(c.entries) is tuple and all(type(x) is Entry for x in c.entries) and
         tuple(x.seed for x in c.entries) == seeds, "seed-list")
    for x in c.entries:
        need(type(x.seed) is int and all(cleared(i) for i in
             (x.exit_rc,x.check_rc,x.acceptance,x.open_count)) and
             x.judged == "none" and x.head == "gate passed"
             and x.tail == "F ACCEPTED, C accepted", "case-exit")
        need(pin(x.evidence) and pin(x.f) and pin(x.acted) and
             re.fullmatch(r'F_acted(?:_(?:[2-9]|[1-9][0-9]+))?',x.acted_name), "acted-pin")

def _support(post,parent,entry,raw):
    # The final F_acted buffer already admitted for the same aggregation. No F journal.
    need(type(raw) is bytes and sha(raw) == entry.acted, "acted-sha")
    h,v = post.decode(raw,entry.acted_name,entry.acted,entry.seed,("replaceable",),parent.n)
    need(h["gate"]["pass"] is True and h["index"] == parent.index and
         h["source"] == entry.f and h["order_sha256"] == parent.order, "acted-identity")
    a = v["replaceable"]
    need(np.isin(a,(0.,1.)).all(), "support-bit")
    return a.astype(bool)

class Flow:
    """One local custody chain, no CLI or file-reading callbacks bundled.
    stage() consumes only a previously admitted case. An exception retires this instance.
    The custodian must control cross-process exclusivity and authenticate BOTH references.
    """
    def __init__(self,parent,case_pins):
        need(type(parent) is Parent and type(parent.n) is int and 0 < parent.n <= 32768
             and all(pin(x) for x in (parent.manifest,parent.index,parent.order,parent.root_binding)),
             "parent")
        need(type(case_pins) is tuple and len(case_pins)==3 and
             all(pin(x) for x in case_pins) and len(set(case_pins))==3,"case-pins")
        self.parent, self.pins = parent, case_pins
        self.post = post_module()
        self.done = ()
        self.releases = ()
        self.admin_ids = ()
        self.shared = None
        self.closed = False

    def stage(self, case, source, acted, review, confirm):
        """source() supplies (INPUT bytes, iterator of packets) for the first stage only.
        acted(entry) supplies the same immutable final bytes kept by the approved host.
        review(post, roster, mode, seeds, case_pin) runs IN DOMAIN; returns no table.
        confirm(checkpoint) must independently authenticate the review, including scope.
        """
        need(not self.closed, "retired")
        self.closed = True
        k = len(self.done)
        try:
            need(k < 3 and tuple(z.role for z in self.done) == CASES[:k], "sequence")
            _case(case,k,self.parent,self.pins[k])
            need(case.release not in self.releases and case.administrative not in self.admin_ids,
                 "reuse")
            if k == 0:
                need(callable(source), "source-absent")
            else:
                need(source is None, "source-repeat")
            # No formal input callback is invoked until both independent reviews passed.
            support = None
            for e in case.entries:
                now = _support(self.post,self.parent,e,acted(e))
                need(support is None or np.array_equal(support,now), "support-mismatch")
                support = now
            if k == 0:
                raw, packets = source()
                rows = manifest(self.parent,raw,self.post)
                keys = tuple(w for w,_,_ in rows)
                # Never advance a source beyond its authorized count.
                it = iter(packets)
                v = np.array([history(row,next(it)) for row in rows],dtype=np.float64)
                folds = np.array([int(sha(("womd-fold-v1|"+w).encode("utf8")),16)%5
                                  for w in keys],dtype=np.int64)
                # Store only immutable vectors within this instance, not the source buffers.
                self.shared = (keys, folds.tobytes(), support.tobytes(), v.tobytes())
                del raw, packets, rows, it, v, folds
            keys, ff, oo, vv = self.shared
            f, own, v = np.frombuffer(ff,dtype=np.int64), np.frombuffer(oo,dtype=bool), np.frombuffer(vv,dtype=np.float64)
            need(np.array_equal(support,own),"support-mismatch")
            roster = self.post.Roster(keys,self.parent.order,self.parent.index,f,own,keys,v)
            self.post.partition(roster)
            mode,seeds = ("pre06",SEEDS[:1]) if k < 2 else ("three",SEEDS)
            z = review(self.post,roster,mode,seeds,self.pins[k])
            need(type(z) is Checkpoint and z.role == CASES[k] and z.status == "passed"
                 and z.case_pin == self.pins[k] and z.mode == mode and z.seeds == seeds
                 and pin(z.review_pin) and all(y.review_pin != z.review_pin for y in self.done),
                 "review")
            need(confirm(z) is True,"unconfirmed")
            self.done += (z,)
            self.releases += (case.release,)
            self.admin_ids += (case.administrative,)
            self.closed = k == 2
            if self.closed:
                self.shared = None
            return "accepted"
        except Halt:
            self.shared = None
            raise
        except Exception:
            self.shared = None
            raise Halt("unclassified") from None
