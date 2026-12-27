"""release41.absolute on the shared log's real place, with the path class of Linux."""
import sys, pathlib
sys.path.insert(0, sys.argv[1])
import release41, store41
for kind in (pathlib.PureWindowsPath, pathlib.PurePosixPath):
    release41.Path = kind
    for p in (r'D:\Codex\2026-10-23\task-5\cl250_womd_eval_ledger_forward\WOMD_EVAL_TRUTH_ACCESS_LOG.md', '/home/thsxw/x/WOMD_EVAL_TRUTH_ACCESS_LOG.md'):
        try:
            release41.absolute(p); got = 'accepted'
        except store41.Refused as e:
            got = 'Refused ' + str(e)
        print(kind.__name__, p, '->', got)
