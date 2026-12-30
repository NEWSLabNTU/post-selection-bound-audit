"""Synthetic client. No file access, event self-report, paths or credentials."""
import sys

if __name__ == '__main__':
    for i in range(9):
        print(i, flush=True)
        answer = sys.stdin.readline()
        if answer == 'failed\n':
            sys.exit(7)
        if answer != 'closed\n':
            sys.exit(8)
