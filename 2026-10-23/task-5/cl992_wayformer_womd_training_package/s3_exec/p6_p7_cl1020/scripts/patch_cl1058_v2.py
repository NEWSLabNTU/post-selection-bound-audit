"""Version 2 of the CL1058 files.  Reason: `tmux has-session -t NAME` also finds a session whose name begins with NAME (records/TMUX_PREFIX_241.txt).
In rehearsal 02 the step's own session ...s07_later_from_ledger was taken for the waiter's ...s07_later, and nothing was armed.
1 the tool asks for the exact name; 2 the step is called ...noise_from_ledger, so the names do not begin alike either;
3 scenario fd keeps a second session beginning with ...s07_main, as when all three released steps are sent together.  No check is changed."""
from pathlib import Path
H = Path(__file__).resolve().parents[1]
for name, changes in {
    'scripts/patch_later_release.py': [(1, "    (1, 'seed(target, *sys.argv[2:8])'", "    (1, 'tmux has-session -t {session} ', \"tmux has-session -t '={session}' \"),\n    (1, 'seed(target, *sys.argv[2:8])'")],
    'code/cl1058/make_cl1058.py': [(1, "'s%s_later_from_ledger' % ss", "'s%s_noise_from_ledger' % ss")],
    'code/cl1058_rehearsal/rehearse_cl1058.py': [
        (1, "('s%s_later_from_ledger' % ss)", "('s%s_noise_from_ledger' % ss)"), (1, "'s07_later_from_ledger'", "'s07_noise_from_ledger'"), (1, "'s%s_later_from_ledger/release/", "'s%s_noise_from_ledger/release/"),
        (1, "    s.steps('07', (1, 2))\n", "    subprocess.run(['tmux', 'new-session', '-d', '-s', s.session + 's07_main_first_stand_in', 'sleep 90'], check=True)      # in place of the third step's session\n    s.steps('07', (1, 2))\n")],
}.items():
    f = H / name
    t = f.read_bytes().decode()
    for n, old, new in changes:
        assert t.count(old) == n, (name, t.count(old), old)
        t = t.replace(old, new)
    f.write_bytes(t.encode())
    print(name)
