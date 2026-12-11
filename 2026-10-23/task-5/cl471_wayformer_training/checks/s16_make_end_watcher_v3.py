"""CL543 R5: build the v3 candidates from v2 (none is run).  Reason first: checks/s16_end_watcher_v3.reason.txt."""
import difflib
import hashlib
import pathlib

H = pathlib.Path(__file__).resolve().parent.parent


def build(src, dst, pairs):
    old = (H / src).read_bytes().decode('utf-8')
    new = old
    for a, b, count in pairs:
        assert new.count(a) == count, a
        new = new.replace(a, b)
    assert '\r' not in new
    with open(H / dst, 'x', encoding='utf-8', newline='\n') as f:
        f.write(new)
    d = difflib.unified_diff(old.splitlines(), new.splitlines(), src, dst, lineterm='', n=0)
    with open(H / ('records/%s.diff' % pathlib.PurePosixPath(dst).name), 'x', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(d) + '\n')
    print('CANDIDATE %s %s (not run)' % (hashlib.sha256(new.encode('utf-8')).hexdigest(), dst))
    return old, new


old, new = build('checks/s16_end_watcher_v2.sh', 'checks/s16_end_watcher_v3.sh', (
    ('s16_end_watcher_v2.sh', 's16_end_watcher_v3.sh', 1),
    ('''descendants() {  # one snapshot of every parent, then the tree below $1
  local d pp q again=1
  local -A parent=() inside=()
''', '''descendants() {  # one snapshot of every parent and start, then the tree below $1
  local d pp q line again=1
  local -a f
  local -A parent=() since=() inside=()
''', 1),
    ('''    [ -n "$pp" ] && parent[${d##*/}]=$pp
  done
  inside[$1]=1
''', '''    first "$d/stat" line
    read -r -a f <<< "$line"
    if [ -n "$pp" ] && [[ ${f[21]:-} =~ ^[0-9]+$ ]]; then parent[${d##*/}]=$pp; since[${d##*/}]=${f[21]}; fi
  done
  [ -n "${since[$1]:-}" ] || return 0
  inside[$1]=1
''', 1),
    # an orphan keeps its dead parent's number: a child cannot be older than its parent
    ('''[ -z "${inside[$q]:-}" ] && [ "$q" != "$$" ]; then''',
     '''[ -z "${inside[$q]:-}" ] && [ "$q" != "$$" ] && [ "${since[$q]}" -ge "${since[${parent[$q]}]}" ]; then''', 1),
))
assert new[new.index('main() {'):] == old[old.index('main() {'):]
print('MAIN_IDENTICAL True')

old, new = build('checks/s16_rehearse_end_watcher_v2.sh', 'checks/s16_rehearse_end_watcher_v3.sh', (
    ('s16_end_watcher_v2.sh', 's16_end_watcher_v3.sh', 2),
    ('s16_rehearse_end_watcher_v2.sh', 's16_rehearse_end_watcher_v3.sh', 1),
))
checks = lambda text: [x for x in text.split('\n') if x.startswith(('check ', 'if [ "$(printf'))]
assert checks(old) == checks(new) and len(checks(new)) == 8
print('EXPECTATIONS_IDENTICAL items=8')
