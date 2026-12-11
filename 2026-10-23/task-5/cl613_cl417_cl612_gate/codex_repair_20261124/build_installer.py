"""r2 (supersedes build_installer_cl612.py, which stays with its record installer_01; review records/review_01, packages F6): installs
watch_241_v5r2.py (under that name) with the start scripts of the r3 packages, and four checks more: $H/ctl must be a folder and not a
link; each registered inputs folder must be a folder and not a link (cp -a of a link would copy the link and share v2's folder); the
tree of each input copy is taken with pipefail and its own exit status, so an unreadable file stops instead of dropping out of both sides;
and 15 s after the start the watcher's /proc entry must exist.  Everything else as below (read watch_241_v5r2.py for watch_241_v5.py).

CL612 section 3.3: build install_watch5_241.sh, the one-shot installer of watcher v5 with the four CL612 start scripts, in the layout of the
(void) v4 installer.  PREPARED ONLY: it may be sent only under the lead's release, by the route the release names.

What the installer does on 241, in order (each step stops on failure and starts nothing):
  1  nvidia-smi first; priority 0; the watch folder, a running watcher, and every target folder (mx_r3, my_r3, smoke/my_r3_b2, smoke/my_r3_b3)
     must be absent; the arms' registered inputs (mx_r2/inputs, my_r2/inputs) must exist;
  2  space: the free bytes on /home must hold both input copies, two 4 GiB quotas and the 150 GB floor;
  3  inputs: mx_r3/inputs and my_r3/inputs are copies (cp -a: symlinks stay links with their /mnt/evo targets) of the registered ones, and
     each copy's tree (type, path, link target) and the SHA-256 of every regular file are compared with the original;
  4  the watch folder: the four start scripts, watcher v5 and SCRIPT_SHA256.json are written and checked by SHA, made read-only; release/
     stays writable for the lead's release lines;
  5  watcher v5 dry run, then started detached (nohup setsid), its pid and first state printed.  The watcher starts nothing until v2 has
     finished and gone AND the release line for v3 is present (watch_241_v5.py docstring).
Writes nothing else.  The builder prints which ssh_log.py DENY words the installer carries (it does: the MPS name in every start script
and in the watcher, and os.kill in the watcher's start-check stop, both as in the v4 package); a route is the lead's (as for v4).

usage: python -I -B build_installer_cl612.py PACKAGE_OUT_ROOT OUT_DIR"""
import hashlib, importlib.util, json, os, sys

C = 'D:/Codex/2026-10-23/task-5/cl417_exposure_retraining/'
G = os.path.dirname(os.path.abspath(__file__))
WRAPPER = 'D:/Codex/2026-10-23/task-5/cl131_post_seed2_tools/phase_b/ssh_log.py'
BUSDIR = '00000000_04_00.0'
RUNS = ('cl417-mx-s20261007-v3', 'cl417-my-smokeb2-s20261007-v3', 'cl417-my-smokeb3-s20261007-v3', 'cl417-my-s20261007-v3')
sha = lambda b: hashlib.sha256(b).hexdigest()
pkg_root, out_dir = sys.argv[1:3]
scripts = {}
for rid in RUNS:
    old = open(os.path.join(pkg_root, '241', BUSDIR, rid, 'start_241.sh'), 'rb').read()
    bus_guard = next(line for line in old.splitlines(keepends=True) if line.startswith(b'if [ "$bus" != "$want" ]'))
    arithmetic = b'free=$((total - used));'
    if old.count(bus_guard) != 1 or old.count(arithmetic) != 1:
        raise ValueError('card check differs: ' + rid)
    numeric_guard = (b'if ! [[ "$used" =~ ^[0-9]+$ && "$total" =~ ^[0-9]+$ ]]; then '
                     b'echo "STOP: invalid GPU memory counters"; echo "=== end"; exit 3; fi\n')
    scripts[rid] = old.replace(bus_guard, b'').replace(arithmetic, bus_guard + numeric_guard + b'free=$((10#$total - 10#$used));')
