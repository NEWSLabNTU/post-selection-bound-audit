"""Linux-only, serial byte extraction for the locked nuPlan v2 allowlist.

No DB API, dataset conversion, GPU library, network, sudo or process signalling.
Production CLI is fixed to the approved task root and pinned registration inputs.
"""
import argparse
import collections
import csv
import ctypes
import errno
import fcntl
import hashlib
import io
import json
import os
from pathlib import PurePosixPath
import re
import signal
import stat
import struct
import sys
import threading
import time
import zipfile
import zlib
from datetime import datetime, timezone, timedelta

VERSION = "1.3.0"
TASK_ROOT = "/mnt/disk1/thsxw/unitraj_av2_v1"
TARGET = "data/extracted/nuplan_v1.1_split_v2"
AUDIT = "data/extracted/nuplan_v1.1_split_v2_manifest"
SOURCES = "data/raw/nuplan/zips"
RESERVE = 4_000_000_000_000
BUFFER = 8 * 1024 * 1024
ORDER = ["train_boston", "train_pittsburgh", "train_singapore", "test"] + [
    "train_vegas_" + str(n) for n in range(1, 7)] + ["val"]
ALLOW_HEADER = ["split", "vehicle_day", "recording_id", "archive", "member_path",
                "uncompressed_db_bytes", "compressed_member_bytes"]
RID = r"\d{4}\.\d{2}\.\d{2}\.\d{2}\.\d{2}\.\d{2}_veh-[A-Za-z0-9-]+"
MEMBER_RE = re.compile(r"^(" + RID + r")_(\d+)_(\d+)\.db$")
RUN_RE = re.compile(r"^\d{8}T\d{6}\+0800_[0-9a-f]{8}$")
PINS = {
    "inputs/split_registration_v2/split_registration_v2.json":
        "3ae01ecfb11cc4bff439a86367d124633ac92f5b93203f2fc6ca9c51b9ee503b",
    "inputs/split_registration_v2/splits/train_development_full_db_extraction_allowlist.csv":
        "88f62b030f7063cd8e61f05fe3235ac1eb98198f6a82f3596d1968d602945db6",
    "inputs/extraction_spec/EXPECTED_ARCHIVES_V1.csv":
        "0887c9686cbdde6ca2072e8c91cb1ae1cd8f6fa68d09a1c59703a0a66dfbe8eb",
    "inputs/extraction_spec/EXPECTED_ALLOWLIST_SUMMARY_V1.csv":
        "3e9dd79fc936dbb02c2ed6fcfda365c90639de79508b81cbafc7938592b577fa",
}
NOFOLLOW = os.O_NOFOLLOW
DIRECTORY = os.O_DIRECTORY
CLOEXEC = os.O_CLOEXEC


class Stop(Exception):
    pass


def require(condition, message):
    if not condition:
        raise Stop(message)


def now():
    return datetime.now(timezone(timedelta(hours=8))).isoformat()


def relative_parts(value):
    require(isinstance(value, str) and value and not value.startswith("/"), "PATH_NOT_RELATIVE")
    require("\\" not in value and ":" not in value and
            not any(ord(ch) < 32 or ord(ch) == 127 for ch in value), "PATH_INVALID_CHARACTER")
    parts = value.split("/")
    require(all(p not in ("", ".", "..") for p in parts), "PATH_INVALID_COMPONENT")
    require(len(parts) <= 32, "PATH_TOO_DEEP")
    return parts


def identity(st):
    return {"dev": st.st_dev, "ino": st.st_ino, "size": st.st_size,
            "mtime_ns": st.st_mtime_ns, "ctime_ns": st.st_ctime_ns,
            "uid": st.st_uid, "nlink": st.st_nlink}


