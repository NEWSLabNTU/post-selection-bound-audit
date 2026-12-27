"""Offline review draft. Import by the approved custodian only. No CLI or launch authority."""
import csv
import hashlib
import io
import json
import os
from pathlib import Path
import socket
import stat
import time

BASE = Path("/home/thsxw/cl788/wf1302b")
OUT = BASE.with_name("wf1302b_exit")
HOST = "newslab-server-241"
SH = BASE / "code/launch/blindfit_launch.sh"
SH_SHA = "ed2d7505c3d154a839d9d74ea9274c1d3a8e3d4f503c22659301397c821edd22"
ARGS_SHA = "d5f6d5d0b9112e973b9dbb9231b31c2075b8ea81da07cf387e9360bcbc2c028b"
SHA = lambda data: hashlib.sha256(data).hexdigest()


def check(ok):
    if not ok:
        raise ValueError("stop")


def row(raw, seed):
    check(SHA(raw) == ARGS_SHA)
    records = list(csv.reader(io.StringIO(raw.decode("ascii")), delimiter="\t"))
    check(records[0] == ["seed", "sign_sha256", "owner_sha256"])
    lines = [r for r in records[1:] if r[0] == seed]
    check(len(lines) == 1 and len(lines[0]) == 3)
    return lines[0]


def persist(dirfd, name, item):
    # Only the private outer directory. No open of runs or its descendants.
    raw = (json.dumps(item, sort_keys=True, separators=(",", ":")) + "\n").encode("ascii")
    fd = os.open(name, os.O_CREAT | os.O_EXCL | os.O_WRONLY | os.O_NOFOLLOW,
                 0o600, dir_fd=dirfd)
    try:
        buf = memoryview(raw)
        while buf:
            n = os.write(fd, buf)
            check(n > 0)
            buf = buf[n:]
        os.fsync(fd)
    finally:
        os.close(fd)
    os.fsync(dirfd)
    return SHA(raw)


def terminal(raw_status):
    if os.WIFEXITED(raw_status):
        rc = os.WEXITSTATUS(raw_status)
        state = {0: "EXIT_ZERO", 2: "EXIT_TWO_ORIGIN_UNPROVED"}.get(rc, "EXIT_OTHER")
        return dict(state=state, wait_status=raw_status, exit_code=rc, signal=None)
    if os.WIFSIGNALED(raw_status):
        return dict(state="SIGNAL", wait_status=raw_status,
                    exit_code=None, signal=os.WTERMSIG(raw_status))
    raise ValueError("no terminal wait status")


