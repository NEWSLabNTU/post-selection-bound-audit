# CL823 read-only probe adapter

The first local preflight invocation stopped before calling SSH. The reused CL820 script loader resolved the relative preflight filename inside CL820 and rejected its different digest. The diagnostic records both paths and digests and the absence of an SSH record for the preflight attempt.

Revision 2 reads the saved CL823 bytes directly before supplying them to the same pinned SSH transport. The remote Python flags, host, probe, stdout capture and comparisons stay the same. Preserve the first tool output, diagnosis, diff and revised result.