class Tree:
    """Keep an open directory fd; every descendant is opened without following links."""
    def __init__(self, absolute):
        absolute = os.fspath(absolute)
        require(absolute.startswith("/") and os.path.normpath(absolute) == absolute,
                "ROOT_NOT_CANONICAL_ABSOLUTE")
        fd = os.open("/", os.O_RDONLY | DIRECTORY | CLOEXEC)
        try:
            for part in absolute.split("/")[1:]:
                next_fd = os.open(part, os.O_RDONLY | DIRECTORY | NOFOLLOW | CLOEXEC, dir_fd=fd)
                os.close(fd)
                fd = next_fd
        except BaseException:
            os.close(fd)
            raise
        if os.fstat(fd).st_uid != os.geteuid():
            os.close(fd)
            raise Stop("FOREIGN_ROOT_OWNER")
        self.fd, self.path = fd, absolute
        self.dev = os.fstat(fd).st_dev

    def close(self):
        if self.fd is not None:
            os.close(self.fd)
            self.fd = None

    def parent(self, rel, create=False):
        parts = relative_parts(rel)
        fd = os.dup(self.fd)
        try:
            for part in parts[:-1]:
                if create:
                    try:
                        os.mkdir(part, 0o700, dir_fd=fd)
                        os.fsync(fd)
                    except FileExistsError:
                        pass
                next_fd = os.open(part, os.O_RDONLY | DIRECTORY | NOFOLLOW | CLOEXEC, dir_fd=fd)
                require(os.fstat(next_fd).st_dev == self.dev, "CROSS_DEVICE_DIRECTORY")
                require(os.fstat(next_fd).st_uid == os.geteuid(), "FOREIGN_DIRECTORY_OWNER")
                os.close(fd)
                fd = next_fd
            return fd, parts[-1]
        except BaseException:
            os.close(fd)
            raise

    def mkdir(self, rel):
        pfd, name = self.parent(rel, create=True)
        try:
            try:
                os.mkdir(name, 0o700, dir_fd=pfd)
                os.fsync(pfd)
            except FileExistsError:
                pass
            fd = os.open(name, os.O_RDONLY | DIRECTORY | NOFOLLOW | CLOEXEC, dir_fd=pfd)
            require(os.fstat(fd).st_dev == self.dev, "CROSS_DEVICE_DIRECTORY")
            require(os.fstat(fd).st_uid == os.geteuid(), "FOREIGN_DIRECTORY_OWNER")
            os.close(fd)
        finally:
            os.close(pfd)

    def open(self, rel, flags=os.O_RDONLY, mode=0o600, create_parents=False,
             single_link=True):
        pfd, name = self.parent(rel, create=create_parents)
        try:
            fd = os.open(name, flags | NOFOLLOW | CLOEXEC, mode, dir_fd=pfd)
        finally:
            os.close(pfd)
        try:
            st = os.fstat(fd)
            require(stat.S_ISREG(st.st_mode), "NOT_REGULAR_FILE:" + rel)
            require(st.st_dev == self.dev, "CROSS_DEVICE_FILE:" + rel)
            require(st.st_uid == os.geteuid(), "FOREIGN_OWNER:" + rel)
            require(not single_link or st.st_nlink == 1, "HARDLINK_REFUSED:" + rel)
        except BaseException:
            os.close(fd)
            raise
        return os.fdopen(fd, "r+b" if flags & os.O_RDWR else ("wb" if flags & os.O_WRONLY else "rb"))

    def stat(self, rel):
        pfd, name = self.parent(rel)
        try:
            return os.stat(name, dir_fd=pfd, follow_symlinks=False)
        finally:
            os.close(pfd)

    def exists(self, rel):
        try:
            self.stat(rel)
            return True
        except FileNotFoundError:
            return False

    def write_new(self, rel, value):
        with self.open(rel, os.O_WRONLY | os.O_CREAT | os.O_EXCL,
                       create_parents=True) as out:
            out.write(value)
            out.flush()
            os.fsync(out.fileno())

    def read_small(self, rel, maximum=32 * 1024 * 1024):
        with self.open(rel) as handle:
            require(os.fstat(handle.fileno()).st_size <= maximum, "SMALL_FILE_TOO_LARGE:" + rel)
            return handle.read()

    def list_files(self, rel):
        """Reject links/special files, including empty symlink directories."""
        pfd, name = self.parent(rel)
        try:
            fd = os.open(name, os.O_RDONLY | DIRECTORY | NOFOLLOW | CLOEXEC, dir_fd=pfd)
        finally:
            os.close(pfd)
        result = {}
        def walk(dfd, prefix, depth):
            require(depth <= 32, "DIRECTORY_TOO_DEEP")
            for entry in sorted(os.scandir(dfd), key=lambda e: e.name.encode("utf-8")):
                st = entry.stat(follow_symlinks=False)
                require(st.st_dev == self.dev, "CROSS_DEVICE_INVENTORY")
                require(not stat.S_ISLNK(st.st_mode), "SYMLINK_INVENTORY:" + prefix + entry.name)
                if stat.S_ISDIR(st.st_mode):
                    require(st.st_uid == os.geteuid(), "FOREIGN_DIRECTORY_INVENTORY")
                    sub = os.open(entry.name, os.O_RDONLY | DIRECTORY | NOFOLLOW | CLOEXEC, dir_fd=dfd)
                    try:
                        walk(sub, prefix + entry.name + "/", depth + 1)
                    finally:
                        os.close(sub)
                else:
                    require(stat.S_ISREG(st.st_mode) and st.st_nlink == 1 and
                            st.st_uid == os.geteuid(), "UNSAFE_INVENTORY:" + prefix + entry.name)
                    result[prefix + entry.name] = identity(st)
        try:
            walk(fd, "", 0)
        finally:
            os.close(fd)
        return result

    def publish(self, source, destination):
        """Linux renameat2 NOREPLACE; never fall back to overwriting rename."""
        sfd, sn = self.parent(source)
        dfd, dn = self.parent(destination, create=True)
        try:
            libc = ctypes.CDLL(None, use_errno=True)
            function = getattr(libc, "renameat2", None)
            require(function is not None, "RENAME_NOREPLACE_NOT_AVAILABLE")
            function.argtypes = [ctypes.c_int, ctypes.c_char_p, ctypes.c_int, ctypes.c_char_p, ctypes.c_uint]
            function.restype = ctypes.c_int
            if function(sfd, os.fsencode(sn), dfd, os.fsencode(dn), 1) != 0:
                err = ctypes.get_errno()
                raise OSError(err, os.strerror(err), destination)
            os.fsync(dfd)
            if source.rsplit("/", 1)[0] != destination.rsplit("/", 1)[0]:
                os.fsync(sfd)
        finally:
            os.close(sfd)
            os.close(dfd)


def sha_small(data):
    return hashlib.sha256(data).hexdigest()


def process_identity(pid=None):
    pid = os.getpid() if pid is None else int(pid)
    proc = "/proc/" + str(pid)
    raw = open(proc + "/stat", encoding="utf-8").read()
    rest = raw[raw.rfind(")") + 2:].split()
    return {"pid": pid, "uid": os.stat(proc).st_uid, "start_ticks": int(rest[19]),
            "boot_id": open("/proc/sys/kernel/random/boot_id", encoding="ascii").read().strip()}


def same_process_active(record):
    try:
        # A recycled PID owned by someone else is not this task's old process.
        # Read ownership only; do not inspect that process's stat/arguments.
        if os.stat("/proc/" + str(record["pid"])).st_uid != record["uid"]:
            return False
        return process_identity(record["pid"]) == record
    except (FileNotFoundError, ProcessLookupError):
        return False


