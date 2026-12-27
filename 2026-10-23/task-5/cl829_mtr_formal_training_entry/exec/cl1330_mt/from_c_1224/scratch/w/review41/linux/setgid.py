"""owned() on made-up stat values that a real ext4 folder can have."""
import os, sys
from types import SimpleNamespace as NS
sys.path.insert(0, 'D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_parent/code')
import store41 as s
s.POSIX = True
os.geteuid = lambda: 1000090
for word, uid, mode, want in (('folder 0700', 1000090, 0o40700, 0o700), ('folder 0755', 1000090, 0o40755, 0o700), ('folder 2700, made below a folder with setgid', 1000090, 0o42700, 0o700),
                              ('file 0600', 1000090, 0o100600, 0o600), ('file 0644', 1000090, 0o100644, 0o600), ('file 0600 of another', 1001, 0o100600, 0o600)):
    print(word, s.owned(NS(st_uid=uid, st_mode=mode), want))