def run_once(custody, seed):
    """Only the launch-side evidence of B. Custody = original authenticated dispatch.
    The reviewed controller separately authenticates sources, reservation and desktop.
    No local event is an independent acknowledgment or permission to proceed."""
    check(seed in ("20261006", "20261007", "20261008"))
    check(socket.gethostname() == HOST)
    os.umask(0o077)
    attempt = "wf" + seed + "_a01"
    # The PC generates raw_args via the reviewed derive.py. The site verifies exact bytes.
    raw_args, ticket = custody.authenticated_inputs(attempt)
    args = row(raw_args, seed)
    check(SHA(SH.read_bytes()) == SH_SHA)
    d = os.open(OUT, os.O_DIRECTORY | os.O_NOFOLLOW | os.O_RDONLY)
    try:
        info = os.fstat(d)
        check(info.st_uid == os.geteuid() and stat.S_IMODE(info.st_mode) == 0o700)
        # Exclusive intent owns this attempt even if a subsequent write is interrupted.
        identity = dict(schema="wf-outer-1", attempt=attempt, host=HOST, args=args,
                        args_sha=ARGS_SHA, script_sha=SH_SHA, parent=os.getpid(),
                        ticket_sha=SHA(ticket))
        check(custody.verify_directory_and_ticket(info, identity, ticket) is True)
        intent = persist(d, attempt + ".intent.json",
                         dict(identity, state="BEFORE_SPAWN", utc_s=int(time.time())))
        identity.update(intent_sha=intent)
        receiver = sender = None
        empty = dict(pid=None, wait_status=None, exit_code=None, signal=None)
        try:
            # This operation must receive positive acknowledgment or return no permit.
            check(custody.consume_and_arm(identity, ticket) is True)
            receiver,sender=socket.socketpair(socket.AF_UNIX,socket.SOCK_SEQPACKET)
            receiver.shutdown(socket.SHUT_WR)
            sender.shutdown(socket.SHUT_RD)
            check(sender.fileno()>2 and sender.fileno()!=61 and not os.get_inheritable(sender.fileno()))
            check(receiver.fileno()!=61 and not os.get_inheritable(receiver.fileno()))
            argv = ["/bin/bash", str(SH), *args]
            env = {"LANG": "C.UTF-8", "PATH": "/usr/bin:/bin"}
        except Exception:
            result = dict(empty, state="NOT_INVOKED")
        else:
            try:
                pid = os.posix_spawn(argv[0], argv, env,
                        file_actions=[(os.POSIX_SPAWN_OPEN, i, "/dev/null", os.O_RDWR, 0)
                                      for i in (0, 1, 2)]+[
                                      (os.POSIX_SPAWN_DUP2,sender.fileno(),61),
                                      (os.POSIX_SPAWN_CLOSE,sender.fileno())], setsid=True,
                        setsigdef=(1, 2, 3, 13, 15, 17), setsigmask=())
            except OSError:
                result = dict(empty, state="SPAWN_UNCONFIRMED")
            else:
                # A failure to log spawn must not strand an unwaited child.
                spawned = None
                try:
                    spawned = persist(d, attempt + ".child.json",
                                      dict(identity, pid=pid, state="SPAWNED",
                                           utc_s=int(time.time())))
                except Exception:
                    pass
                try:
                    got, status = os.waitpid(pid, 0)
                    check(got == pid)
                    result = dict(terminal(status), pid=pid)
                except (OSError, ValueError):
                    result = dict(empty, state="WAIT_UNCONFIRMED")
                    result["pid"] = pid
                result["child_record_sha"] = spawned
        if sender is not None:
            sender.close()
        result['archive_declaration']='UNCONFIRMED'
        if receiver is not None:
            try:
                receiver.setblocking(False)
                data,ancillary,flags,_=receiver.recvmsg(17)
                if (data==b'ARCHIVE_COMPLETE' and not ancillary and not flags and
                    receiver.recv(1)==b'' and result.get('child_record_sha') and
                    result.get('exit_code')==0 and not result.get('signal')):
                    result['archive_declaration']='DECLARED'
            except OSError:
                pass
            finally:
                receiver.close()
        digest = persist(d, attempt + ".json", dict(identity, **result, utc_s=int(time.time())))
        # Only a positive, independent durable acknowledgment can close record custody.
        # An exception here is an unknown delivery. Never retry the launch.
        # A sealed outer record is only the server half. No continuation or second launch.
        return dict(server_evidence=digest,independent_status="PENDING")
    finally:
        try:
            if 'receiver' in locals() and receiver is not None:receiver.close()
            if 'sender' in locals() and sender is not None:
                sender.close()
        finally:
            os.close(d)


def reconcile_exit(observation, trusted):
    """Pure classification AFTER independent authentication. No permission to continue."""
    if trusted.link_lost:
        return "COMMUNICATION_LOST_HOLD"
    if not trusted.outer_records_complete or observation is None:
        return "MISSING_OR_CONFLICT_HOLD"
    state = observation["state"]
    if state == "NOT_INVOKED":
        return "PARENT_DID_NOT_CALL_SPAWN_HOLD"
    if not observation.get("child_record_sha"):
        return "INCOMPLETE_CHILD_CHAIN_HOLD"
    if state == "EXIT_TWO_ORIGIN_UNPROVED":
        if (trusted.reviewed_launcher_exit_two_origin and trusted.root_absence_confirmed
                and trusted.no_contradiction):
            return "LAUNCHER_2_BEFORE_ROOT_HOLD"
        return "TWO_UNRESOLVED_HOLD"
    return state


if __name__ == "__main__":
    raise SystemExit("Review source only. No launch adapter or command-line authorization.")
