## 5 The pinned wrapper against `ssh_log.py` (CL574 section 4)

Saved script `checks\20261123_cl574\compare_pinned_wrapper.py`; raw output `records\pinned_compare_01\output.txt` (rc 0). It checks the three SHAs (original `a921bbcc…`, pinned `6d906d7d…`, installer `cd256a0e…`), prints the full line diff, loads both modules without calling `main()`, and applies both wrappers' rules to the installer's text.

Compared: all 63 lines of the original against all 65 of the pinned copy (45 identical lines in order, 8 changed blocks); the module values `DENY`, `RM`, `ALLOWED_RM`, `HOSTS`, `PINNED`, `LOG`; both rule sets on the installer. Not compared: behaviour at run time (neither wrapper was run; I did not run `test_pinned.py` either, see below).

Reading of the eight blocks, line by line:

| pinned lines | what it does differently | narrower? |
|---|---|---|
| 1-8 | docstring | text only |
| 12 | `HERE` is a fixed path instead of the file's own folder; `LOG` is the same folder (`same_folder=True`) | same |
| 14-15 | `HOSTS` only 241; `PINNED` one entry, `cd256a0e…` | narrower |
| 28, 29 | only `--script`, required; no `--cmd`, no `--allow-term-own` | narrower |
| 33-38 | refuses any script whose bytes are not pinned; for the pinned one prints the DENY words instead of refusing. On the installer they are `61:nvidia-cuda-mps`, `260:kill`, `268:kill`, the same three hits as the original's rule | the one widening, by ruling |
| 48 | the meta record adds `pinned_script_sha256` and `wrapper` | record only |
| 50 | `stdin=None` written out; the original passes `None` too when a script is given | same |

Unchanged: the `rm` rule (no `rm` match in the installer, under either wrapper), the folder numbering, the ssh argv and remote command, the time-out branch, the trailer line. **No line does something other than its docstring says.** Three points of behaviour the reviewer may want stated:

1. The pinned wrapper prints its `[ssh_log_pinned] pinned …` line before the remote output, so the sender sees one line more than section 7 step 2 lists.
2. A folder-number collision raises `FileExistsError` before anything is sent (wrapper:44, before :45 and :50), as ruling section 4 says. The folder name contains the host, so a concurrent send to 243 that takes the same number does not raise: two folders and two `index.jsonl` rows then share one number. Nothing is sent twice by that.
3. `test_pinned.py` (6 cases) replaces `subprocess.run` inside the process (`test_pinned.py:8`): no `ssh` program, real or stand-in, runs, so the ssh argv, the time-out branch and the collision are not exercised (point P7 below). I did not run it: its log folder is a temporary one (`test_pinned.py:3`), but running it was not asked for.