watcher = open(os.path.join(G, 'watch_241_v5r3.py'), 'rb').read()
WNAME = 'watch_241_v5r3.py'
pins = {'%s/%s/start_241.sh' % (BUSDIR, rid): sha(data) for rid, data in scripts.items()}
pins_bytes = (json.dumps(pins, indent=1, sort_keys=True) + '\n').encode('ascii')
for rid, data in scripts.items():
    for line in data.decode('ascii').split('\n'):
        if line.startswith('CL612_') and line.endswith('_EOF'):
            sys.exit('STOP: a start script contains a line that would end the installer here-document: %s' % line)
L = ['#!/usr/bin/env bash',
     '# CL612: install and start watcher v5 (v3, then M_Y, on GPU1; each arm only after the lead\'s release line).  One-shot; plain text.',
     '# NOT TO BE SENT before the lead\'s release names its SHA-256 and its route.  Writes only the folders named below.',
     'nvidia-smi --query-gpu=index,pci.bus_id,memory.used,memory.total --format=csv,noheader || { echo "STOP: nvidia-smi"; echo "=== end"; exit 3; }',
     'set -u', 'set -C', 'export LC_ALL=C', 'date -Is',
     'H=/home/thsxw/cl417_exposure', 'W=/home/thsxw/cl417_exposure/ctl/watch5',
     'stop() { echo "STOP: $*"; echo "=== end"; exit 3; }',
     '[ "$(nice)" = 0 ] || stop "priority is not 0"',
     '[ ! -e "$W" ] || stop "$W exists"',
     'if pgrep -u "$(id -un)" -f watch_241 > /dev/null; then stop "a watcher is running"; fi',
     'for p in mx_r3 my_r3 smoke/my_r3_b2 smoke/my_r3_b3; do [ ! -e "$H/$p" ] || stop "$p exists"; done',
     '[ -d "$H/ctl" ] && [ ! -L "$H/ctl" ] || stop "$H/ctl is not a folder"',
     'for p in mx_r2/inputs my_r2/inputs; do [ -d "$H/$p" ] && [ ! -L "$H/$p" ] || stop "$p is not a folder (or is a link)"; done',
     'echo "=== space"',
     'NEED=$(du -s -B1 --apparent-size "$H/mx_r2/inputs" "$H/my_r2/inputs" < /dev/null | awk \'{s+=$1} END {print s}\')',
     'AVAIL=$(df -B1 --output=avail /home/thsxw < /dev/null | tail -1 | tr -d \' \')',
     'echo "inputs_bytes=$NEED avail=$AVAIL"',
     '[ -n "$NEED" ] && [ -n "$AVAIL" ] && [ $((AVAIL - NEED - 2 * 4294967296)) -ge 150000000000 ] || stop "space"',
     'echo "=== inputs"',
     'tree_of() { ( set -o pipefail; cd "$1" && find . -printf \'%y %p %l\\n\' | LC_ALL=C sort && find . -type f -exec sha256sum {} + | LC_ALL=C sort ) < /dev/null; }',
     'mkdir "$H/mx_r3" "$H/my_r3" || stop "mkdir arm folders"',
     'cp -a "$H/mx_r2/inputs" "$H/mx_r3/inputs" < /dev/null || stop "copy mx inputs"',
     'cp -a "$H/my_r2/inputs" "$H/my_r3/inputs" < /dev/null || stop "copy my inputs"',
     'for a in mx my; do TA=$(tree_of "$H/${a}_r2/inputs") || stop "tree of ${a}_r2/inputs"; TB=$(tree_of "$H/${a}_r3/inputs") || stop "tree of ${a}_r3/inputs"; '
     '[ "$TA" = "$TB" ] || stop "${a}_r3/inputs differs from ${a}_r2/inputs"; '
     'echo "${a}_r3/inputs equals ${a}_r2/inputs: $(printf \'%s\\n\' "$TB" | grep -c .) lines"; done',
     'echo "=== watch folder"',
     'mkdir "$W" "$W/release" "$W/scripts" "$W/scripts/%s" || stop "mkdir watch"' % BUSDIR]
