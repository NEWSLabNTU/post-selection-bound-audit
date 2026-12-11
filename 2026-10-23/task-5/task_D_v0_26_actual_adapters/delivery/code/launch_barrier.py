"""One-byte parent barrier; exec retains PID/start-ticks. Own pipe, no terminal."""
import json
import os
import sys

argv=json.loads(sys.argv[1])
if sys.stdin.buffer.read(1)!=b'G':raise SystemExit(96)
os.execv(argv[0],argv)
