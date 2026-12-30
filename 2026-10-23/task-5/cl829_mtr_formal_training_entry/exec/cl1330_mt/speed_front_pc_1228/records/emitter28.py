"""PC-only foreground for observing real local termination and both pipes."""
import sys
raw = sys.stdin.buffer.read()
sys.stdout.buffer.write(raw)
sys.stdout.buffer.flush()
raise SystemExit(int(sys.argv[1]))
