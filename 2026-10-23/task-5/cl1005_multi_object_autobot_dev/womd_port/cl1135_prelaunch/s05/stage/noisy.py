"""Rehearsal only, in the place of the label process: writes 2 MB to standard error and 1 MB to standard output, then leaves with 0."""
import sys
for i in range(2000):
    sys.stderr.write('e' * 1023 + '\n')
    if i % 2:
        sys.stdout.write('o' * 1023 + '\n')
sys.stderr.flush()
sys.stdout.flush()
