"""PC only. Research 11, HP07-a05. Build the cross-family review packet (code and run logs only).
Nothing from the held-out inputs, truth, labels or private tables is in it; account name, host name, uid,
boot id and GPU id are replaced by placeholders before anything is written.

usage: python -I -B build_packet_01.py <T5>   -> PACKET_A05_XREVIEW.md, INSTRUCTIONS_A05_XREVIEW.md
"""
import hashlib, io, sys, zipfile
from pathlib import Path

T = Path(sys.argv[1])
D = Path(__file__).resolve().parent
K = D.parent
H = lambda b: hashlib.sha256(b).hexdigest()
RED = [('thsxw', 'USERX'), ('newslab-server-241', 'HOST-A'), ('GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f', 'GPU-ID-X'),
       ('1000090', 'UIDX'), ('a11acd87-d3ec-4314-b818-3d5377592b66', 'BOOT-ID-X'), ('10.4.42.241', 'HOST-A-IP')]


def red(s):
    for a, b in RED:
        s = s.replace(a, b)
    return s


def numbered(s):
    return ''.join('%4d| %s\n' % (i, l) for i, l in enumerate(s.splitlines(), 1))


bound = (K / 'origin/bound24_r2.zip').read_bytes()
assert H(bound) == '5480fd24118e536b7c0e8cb1b6aa7a6bd01fa2dc956eab06dccc8fd6ec6cd62a'
z = zipfile.ZipFile(io.BytesIO(bound))
g = zipfile.ZipFile(io.BytesIO(z.read('cl1312_hp_origin/code_only.zip')))
old = zipfile.ZipFile(T / 'cl1329_hp_origin/a04/bound24_r2.zip')
og = zipfile.ZipFile(io.BytesIO(old.read('cl1312_hp_origin/code_only.zip')))


def code(title, text, lang='python'):
    return '\n### %s\n\n```%s\n%s```\n' % (title, lang, numbered(text) if lang == 'python' else text if text.endswith('\n') else text + '\n')


def log(n):
    return (T / 'cl131_post_seed2_tools/phase_b/ssh_log' / ('%d_10.4.42.241' % n) / 'stdout.txt').read_text(encoding='utf-8')


diff = (K / 'origin/bound.diff').read_text(encoding='utf-8')
keep = []
for block in diff.split('--- a/')[1:]:
    name = block.split('\n', 1)[0]
    if any(k in name for k in ('controller.py', 'workers.py', 'parent_r2.py', 'origin_outer.py')):
        keep.append('--- a/' + block)
