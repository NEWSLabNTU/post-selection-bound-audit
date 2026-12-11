"""Unsigned CL999G candidate: relay only the two existing access-log operations."""
import json
from datetime import datetime

TAG = "HO7B_AUDIT "


class RemoteAccessLog:
    """The path is for the reader's binding check; no remote log is written."""
    def __init__(self, path, request_stream, ack_stream, server_clock):
        self.path = path
        self.request_stream = request_stream
        self.ack_stream = ack_stream
        self.server_clock = server_clock
        self.entry = None

    def _roundtrip(self, event, args):
        self.request_stream.write(TAG + json.dumps([event, self.server_clock(), args]) + "\n")
        self.request_stream.flush()
        ack = self.ack_stream.readline()
        if not ack.startswith(TAG):
            raise RuntimeError("PC audit acknowledgement absent")
        return int(ack[len(TAG):])

    def begin(self, pc_time, release_sha256, reader_sha256, manifest_sha256):
        self.entry = self._roundtrip("begin", [release_sha256, reader_sha256, manifest_sha256])
        return self.entry

    def finish(self, windows_read, exit_code):
        number = self._roundtrip("finish", [self.entry, int(windows_read), int(exit_code)])
        self.entry = None
        return number


def pc_reply(line, log, signed_digests):
    """Return ACK only once the frozen AccessLog method has flushed and fsynced."""
    event, server_time, args = json.loads(line[len(TAG):])
    log.now_241 = lambda: server_time
    if event == "begin" and tuple(args) == tuple(signed_digests) and log._entries() == ([], []):
        number = log.begin(datetime.now().astimezone().strftime("%Y-%m-%d %H:%M:%S %z"), *args)
    elif event == "finish" and log.entry is not None and args[0] == log.entry:
        number = log.finish(*args[1:])
    else:
        raise RuntimeError("PC audit event does not match the signed run")
    return TAG + str(number) + "\n"


def pc_bridge(child, log, signed_digests, output):
    """Service an already launched, non-PTY child; its stdin is not script input."""
    for line in child.stdout:
        if line.startswith(TAG):
            child.stdin.write(pc_reply(line, log, signed_digests))
            child.stdin.flush()
        else:
            output.write(line)
    return child.wait()
