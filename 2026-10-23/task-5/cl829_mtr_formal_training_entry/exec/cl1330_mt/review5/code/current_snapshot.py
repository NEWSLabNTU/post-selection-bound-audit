"""PC draft. No issuer, file content access, polling, CLI or snapshot cache.
Composition: the origin's real Site inherits LiveMetadata before any older
adapter. Call only inside controller.run_one after accepted_origin with the
directory lock held. Bindings, receipt and capacity checks remain mandatory.
"""
import os
import socket
from controller import accepted_origin
from cpu_origin import spec, sha
from descriptor_bridge import START, TABLES, PACKAGE, RELEASE
from launch_cpu import HOST, UID, RUN, ROOT, require
from metadata_only import inspect, fingerprint, SCOPE, PHYSICAL
from origin241 import tables


class LiveMetadata:
    def existing_metadata_snapshot(self, expected_start):
        # The original launcher already supplied and checked these pins.
        require(socket.gethostname() == HOST and os.getuid() == os.geteuid() == UID)
        require(RUN == 'MT-CL1308-a02' and ROOT.name == 'mt_cl1308_a02')
        require(expected_start == START)
        pins = tuple(self.origin_pins())
        require(pins == (PACKAGE, RELEASE, 223947))
        start, _, _ = accepted_origin(*pins)
        require(start['scope'] == SCOPE and start['physical'] == PHYSICAL)
        data = self.bound_table_bytes()
        require(type(data) is tuple and len(data) == 3 and all(type(b) is bytes for b in data))
        require(tuple(map(sha, data)) == TABLES)
        _, expected = spec(*tables(*data))
        # Original host view. metadata_only.inspect authenticates both fixed
        # manifests before lstat. A remount cannot be accepted by renumbering.
        state, counts = inspect(expected, mounted=False)
        require(counts == {'ok': 407} and set(state) == set(expected))
        require(fingerprint(state) == start['metadata'])
        return state
