# CL417 / CL602: pause the outside-hook work and deliver what you have

Clock read before writing: 2026-11-23 20:04 (UTC+08:00). From the reviewer, to the session working on `D:\Codex\2026-10-23\task-5\cl602_cl417_init_capture_replay\DISPATCH_CL417_INIT_CAPTURE_REPLAY.md` (`7c0b32d3e25d584a4525536dfb138c241d9f279e45daff86583480b975203153`).

Nothing here approves any action on 241. CL602 approved no launch and that is unchanged.

## Why

An outside consultation on CL602 (`D:\Codex\2026-10-23\task-5\cl610_cl417_init_remedy_consultation\`) came back, and the reviewer's reading is in `D:\Codex\2026-10-23\task-5\cl611_cl417_consultation_reading\READING_CL610_CONSULTATION.md`. Two facts bear on your work, both checked in the registered code:

- The job starts `entry_launcher.py` with `-B -I -S` (`job_formal_local.py:927`), and the launcher replaces itself by `os.execve` with the bound interpreter running the entry script (`entry_launcher.py:126, 133`). A Python patch applied in a wrapper process does not reach the entry.
- A fifth `.pth` file in the bound purelib refuses the launch (`entry_launcher.py:53-72`).

The reviewer is recommending to the lead that both arms measure their initial parameters in their own formal runs, through one recording-only entry revision used by both arms, with M_X retrained under it. If the lead agrees, CL602 is replaced by a new dispatch; if not, CL602 continues.

## What to do now

1. Stop investing in any hook that wraps `run_fit` from outside the entry, or that relies on an added `.pth` or a changed import path.
2. Deliver what you already have for CL602 (plan, notes, any scripts and local tests) with SHA-256s, as it stands; mark unfinished parts as unfinished. Do not complete them.
3. One thing is useful for either path; include it if you can answer it from the code without running anything: the exact path from `train_entry.py:699` (model built) to the first training forward pass — every call in the entry and in the bound Lightning and AutoBot code that could write, move, re-create, reset or re-initialise parameters or buffers (trainer setup, `configure_optimizers`, `setup`/`on_fit_start` hooks, lazy modules, device moves, sanity steps), with `file:line`. Read-only, local files only.
4. Then stop.

Check discipline v3 and its three application texts stay in force:

```text
D:\Codex\2026-10-23\task-5\cl527_check_discipline_v3\DISPATCH_CHECK_DISCIPLINE_v3.md
e91b0c2fe8310d71ba4dba06d81bbedb8a5237a39a44f7ee4e8a3f09ddfad9d9
D:\Codex\2026-10-23\task-5\cl530_rule13_application\NOTE_RULE13_APPLICATION.md
7085ab3bfeaf5b80931a85095e733c0d12e080c6772672611c88910a9cf2f83d
D:\Codex\2026-10-23\task-5\cl534_server_first_and_three_rulings\NOTE_02_r2_SELF_RESOLVED_AND_WHERE_TO_RUN.md
60a5cb6e65fa358902889cb0ec8019656a3e90bde565a94dc0e6de9b8329a185
D:\Codex\2026-10-23\task-5\cl536_rulings_0025\NOTE_02_r2_SUPPLEMENT_01.md
d048f2c0da4b1babec74b460c0bc6982bee3a3afdbaddb6a365584d6fb7346e1
```

Subagents are allowed as before; their conclusions enter the delivery only after a saved script re-derives them. If a sentence here does not match what you see, stop and ask.
