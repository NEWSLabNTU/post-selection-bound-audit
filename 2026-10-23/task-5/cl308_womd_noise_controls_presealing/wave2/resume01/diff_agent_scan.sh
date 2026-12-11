#!/bin/bash
# Note 02 r2 B.4: the diff of the scanner and its correction, printed for the delivery.  Judges nothing.
cd "$(dirname "$0")" || exit 3
sha256sum scan_agent_calls.py scan_agent_calls_02.py
diff -u scan_agent_calls.py scan_agent_calls_02.py
echo "diff exit $? (1 = the files differ)"