class Lock:
    def __init__(self, tree, rel):
        self.tree, self.rel, self.handle = tree, rel, None

    def acquire(self):
        self.handle = self.tree.open(self.rel, os.O_RDWR | os.O_CREAT, create_parents=True)
        try:
            fcntl.flock(self.handle.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            self.handle.close()
            self.handle = None
            raise Stop("ACTIVE_TARGET_LOCK")
        return self

    def close(self):
        if self.handle:
            fcntl.flock(self.handle.fileno(), fcntl.LOCK_UN)
            self.handle.close()
            self.handle = None


def whole_host_snapshot():
    with open("/proc/stat", encoding="ascii") as h:
        cpu = [int(v) for v in h.readline().split()[1:9]]
    require(len(cpu) == 8, "CPU_COUNTERS_UNAVAILABLE")
    disks, net = {}, {}
    with open("/proc/diskstats", encoding="ascii") as h:
        for line in h:
            fields = line.split()
            if len(fields) >= 14:
                disks[fields[2]] = [int(v) for v in fields[3:]]
    with open("/proc/net/dev", encoding="ascii") as h:
        for line in h:
            if ":" in line:
                name, values = line.split(":", 1)
                values = [int(v) for v in values.split()]
                net[name.strip()] = {"rx_bytes": values[0], "tx_bytes": values[8]}
    return {"time": now(), "monotonic": time.monotonic(), "cpu_total": sum(cpu),
            "cpu_iowait": cpu[4], "disks": disks, "net": net}


class Guard:
    def __init__(self, tree, stop_rel, reserve, baseline_iowait, log,
                 interval=60.0, snapshot=whole_host_snapshot, free=None, clock=time.monotonic):
        self.tree, self.stop_rel = tree, stop_rel
        self.reserve, self.baseline = reserve, baseline_iowait
        self.log, self.interval, self.snapshot = log, interval, snapshot
        self.free = free or (lambda: os.fstatvfs(tree.fd).f_bavail * os.fstatvfs(tree.fd).f_frsize)
        self.clock, self.previous = clock, snapshot()
        self.last, self.high = clock(), 0
        self.remaining, self.current_written = 0, 0
        self.minimum_free, self.interrupted = None, False
        self.mutex, self.monitor_error = threading.RLock(), None

    def check(self, force=False):
        with self.mutex:
            if self.monitor_error:
                raise Stop(self.monitor_error)
            return self._check(force)

    def _check(self, force=False):
        if self.interrupted:
            raise Stop("OWN_PROCESS_SIGNAL_RECEIVED")
        if self.tree.exists(self.stop_rel):
            raise Stop("EXPLICIT_TASK_STOP_REQUEST")
        if not force and self.clock() - self.last < self.interval:
            return
        first_sample = self.minimum_free is None
        free = int(self.free())
        self.minimum_free = free if self.minimum_free is None else min(self.minimum_free, free)
        needed = self.reserve + max(0, self.remaining - self.current_written)
        require(free >= needed, "DISK_THRESHOLD:free=%d needed=%d" % (free, needed))
        if not first_sample and self.clock() - self.last < self.interval:
            self.log({"event": "space_check", "free_bytes": free, "needed_bytes": needed})
            return
        current = self.snapshot()
        total = current["cpu_total"] - self.previous["cpu_total"]
        wa = current["cpu_iowait"] - self.previous["cpu_iowait"]
        elapsed = current["monotonic"] - self.previous["monotonic"]
        iowait = None
        interval_detail = None
        if elapsed >= self.interval:
            require(total > 0 and 0 <= wa <= total, "INVALID_CPU_INTERVAL")
            iowait = 100.0 * wa / total
            self.high = self.high + 1 if iowait - self.baseline > 10.0 else 0
            net_delta, disk_delta = {}, {}
            for name, value in current.get("net", {}).items():
                old = self.previous.get("net", {}).get(name)
                if old and value["rx_bytes"] >= old["rx_bytes"] and value["tx_bytes"] >= old["tx_bytes"]:
                    net_delta[name] = {"rx_bytes_per_second": (value["rx_bytes"]-old["rx_bytes"])/elapsed,
                                       "tx_bytes_per_second": (value["tx_bytes"]-old["tx_bytes"])/elapsed}
            for name, value in current.get("disks", {}).items():
                old = self.previous.get("disks", {}).get(name)
                if old and len(value) >= 7 and value[2] >= old[2] and value[6] >= old[6]:
                    disk_delta[name] = {"read_bytes_per_second": (value[2]-old[2])*512/elapsed,
                                        "write_bytes_per_second": (value[6]-old[6])*512/elapsed}
            interval_detail = {"seconds": elapsed, "cpu_total_delta": total, "cpu_iowait_delta": wa,
                               "from_monotonic": self.previous["monotonic"],
                               "to_monotonic": current["monotonic"],
                               "network": net_delta, "disk_devices_not_summed": disk_delta}
        self.previous = current
        self.log({"event": "resource_sample", "free_bytes": free, "needed_bytes": needed,
                  "iowait_pct": iowait, "baseline_pct": self.baseline,
                  "consecutive_high": self.high, "interval": interval_detail, "sample": current})
        self.last = self.clock()
        require(self.high < 3, "IOWAIT_THRESHOLD_THREE_INTERVALS")

    def interrupted_by_signal(self, _signum, _frame):
        self.interrupted = True


def csv_rows(data, expected_header=None):
    reader = csv.DictReader(io.StringIO(data.decode("utf-8-sig")))
    if expected_header is not None:
        require(reader.fieldnames == expected_header, "CSV_HEADER_MISMATCH")
    rows = list(reader)
    require(all(None not in r and all(v is not None for v in r.values()) for r in rows),
            "MALFORMED_CSV")
    return rows


def integer(row, key):
    value = row[key]
    require(value.isdigit(), "NONNEGATIVE_INTEGER_REQUIRED:" + key)
    return int(value)


def validate_registration(allowlist, recording_sets, archive_rows, summaries, production=True):
    expected = {}
    for key in ["train_pool_v2", "development_v2_full"]:
        for row in recording_sets[key]:
            require(row["split"] == key, "RECORDING_SPLIT_MISMATCH")
            rid = row["recording_id"]
            require(re.fullmatch(RID, rid) is not None, "RECORDING_ID_INVALID")
            require(rid not in expected, "DUPLICATE_RECORDING")
            require(row["vehicle_day"] == rid[:10] + "_veh-" + rid.split("_veh-", 1)[1],
                    "RECORDING_DAY_INVALID")
            expected[rid] = row
    day_sets = {key: {r["vehicle_day"] for r in value} for key, value in recording_sets.items()}
    primary = ["train_pool_v2", "development_v2_full", "confirmation", "sealed20"]
    for i, a in enumerate(primary):
        for b in primary[i + 1:]:
            require(not day_sets[a] & day_sets[b], "VEHICLE_DAY_OVERLAP")
    require({r["recording_id"] for r in recording_sets["development_v2_matched"]} <=
            {r["recording_id"] for r in recording_sets["development_v2_full"]}, "MATCHED_NOT_SUBSET")
    archives = {}
    for row in archive_rows:
        name = row["archive"]
        require(name not in archives and name in ORDER, "ARCHIVE_SET_INVALID")
        relative_parts(row["zip_filename"])
        require("/" not in row["zip_filename"] and row["zip_filename"].endswith(".zip"),
                "ZIP_FILENAME_INVALID")
        require(re.fullmatch(r"[0-9a-f]{64}", row["expected_sha256"]) is not None, "SHA_INVALID")
        integer(row, "expected_bytes")
        archives[name] = row
    require(len({r["zip_filename"] for r in archive_rows}) == len(archives), "DUPLICATE_ZIP_NAME")
    grouped, members = collections.defaultdict(list), {}
    for row in allowlist:
        parts = relative_parts(row["member_path"])
        require(len(parts) == 4 and parts[:2] == ["data", "cache"] and parts[2] == row["archive"],
                "MEMBER_PREFIX_INVALID")
        match = MEMBER_RE.fullmatch(parts[3])
        require(match is not None and match.group(1) == row["recording_id"], "MEMBER_RECORDING_INVALID")
        require(row["member_path"] not in members, "DUPLICATE_ALLOWLIST_MEMBER")
        require(row["recording_id"] in expected, "UNREGISTERED_RECORDING")
        rec = expected[row["recording_id"]]
        require(all(row[k] == rec[k] for k in ["split", "vehicle_day", "archive"]),
                "MEMBER_REGISTRATION_MISMATCH")
        require(row["archive"] in archives, "UNKNOWN_ARCHIVE")
        require(integer(row, "uncompressed_db_bytes") > 0 and
                integer(row, "compressed_member_bytes") >= 0, "MEMBER_SIZE_INVALID")
        members[row["member_path"]] = row
        grouped[row["recording_id"]].append(row)
    require(set(grouped) == set(expected), "RECORDING_UNION_MISMATCH")
    for rid, rec in expected.items():
        items = grouped[rid]
        require(len(items) == int(rec["db_shards"]), "RECORDING_MEMBER_COUNT")
        for key in ["uncompressed_db_bytes", "compressed_member_bytes"]:
            require(sum(int(r[key]) for r in items) == int(rec[key]), "RECORDING_BYTES_MISMATCH")
    summary_map = {r["archive"]: r for r in summaries}
    require(len(summary_map) == len(summaries) and set(summary_map) == set(archives) | {"TOTAL"},
            "SUMMARY_ARCHIVE_SET")
    for name in list(archives) + ["TOTAL"]:
        items = allowlist if name == "TOTAL" else [r for r in allowlist if r["archive"] == name]
        values = {"expected_members": len(items),
                  "expected_recordings": len({r["recording_id"] for r in items}),
                  "expected_vehicle_days": len({r["vehicle_day"] for r in items}),
                  "expected_uncompressed_bytes": sum(int(r["uncompressed_db_bytes"]) for r in items),
                  "expected_compressed_bytes": sum(int(r["compressed_member_bytes"]) for r in items)}
        require(all(integer(summary_map[name], k) == v for k, v in values.items()), "ARCHIVE_SUMMARY_MISMATCH")
    if production:
        require(set(archives) == set(ORDER), "ALL_ELEVEN_ARCHIVES_REQUIRED")
        require(len(members) == 6887 and len(expected) == 710 and
                len(day_sets["train_pool_v2"] | day_sets["development_v2_full"]) == 179,
                "PRODUCTION_COUNTS_MISMATCH")
        require(sum(int(r["uncompressed_db_bytes"]) for r in allowlist) == 784557981696 and
                sum(int(r["compressed_member_bytes"]) for r in allowlist) == 466668421030,
                "PRODUCTION_BYTES_MISMATCH")
    return members, archives


def zip_type(info):
    mode = (info.external_attr >> 16) & 0xffff
    kind = stat.S_IFMT(mode)
    require(not info.is_dir() and not (info.external_attr & 0x10), "ZIP_DIRECTORY_REFUSED")
    require(not (info.flag_bits & 1), "ENCRYPTED_MEMBER_REFUSED")
    require(info.compress_type in (zipfile.ZIP_STORED, zipfile.ZIP_DEFLATED), "ZIP_COMPRESSION_REFUSED")
    require(kind not in (stat.S_IFLNK, stat.S_IFCHR, stat.S_IFBLK, stat.S_IFIFO, stat.S_IFSOCK),
            "ZIP_SPECIAL_MEMBER_REFUSED")
    if info.create_system == 3:
        require(kind == stat.S_IFREG, "ZIP_UNIX_FILE_TYPE_UNSPECIFIED")
        return "UNIX_REGULAR"
    require(info.create_system == 0 and kind in (0, stat.S_IFREG), "ZIP_CREATOR_OR_TYPE_UNSUPPORTED")
    return "DOS_REGULAR"


def verify_bundle(tree, manifest_sha, require_code_location=True):
    raw = tree.read_small("portable_input_manifest.json")
    require(sha_small(raw) == manifest_sha, "PORTABLE_MANIFEST_HASH_MISMATCH")
    manifest = json.loads(raw)
    require(manifest.get("version") == "1.3", "PORTABLE_MANIFEST_VERSION")
    entries = {}
    for item in manifest["files"]:
        rel = item["remote_relative_path"]
        parts = relative_parts(rel)
        require(parts[0] == "inputs" and len(parts) >= 3, "BUNDLE_PATH_OUTSIDE_INPUTS")
        require(rel not in entries, "BUNDLE_DUPLICATE_PATH")
        content = tree.read_small(rel)
        require(len(content) == item["bytes"] and sha_small(content) == item["sha256"], "BUNDLE_FILE_HASH")
        entries[rel] = item
    require(set(tree.list_files("inputs")) == {p[len("inputs/"):] for p in entries},
            "BUNDLE_EXTRA_OR_MISSING_FILE")
    for rel, digest in PINS.items():
        require(rel in entries and entries[rel]["sha256"] == digest, "IMMUTABLE_INPUT_PIN:" + rel)
    current = os.path.abspath(__file__)
    expected_code = tree.path + "/inputs/code/extraction_runner.py"
    require(not require_code_location or current == expected_code, "RUNNER_NOT_FROM_VERIFIED_INPUT_TREE")
    require("inputs/code/extraction_runner.py" in entries and
            sha_small(open(current, "rb").read()) == entries["inputs/code/extraction_runner.py"]["sha256"],
            "RUNNER_HASH_MISMATCH")
    return manifest


def require_low_priority():
    require(os.getpriority(os.PRIO_PROCESS, 0) == 19, "NICE_19_REQUIRED")
    # Linux ioprio_get(IOPRIO_WHO_PROCESS, 0), supported x86_64 target.
    require(os.uname().machine == "x86_64", "UNSUPPORTED_IOPRIO_ABI")
    libc = ctypes.CDLL(None, use_errno=True)
    value = libc.syscall(252, 1, 0)
    require(value >= 0 and (value >> 13) == 3, "IONICE_IDLE_CLASS_REQUIRED")


class Runner:
    def __init__(self, root, run_id, members, archives, baseline, reserve=RESERVE,
                 buffer=BUFFER, guard_factory=Guard, hook=None, resume=None,
                 production=True, bundle_sha=None):
        require(RUN_RE.fullmatch(run_id) is not None, "RUN_ID_INVALID")
        require(0 < buffer <= BUFFER, "BUFFER_INVALID")
        if production:
            require(os.fspath(root) == TASK_ROOT and os.geteuid() != 0, "PRODUCTION_ROOT_OR_UID")
        self.tree = Tree(root)
        self.run_id, self.run = run_id, AUDIT + "/runs/" + run_id
        self.members, self.archives = members, archives
        self.baseline, self.reserve, self.buffer = baseline, reserve, buffer
        self.guard_factory, self.hook = guard_factory, hook or (lambda *_: None)
        self.resume, self.production, self.bundle_sha = resume or {}, production, bundle_sha
        self.events, self.results = None, {}
        self.source_meta, self.central, self.parts = {}, {}, {}
        self.lock, self.guard = None, None
        self.writing_started, self.read_sha, self.read_crc, self.written = False, 0, 0, 0
        self.started = time.monotonic()
        self.phase_started, self.phase_elapsed = self.started, {}
        self.state = "NOT_STARTED_GATE_FAILED"
        self.error, self.phase = None, "INITIAL"
        self.old_handlers = {}
        self.event_mutex = threading.Lock()
        self.monitor_done, self.monitor = threading.Event(), None

    def event(self, value):
        value = dict(value, time=now())
        with self.event_mutex:
            self.events.write((json.dumps(value, ensure_ascii=False, sort_keys=True) + "\n").encode("utf-8"))
            self.events.flush()
            os.fsync(self.events.fileno())

    def start_monitor(self):
        def watch():
            while not self.monitor_done.wait(min(1.0, self.guard.interval / 2)):
                try:
                    self.guard.check()
                except Exception as exc:
                    message = "RESOURCE_MONITOR_STOP: " + str(exc)
                    with self.guard.mutex:
                        self.guard.monitor_error = message
                    self.event({"event": "monitor_stop", "reason": message})
                    return
        self.monitor = threading.Thread(target=watch, name="whole_host_monitor", daemon=False)
        self.monitor.start()

    def stop_monitor(self):
        self.monitor_done.set()
        if self.monitor:
            self.monitor.join()
        if self.guard and self.guard.monitor_error and self.state == "COMPLETED":
            self.error = self.guard.monitor_error
            self.state = "INCOMPLETE_STOP" if self.writing_started else "NOT_STARTED_GATE_FAILED"

    def phase_event(self, phase):
        self.phase_elapsed[self.phase] = time.monotonic() - self.phase_started
        self.phase_started = time.monotonic()
        self.phase = phase
        self.event({"event": "phase", "phase": phase})
        self.hook("phase", self, phase)

    def source_open(self, name):
        rel = SOURCES + "/" + self.archives[name]["zip_filename"]
        handle = self.tree.open(rel)
        meta = identity(os.fstat(handle.fileno()))
        if name in self.source_meta:
            try:
                require(meta == self.source_meta[name] and identity(self.tree.stat(rel)) == meta,
                        "SOURCE_METADATA_CHANGED:" + name)
            except BaseException:
                handle.close()
                raise
        return handle

    def inventory(self):
        self.tree.mkdir(TARGET)
        current = self.tree.list_files(TARGET)
        for rel, meta in current.items():
            if rel in self.members:
                require(meta["size"] == int(self.members[rel]["uncompressed_db_bytes"]), "EXISTING_SIZE_MISMATCH")
            else:
                require(rel in self.resume, "UNKNOWN_TARGET_OR_PART:" + rel)
                origin = self.resume[rel]
                member = origin["member_path"]
                require(member in self.members and rel == origin["part_relative_to_target"], "RESUME_PATH_MISMATCH")
                require(rel.startswith(member + ".part."), "RESUME_FILENAME_INVALID")
                require(meta["dev"] == origin["dev"] and meta["ino"] == origin["ino"] and
                        meta["uid"] == os.geteuid() and meta["size"] <= int(self.members[member]["uncompressed_db_bytes"]),
                        "RESUME_FILE_IDENTITY")
                require(not same_process_active(origin["process"]), "RESUME_WRITER_STILL_ACTIVE")
                require(origin["source_sha256"] ==
                        self.archives[self.members[member]["archive"]]["expected_sha256"], "RESUME_SOURCE_CHANGED")
                require(member not in self.parts, "MULTIPLE_RESUME_PARTS")
                self.parts[member] = rel
        return current

    def hash_all_sources(self):
        self.phase_event("ALL_SOURCE_SHA256")
        for name in [x for x in ORDER if x in self.archives]:
            self.guard.check(force=True)
            with self.source_open(name) as handle:
                before = identity(os.fstat(handle.fileno()))
                require(before["size"] == int(self.archives[name]["expected_bytes"]), "SOURCE_SIZE:" + name)
                h, count = hashlib.sha256(), 0
                hash_started = time.monotonic()
                self.event({"event": "source_hash_start", "archive": name, "metadata": before})
                for block in iter(lambda: handle.read(self.buffer), b""):
                    self.guard.check()
                    h.update(block)
                    count += len(block)
                    self.read_sha += len(block)
                    self.hook("hash_chunk", self, name)
                require(identity(os.fstat(handle.fileno())) == before, "SOURCE_CHANGED_WHILE_HASHING")
                require(h.hexdigest() == self.archives[name]["expected_sha256"], "SOURCE_SHA256:" + name)
                self.source_meta[name] = before
                rel = SOURCES + "/" + self.archives[name]["zip_filename"]
                require(identity(self.tree.stat(rel)) == before, "SOURCE_REPLACED_WHILE_HASHING")
                self.event({"event": "source_hash_ok", "archive": name, "bytes": count,
                            "sha256": h.hexdigest(), "metadata": before,
                            "elapsed_seconds": time.monotonic() - hash_started,
                            "average_bytes_per_second": count / max(1e-9, time.monotonic() - hash_started)})
        self.event({"event": "all_source_hashes_ok", "count": len(self.archives)})

    def filesystem_probe(self):
        """Small audit bytes prove NOREPLACE on the actual mount before TB reads."""
        self.phase_event("FILESYSTEM_PROBE")
        source = self.run + "/fs_probe_source.bin"
        occupied = self.run + "/fs_probe_existing.bin"
        published = self.run + "/fs_probe_published.bin"
        self.tree.write_new(source, b"NEW_PROBE")
        self.tree.write_new(occupied, b"PRESERVE_PROBE")
        try:
            self.tree.publish(source, occupied)
        except FileExistsError:
            pass
        else:
            raise Stop("FILESYSTEM_NOREPLACE_PROBE_FAILED")
        require(self.tree.read_small(source) == b"NEW_PROBE" and
                self.tree.read_small(occupied) == b"PRESERVE_PROBE", "FILESYSTEM_PROBE_MUTATION")
        self.tree.publish(source, published)
        require(not self.tree.exists(source) and self.tree.read_small(published) == b"NEW_PROBE",
                "FILESYSTEM_PUBLICATION_PROBE_FAILED")
        self.event({"event": "filesystem_noreplace_probe_ok", "bytes_are_synthetic": True})

    def read_all_central_directories(self):
        self.phase_event("ALL_CENTRAL_DIRECTORIES")
        for name in [x for x in ORDER if x in self.archives]:
            self.guard.check(force=True)
            wanted = {p for p, r in self.members.items() if r["archive"] == name}
            found = collections.Counter()
            with self.source_open(name) as handle, zipfile.ZipFile(handle, "r") as archive:
                for info in archive.infolist():
                    if info.filename in wanted:
                        found[info.filename] += 1
                        row = self.members[info.filename]
                        require(info.file_size == int(row["uncompressed_db_bytes"]) and
                                info.compress_size == int(row["compressed_member_bytes"]), "CENTRAL_SIZE_MISMATCH")
                        kind = zip_type(info)
                        self.central[info.filename] = {"crc32": info.CRC, "size": info.file_size,
                            "compressed_size": info.compress_size, "header_offset": info.header_offset,
                            "compress_type": info.compress_type, "create_system": info.create_system,
                            "external_attr": info.external_attr, "kind": kind}
                require(set(found) == wanted and all(n == 1 for n in found.values()),
                        "CENTRAL_MEMBER_MISSING_OR_DUPLICATE:" + name)
            self.event({"event": "central_directory_ok", "archive": name, "members": len(wanted)})
        require(set(self.central) == set(self.members), "INCOMPLETE_CENTRAL_GATE")
        self.event({"event": "all_central_directories_ok"})

    def crc_existing(self, rel, original):
        self.guard.check(force=True)
        crc, size = 0, 0
        with self.tree.open(TARGET + "/" + rel) as handle:
            require(identity(os.fstat(handle.fileno())) == original, "EXISTING_METADATA_CHANGED")
            for block in iter(lambda: handle.read(self.buffer), b""):
                self.guard.check()
                crc = zlib.crc32(block, crc)
                size += len(block)
                self.read_crc += len(block)
            require(identity(os.fstat(handle.fileno())) == original, "EXISTING_CHANGED_DURING_CRC")
        require(size == self.central[rel]["size"] and (crc & 0xffffffff) == self.central[rel]["crc32"],
                "EXISTING_CRC_MISMATCH")
        self.results[rel] = {"status": "REUSED", "bytes": size, "crc32": crc & 0xffffffff,
                             "metadata": original}
        self.guard.remaining -= size
        self.event({"event": "member_reused", "member_path": rel, **self.results[rel]})

    def extract_one(self, archive, rel):
        self.guard.check(force=True)
        self.hook("before_member", self, rel)
        part_rel = self.parts.get(rel, rel + ".part." + self.run_id + "." + str(os.getpid()))
        full_part = TARGET + "/" + part_rel
        resume = part_rel in self.resume
        flags = os.O_RDWR if resume else os.O_WRONLY | os.O_CREAT | os.O_EXCL
        with self.tree.open(full_part, flags, create_parents=True) as out:
            meta = identity(os.fstat(out.fileno()))
            if resume:
                origin = self.resume[part_rel]
                require(meta["dev"] == origin["dev"] and meta["ino"] == origin["ino"], "RESUME_PART_REPLACED")
                require(not same_process_active(origin["process"]), "RESUME_PROCESS_REVIVED")
            origin = {"member_path": rel, "part_relative_to_target": part_rel,
                      "dev": meta["dev"], "ino": meta["ino"], "process": process_identity(),
                      "source_sha256": self.archives[self.members[rel]["archive"]]["expected_sha256"]}
            self.event({"event": "member_write_start", **origin, "resume": resume})
            self.writing_started = True
            if resume:
                out.truncate(0)
                out.seek(0)
                self.event({"event": "authorized_resume_from_start", "old_size": meta["size"],
                            "previous_process": self.resume[part_rel]["process"], "member_path": rel})
            count, crc = 0, 0
            self.guard.current_written = 0
            info = archive.getinfo(rel)
            saved = self.central[rel]
            require(info.CRC == saved["crc32"] and info.header_offset == saved["header_offset"],
                    "MEMBER_METADATA_CHANGED")
            with archive.open(info, "r") as source:
                while True:
                    self.guard.check()
                    block = source.read(self.buffer)
                    if not block:
                        break
                    require(count + len(block) <= saved["size"], "DECOMPRESSED_SIZE_EXCEEDED")
                    require(out.write(block) == len(block), "SHORT_WRITE")
                    count += len(block)
                    self.written += len(block)
                    crc = zlib.crc32(block, crc)
                    self.guard.current_written = count
                    self.hook("write_chunk", self, rel)
            require(count == saved["size"] and (crc & 0xffffffff) == saved["crc32"], "EXTRACTED_SIZE_OR_CRC")
            out.flush()
            os.fsync(out.fileno())
        self.guard.check(force=True)
        self.hook("before_publish", self, rel)
        self.tree.publish(full_part, TARGET + "/" + rel)
        completed = identity(self.tree.stat(TARGET + "/" + rel))
        self.results[rel] = {"status": "EXTRACTED", "bytes": count, "crc32": crc & 0xffffffff,
                             "metadata": completed}
        self.guard.remaining -= count
        self.guard.current_written = 0
        self.event({"event": "member_published", "member_path": rel, **self.results[rel]})

    def final_inventory(self):
        self.phase_event("FINAL_INVENTORY")
        current = self.tree.list_files(TARGET)
        require(set(current) == set(self.members) == set(self.results), "FINAL_MEMBER_SET")
        for rel, meta in current.items():
            require(meta == self.results[rel]["metadata"], "FINAL_OUTPUT_METADATA_CHANGED")
        for name in self.archives:
            with self.source_open(name):
                pass
        self.guard.check(force=True)
        require(self.guard.remaining == 0, "REMAINING_BYTES_NONZERO")
        self.tree.write_new(self.run + "/final_inventory.json",
                            json.dumps(current, sort_keys=True, indent=2).encode("utf-8"))

    def finish(self):
        self.phase_elapsed[self.phase] = time.monotonic() - self.phase_started
        final = {"version": VERSION, "run_id": self.run_id, "state": self.state,
                 "phase": self.phase, "error": self.error, "process": process_identity(),
                 "elapsed_seconds": time.monotonic() - self.started,
                 "phase_elapsed_seconds": self.phase_elapsed,
                 "source_archive_hash_read_bytes": self.read_sha,
                 "reused_file_crc_read_bytes": self.read_crc, "new_db_written_bytes": self.written,
                 "member_counts": dict(collections.Counter(r["status"] for r in self.results.values())),
                 "verified_members": len(self.results), "expected_members": len(self.members),
                 "minimum_observed_free_bytes": self.guard.minimum_free if self.guard else None,
                 "end_source_check": "metadata stability only; no second full SHA",
                 "db_semantic_read": False, "confirmation_or_sealed_member_extraction": False,
                 "bundle_sha256": self.bundle_sha}
        self.event({"event": "terminal", "state": self.state, "error": self.error})
        self.tree.write_new(self.run + "/member_results.json",
                            json.dumps(self.results, sort_keys=True, indent=2).encode("utf-8"))
        self.tree.write_new(self.run + "/result.json",
                            json.dumps(final, ensure_ascii=False, indent=2).encode("utf-8"))
        report = ("# nuPlan v2 selective extraction\n\n" +
                  json.dumps(final, ensure_ascii=False, indent=2) +
                  "\n\nOnly byte streams and ZIP metadata were processed. No DB API, SQL, conversion, model or GPU work.\n")
        report_bytes = report.encode("utf-8")
        self.tree.write_new(self.run + "/REPORT.md", report_bytes)
        self.tree.write_new("reports/NUPLAN_V2_SELECTIVE_EXTRACTION_" + self.run_id + ".md", report_bytes)
        self.events.close()
        self.events = None
        small = self.tree.list_files(self.run)
        lines = []
        for rel in sorted(small):
            digest = hashlib.sha256()
            with self.tree.open(self.run + "/" + rel) as handle:
                require(identity(os.fstat(handle.fileno())) == small[rel], "AUDIT_METADATA_CHANGED")
                for block in iter(lambda: handle.read(BUFFER), b""):
                    digest.update(block)
                require(identity(os.fstat(handle.fileno())) == small[rel], "AUDIT_CHANGED_WHILE_HASHING")
            lines.append(digest.hexdigest() + "  " + rel)
        self.tree.write_new(self.run + "/SHA256SUMS.txt", ("\n".join(lines) + "\n").encode("utf-8"))
        return final

    def execute(self):
        self.tree.mkdir(self.run)
        self.events = self.tree.open(self.run + "/events.jsonl", os.O_WRONLY | os.O_CREAT | os.O_EXCL)
        try:
            self.tree.write_new(self.run + "/pid.json", json.dumps(process_identity()).encode("utf-8"))
            self.phase_event("INPUTS")
            if self.production:
                run_tree = Tree(self.tree.path + "/" + self.run)
                try:
                    verify_bundle(run_tree, self.bundle_sha)
                finally:
                    run_tree.close()
            require_low_priority()
            self.lock = Lock(self.tree, AUDIT + "/target.lock").acquire()
            self.phase_event("LOCKED")
            self.guard = self.guard_factory(self.tree, self.run + "/STOP_REQUEST", self.reserve,
                                            self.baseline, self.event)
            for sig in [signal.SIGTERM, signal.SIGINT]:
                self.old_handlers[sig] = signal.signal(sig, self.guard.interrupted_by_signal)
            current = self.inventory()
            self.guard.remaining = sum(int(r["uncompressed_db_bytes"]) for r in self.members.values())
            self.guard.check(force=True)
            self.start_monitor()
            self.filesystem_probe()
            self.hash_all_sources()
            self.read_all_central_directories()
            self.phase_event("EXISTING_CRC")
            for rel, meta in current.items():
                if rel in self.members:
                    self.crc_existing(rel, meta)
            self.guard.check(force=True)
            self.phase_event("EXTRACT")
            for name in [x for x in ORDER if x in self.archives]:
                pending = sorted((p for p, r in self.members.items() if r["archive"] == name and p not in self.results),
                                 key=lambda p: p.encode("utf-8"))
                if not pending:
                    continue
                self.guard.check(force=True)
                with self.source_open(name) as handle, zipfile.ZipFile(handle, "r") as archive:
                    for rel in pending:
                        self.extract_one(archive, rel)
                with self.source_open(name):
                    pass
            self.final_inventory()
            self.state = "COMPLETED"
        except (Exception, KeyboardInterrupt) as exc:
            self.error = type(exc).__name__ + ": " + str(exc)
            self.state = "INCOMPLETE_STOP" if self.writing_started else "NOT_STARTED_GATE_FAILED"
        self.stop_monitor()
        try:
            try:
                return self.finish()
            except Exception as report_error:
                final = {"state": "INCOMPLETE_STOP" if self.writing_started else "NOT_STARTED_GATE_FAILED",
                         "phase": "REPORT_FINALIZATION", "run_id": self.run_id,
                         "error": type(report_error).__name__ + ": " + str(report_error),
                         "preceding_state": self.state, "server_report_complete": False,
                         "new_db_written_bytes": self.written, "verified_members": len(self.results)}
                try:
                    self.tree.write_new(self.run + "/report_finalization_failure.json",
                                        json.dumps(final, indent=2).encode("utf-8"))
                except Exception:
                    pass
                return final
        finally:
            for sig, old in self.old_handlers.items():
                signal.signal(sig, old)
            if self.events:
                self.events.close()
            if self.lock:
                self.lock.close()
            self.tree.close()


def load_production(run_tree):
    def read(rel):
        return csv_rows(run_tree.read_small("inputs/split_registration_v2/" + rel))
    names = ["train_pool_v2", "development_v2_full", "development_v2_matched", "confirmation", "sealed20"]
    recording_sets = {n: read("splits/" + n + "_recordings.csv") for n in names}
    allowlist = csv_rows(run_tree.read_small("inputs/split_registration_v2/splits/"
                        "train_development_full_db_extraction_allowlist.csv"), ALLOW_HEADER)
    archives = csv_rows(run_tree.read_small("inputs/extraction_spec/EXPECTED_ARCHIVES_V1.csv"))
    summary = csv_rows(run_tree.read_small("inputs/extraction_spec/EXPECTED_ALLOWLIST_SUMMARY_V1.csv"))
    return validate_registration(allowlist, recording_sets, archives, summary, production=True)


def write_bootstrap_failure(tree, run_id, failure):
    """Small, no-overwrite evidence when inputs fail before a worker can start."""
    require(RUN_RE.fullmatch(run_id) is not None, "RUN_ID_INVALID")
    run = AUDIT + "/runs/" + run_id
    # Only an already-staged, owned run may receive failure evidence here.
    require(stat.S_ISDIR(tree.stat(run).st_mode), "RUN_NOT_STAGED")
    require(not tree.exists(run + "/events.jsonl") and not tree.exists(run + "/result.json"),
            "RUN_ALREADY_INITIALIZED")
    result = {"state": "NOT_STARTED_GATE_FAILED", "phase": "BOOTSTRAP_INPUTS",
              "time": now(), "run_id": run_id, "error": type(failure).__name__ + ": " + str(failure),
              "source_zip_hashes": "NOT_RUN", "db_member_writes": 0,
              "actual_server_preflight": "See captured raw evidence; not inferred from this failure."}
    raw = (json.dumps(result, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
    report = b"# nuPlan extraction bootstrap gate failed\n\n" + raw
    tree.write_new(run + "/bootstrap_failure.json", raw)
    tree.write_new(run + "/BOOTSTRAP_REPORT.md", report)
    tree.write_new("reports/NUPLAN_V2_SELECTIVE_EXTRACTION_" + run_id + ".md", report)
    lines = [sha_small(raw) + "  bootstrap_failure.json",
             sha_small(report) + "  BOOTSTRAP_REPORT.md"]
    tree.write_new(run + "/BOOTSTRAP_SHA256SUMS.txt", ("\n".join(lines) + "\n").encode())
    return result


def main():
    parser = argparse.ArgumentParser(description="Approved nuPlan byte extraction; Linux only.")
    parser.add_argument("--run-id", required=True)
    parser.add_argument("--bundle-sha256", required=True)
    parser.add_argument("--runtime-review-sha256", required=True)
    parser.add_argument("--resume-events", help="Explicit authorized old run events; requires runtime review authorization.")
    parser.add_argument("--resume-events-sha256")
    args = parser.parse_args()
    require(os.name == "posix" and sys.platform.startswith("linux"), "LINUX_REQUIRED")
    require(RUN_RE.fullmatch(args.run_id) is not None, "RUN_ID_INVALID")
    require(os.geteuid() != 0, "ROOT_REFUSED")
    task = Tree(TASK_ROOT)
    run_path = AUDIT + "/runs/" + args.run_id
    run_tree = Tree(TASK_ROOT + "/" + run_path)
    try:
        verify_bundle(run_tree, args.bundle_sha256)
        members, archives = load_production(run_tree)
        review_raw = run_tree.read_small("runtime_review.json")
        require(sha_small(review_raw) == args.runtime_review_sha256, "RUNTIME_REVIEW_SHA")
        review = json.loads(review_raw)
        require(review["approved_to_start"] is True and bool(review["basis"].strip()), "PRECHECK_REVIEW_REQUIRED")
        preflight_raw = run_tree.read_small("preflight.json")
        require(sha_small(preflight_raw) == review["preflight_sha256"], "PREFLIGHT_SHA")
        preflight = json.loads(preflight_raw)
        require(preflight["uid"] == os.geteuid() and preflight["user"] == "thsxw", "PREFLIGHT_USER")
        require(preflight["required_queries_ok"] is True and 0 <= preflight["iowait_baseline_pct"] <= 100,
                "PREFLIGHT_INCOMPLETE")
        # The complete split checksum index is verified, without executing its scripts.
        for line in run_tree.read_small("inputs/split_registration_v2/SHA256SUMS.txt").decode().splitlines():
            digest, rel = line.split("  ", 1)
            require(sha_small(run_tree.read_small("inputs/split_registration_v2/" + rel)) == digest,
                    "SPLIT_CHECKSUM_MISMATCH")
        resume = {}
        if args.resume_events:
            require(review.get("authorized_resume") is True and args.resume_events_sha256,
                    "EXPLICIT_RESUME_AUTHORIZATION_REQUIRED")
            relative_parts(args.resume_events)
            require(args.resume_events.startswith(AUDIT + "/runs/") and args.resume_events.endswith("/events.jsonl"),
                    "RESUME_LEDGER_PATH_INVALID")
            raw = task.read_small(args.resume_events)
            require(sha_small(raw) == args.resume_events_sha256, "RESUME_LEDGER_SHA")
            for line in raw.decode().splitlines():
                event = json.loads(line)
                if event.get("event") == "member_write_start":
                    resume[event["part_relative_to_target"]] = event
            require(resume, "NO_RESUMABLE_PART_LINEAGE")
        baseline = preflight["iowait_baseline_pct"]
        run_tree.mkdir("tmp")
        os.chdir(run_tree.path)
        os.environ["TMPDIR"] = run_tree.path + "/tmp"
    finally:
        run_tree.close()
        task.close()
    result = Runner(TASK_ROOT, args.run_id, members, archives, baseline,
                    production=True, bundle_sha=args.bundle_sha256, resume=resume).execute()
    print(json.dumps(result, ensure_ascii=False))
    return 0 if result["state"] == "COMPLETED" else 2


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (Stop, OSError, KeyError, ValueError) as failure:
        result = {"state": "NOT_STARTED_GATE_FAILED", "error": type(failure).__name__ + ": " + str(failure)}
        try:
            candidate = sys.argv[sys.argv.index("--run-id") + 1]
            if RUN_RE.fullmatch(candidate):
                owned = Tree(TASK_ROOT)
                try:
                    result = write_bootstrap_failure(owned, candidate, failure)
                finally:
                    owned.close()
        except Exception as report_failure:
            result["server_report_unavailable"] = str(report_failure)
        print(json.dumps(result, ensure_ascii=False), file=sys.stderr)
        raise SystemExit(2)