parts = []
parts.append("""# HP07-a05 change set: packet for an independent cross-family code review

## 0. What this is

A research pipeline runs once per approved "number" (a01 ... a05) on one Linux host. One run:

1. An acceptance parent process (`parent29.py`, in tmux) checks the live state and the state left by earlier numbers, then registers an order.
2. The host side (`origin_outer.py`) stages a code tree, starts a guest inside `unshare` + `bwrap` (`--clearenv`, only the variables in `ENV`), and supervises it over one socket (`hp07_fd.supervise`), writing one small event file per handshake step.
3. The guest (`entry.py` -> `controller.execute` -> `parent_r2`): the guest parent reads about 24,000 restricted input members ONCE (each read is counted in a ledger; the owner allows at most four reads per member over all numbers, and a05 is the fourth), builds one in-memory "projection" per seed (three seeds, roughly 23 GB each plus about 4 GB shared), forks one child per seed for a CPU check, and only when all three CPU checks pass together writes `cpu.closed`, takes a GPU lease per seed, and the children load weights and run GPU inference.
4. Any exception locks the number. There is no retry inside a number.

History: a02 and a03 failed in the CPU checks. a04 passed all three CPU checks and wrote `cpu.closed`, then child 1 died in `weights.py` line 31 (`torch.use_deterministic_algorithms(True)`) with `KeyError`: torch 2.11 imports `torch._inductor.config`, which calls `getpass.getuser()` to name a default cache folder, and the sandbox has no passwd entry for the uid. Reproduced on synthetic data in the real sandbox; with `TORCHINDUCTOR_CACHE_DIR` set the lookup is not made.

a05 = a04 plus exactly these changes:

- A. `origin_outer.py` `ENV`: one added variable `TORCHINDUCTOR_CACHE_DIR=/tmp/torchinductor` (the sandbox /tmp is a private tmpfs).
- B. "Projection save" asked for by the owner, so that a later failure after the CPU checks need not read the restricted inputs again: new guest file `projection_vault.py` (classes `Codec`, `Stage`, `Restore` are an earlier author's draft, unchanged; class `Quiet` is new and is meant to absorb every failure of the save), two save calls in `parent_r2.py`, the seal inside `controller.confirm_all_three_historical_checks`, a release call in the forked child (`workers.py`) and in the controller's `finally`, and a host routine `bind_projection` in `origin_outer.py` called after the first lease event. Requirement: **a failed or slow save must never stop, change or hang the run** (fail-open). No restore path is used in a05.
- C. Renames a04 -> a05 and digest updates (mechanical; done by `make05.py`, shown below).

The same person built, tested and will launch this. That is why an outside review is asked for. If a05 fails after the input read, no further read is allowed without a new owner decision, so a defect that stops the run after the read is the most expensive kind.

## 1. The substantive diff (a04 -> a05), four files; rename-only and digest-only lines are included as they appear
""")
parts.append('\n```diff\n' + ''.join(keep) + '```\n')
parts.append('\n## 2. Full a05 text of the files involved (line numbers added)\n')
for n in ('projection_vault.py', 'cl1307_keyan10/hp/controller.py', 'cl1307_keyan10/hp/workers.py', 'cl1307_hp_heldout/parent_r2.py', 'entry.py'):
    parts.append(code('guest: ' + n, g.read(n).decode()))
parts.append(code('host: cl1312_hp_origin/origin_outer.py', z.read('cl1312_hp_origin/origin_outer.py').decode()))
fdsrc = g.read('hp07_fd.py').decode().splitlines()
i = next(k for k, l in enumerate(fdsrc) if l.startswith('def attach('))
parts.append('\n### guest/host shared: hp07_fd.py from `def attach` to the end (a05 text, original line numbers)\n\n```python\n'
             + ''.join('%4d| %s\n' % (k + 1, l) for k, l in enumerate(fdsrc) if k >= i) + '```\n')
parts.append('\n## 3. Acceptance side: the block added to `parent29.fresh()` that checks the state a04 left behind\n')
parts.append(code('previous05.inc (inserted before the live GPU/memory checks; `read`, `private`, `need`, `BASE`, `U` are defined in parent29.py)',
                  (K / 'accept/previous05.inc').read_text(), 'text'))