for rid in RUNS:
    L.append('mkdir "$W/scripts/%s/%s" || stop "mkdir %s"' % (BUSDIR, rid, rid))
for i, rid in enumerate(RUNS):
    tag = 'CL612_START_%d_EOF' % i
    L.append("cat > \"$W/scripts/%s/%s/start_241.sh\" <<'%s'\n%s%s" % (BUSDIR, rid, tag, scripts[rid].decode('ascii'), tag))
L.append("cat > \"$W/%s\" <<'CL612_WATCH_EOF'\n%sCL612_WATCH_EOF" % (WNAME, watcher.decode('ascii')))
L.append("cat > \"$W/SCRIPT_SHA256.json\" <<'CL612_PINS_EOF'\n%sCL612_PINS_EOF" % pins_bytes.decode('ascii'))
want = {WNAME: sha(watcher), 'SCRIPT_SHA256.json': sha(pins_bytes)}
want.update({'scripts/' + rel: h for rel, h in pins.items()})
L.append("WANT=$(cat <<'CL612_INSTALLED_EOF'\n%sCL612_INSTALLED_EOF\n)" % ''.join('%s  %s\n' % (want[n], n) for n in sorted(want)))
L += ['( cd "$W" && printf \'%s\\n\' "$WANT" | sha256sum -c --quiet - ) || stop "installed bytes differ"',
      'echo "installed %d files as bound"' % len(want),
      'chmod -R a-w "$W/scripts" "$W/%s" "$W/SCRIPT_SHA256.json" || stop "chmod"' % WNAME,
      'python3 -B -I "$W/%s" "$W" --dry 2>&1 | tail -4' % WNAME,
      '[ "${PIPESTATUS[0]}" = 0 ] || stop "dry run"',
      'cd "$W" || stop "cd"',
      'nohup setsid python3 -B -I "$W/%s" "$W" > "$W/watch.out" 2> "$W/watch.err" < /dev/null &' % WNAME,
      'WP=$!', 'echo "$WP" > "$W/watch.pid"', 'echo "watch_pid=$WP"', 'sleep 15',
      '[ -d "/proc/$WP" ] || { echo "STOP: the watcher is not running 15 s after its start"; tail -c 600 "$W/watch.err"; echo "=== end"; exit 3; }',
      'echo "watch_priority=$(ps -o ni= -p "$WP" | tr -d \' \')"', 'cat "$W/state.json"', 'echo', 'cat "$W/watch.log"', 'tail -c 600 "$W/watch.err"', 'echo "=== end"']
text = '\n'.join(L) + '\n'
data = text.encode('ascii')
spec = importlib.util.spec_from_file_location('ssh_log', WRAPPER)
Wm = importlib.util.module_from_spec(spec)
spec.loader.exec_module(Wm)
deny = sorted(set(m.group(0) for m in Wm.DENY.finditer(text)))
rms = Wm.RM.findall(text)
os.makedirs(out_dir)
for rid, blob in scripts.items():
    folder = os.path.join(out_dir, 'scripts', BUSDIR, rid)
    os.makedirs(folder)
    with open(os.path.join(folder, 'start_241.sh'), 'xb') as f:
        f.write(blob)
for name, blob in (('install_watch5_241.sh', data), ('SCRIPT_SHA256.json', pins_bytes)):
    with open(os.path.join(out_dir, name), 'xb') as f:
        f.write(blob)
for n in sorted(want):
    print('INSTALLED %s %s' % (want[n], n))
print('PINS %s' % sha(pins_bytes))
print('WRAPPER_RULES deny=%s rm=%s (the deny words are the MPS name and os.kill, as in the v4 package: the route is the lead\'s)' % (deny, rms))
print('INSTALLER %s bytes=%d sha256=%s' % (os.path.join(out_dir, 'install_watch5_241.sh'), len(data), sha(data)))
