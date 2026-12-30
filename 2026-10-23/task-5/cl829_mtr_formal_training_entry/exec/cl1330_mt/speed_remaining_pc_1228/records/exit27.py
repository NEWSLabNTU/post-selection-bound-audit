"""Predeclared PC exit counterexample from the same synthetic bytes. No analysis or ID claim."""
import sys
sys.stdout.buffer.write(sys.stdin.buffer.read())
sys.stdout.buffer.flush()
raise SystemExit(11)