parts.append('\nState a04 actually left on the host (read-only receipts, shortened):\n\n```text\n' + log(9876) + log(9878) + '```\n')
parts.append('\n## 4. Builder `make05.py` (PC side; builds the a05 archive from the a04 archive)\n')
parts.append(code('make05.py', (K / 'origin/make05.py').read_text(encoding='utf-8')))
parts.append('\nIts self-test (no rename, no edit) reproduced the a04 archive and its bindings byte for byte. Build output: guest members 55, changed 12; outer members 22, changed 16.\n')
parts.append('\n## 5. Synthetic evidence (real sandbox, real interpreter, real GPU; synthetic inputs, random weights, 2 windows per seed)\n')
parts.append(code('synthetic driver trio.py used for runs 9896 and 9897 (HOLD is False for 9896, True for 9897)', (K / 'synth/trio_k11_02.src').read_text(encoding='utf-8')))
parts.append('\nRun 9896 (save succeeds):\n\n```text\n' + log(9896) + '```\n\nRun 9897 (second seed save made to fail):\n\n```text\n' + log(9897) + '```\n')
parts.append('\nRun 9898 (the earlier author\'s administrative simulation of the order path on the a05 files, in a sandbox without /home):\n\n```text\n' + log(9898) + '```\n')
parts.append('\nRun 9899 (read-only precheck = the same `fresh()` checks as parent29.py, on the real host):\n\n```text\n' + log(9899) + '```\n')
parts.append("""
## 6. What the synthetic runs do NOT execute (declared gaps)

- `controller.consumed_scope` (where `Quiet` is created in the real run, using `sys.argv[2]` and `statv`), `parent_r2.Run.__init__` and `Run.start_cpu_only` (the two save calls with real objects), the `dispatch` loops and `entry.py` run only on real inputs. In the synthetic driver the holder is created by hand and the save calls are made by the driver.
- Real object sizes: about 4,800 windows per seed, frames of a few MB each, about 73 GB in total, on an ext4 hard disk volume with about 1.27 TB free. Time for the save is estimated at 30 to 45 minutes, not measured.
- The memory budget of the run is unchanged from a04 (the host must show about 112 GiB available at admission; total RAM about 125 GiB). The save adds page cache and dirty pages.

## 7. Questions

1. Fail-open: is there any path by which the projection save (creation in `consumed_scope`, `Quiet.shared/seed/confirm/leave/drop`, the edits in `parent_r2.py`, `workers.py`, `confirm_all_three_historical_checks`, `finally`) can raise into, hang, or change the behaviour or the recorded bytes of the existing flow? Consider exceptions raised while evaluating arguments, `BaseException` subclasses, `MemoryError`, the forked child's copy of the holder and its descriptor, `os.fsync` on a slow disk, the page cache and dirty pages from writing about 73 GB shortly before three children and GPU work start under a tight memory budget, and `Stage.write` reading every file back.
2. `cpu.closed`: in a04 the record was written by `put(self.fd,'cpu.closed',wire([...]))`. In a05 the bytes are built first, the seal runs, then `put` writes them. Can the seal change what is written or prevent it?
3. Host routine `bind_projection` inside `event()`: can it raise, block the handshake for long, or write something that a later step of the shown code would trip over? Is its check of the committed manifest against `cpu.closed` sound?
4. Variable A: any reason `TORCHINDUCTOR_CACHE_DIR` could alter numeric results or fail in a `--clearenv` sandbox with a private tmpfs /tmp? Any other lookup of the user name that torch 2.11 / numpy 2.2 would make later (weights load, CUDA init, cuDNN, `torch.load`) and that the synthetic run 9896 would not have reached?
5. `previous05.inc`: given the a04 state shown, would any line wrongly refuse (or wrongly accept)?
6. `make05.py`: any way the digest carry could leave an inconsistent pin that its closing checks would not catch?
7. Anything else that could stop a05 after the restricted read.
""")
packet = red(''.join(parts))
assert not any(a in packet for a, _ in RED)
instr = """You are an independent reviewer from a different model family than the author. Review the change set in the packet as a careful senior systems engineer would review a one-shot production change.

Rules:
- Judge only from the packet. Do not assume code that is not shown; if a judgement depends on code not shown, say so in the list at the end.
- A finding must name the file and line number(s) from the packet, quote the line, give a concrete sequence of events that leads to the failure, and propose the smallest fix.
- Severity: MUST (can stop, hang or corrupt the run, or wrongly refuse/accept at admission), SHOULD (real risk with low probability or a robustness gap), NOTE (style or minor).
- Do not pad. Do not restate the packet. No praise. If a question has no finding, answer it in one line.
- The fail-open requirement of the projection save is the main point: look for every way the save can break or slow the existing flow.

Output format, in Chinese (keep code identifiers in the original):
1. First line: 总判断：GO / GO-WITH-FIXES / NO-GO，and one sentence why.
2. Numbered findings, most severe first, each tagged MUST / SHOULD / NOTE.
3. Answers to the seven questions of section 7, one short paragraph each.
4. 无法从本包判断的事项 (what you could not judge from the packet).
"""
for n, s in (('PACKET_A05_XREVIEW.md', packet), ('INSTRUCTIONS_A05_XREVIEW.md', instr)):
    b = s.encode('utf-8')
    with (D / n).open('xb') as f:
        f.write(b)
    print(n, H(b), len(b))
