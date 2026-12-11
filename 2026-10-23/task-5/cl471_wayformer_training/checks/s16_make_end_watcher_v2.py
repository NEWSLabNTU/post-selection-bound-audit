"""CL543 R5: build the ending script v2 and its rehearsal v2 as candidates (not run).  Reason first: checks/s16_end_watcher_v2.reason.txt."""
import difflib
import hashlib
import pathlib

H = pathlib.Path(__file__).resolve().parent.parent
HELPERS = r'''refuse() { echo "REFUSED $*"; exit 3; }
first() { local v=; IFS= read -r v 2> /dev/null < "$1"; printf -v "$2" '%s' "$v"; }
HZ=$(getconf CLK_TCK)
BTIME=
while read -r key value; do if [ "$key" = btime ]; then BTIME=$value; fi; done < /proc/stat
ticks() {
  local line
  local -a f
  first "/proc/$1/stat" line
  read -r -a f <<< "$line"
  echo "${f[21]:-}"
}
born() {
  local t
  t=$(ticks "$1")
  [[ $t =~ ^[0-9]+$ && $BTIME =~ ^[0-9]+$ && $HZ =~ ^[1-9][0-9]*$ ]] || return 1
  echo $(( BTIME + t / HZ ))
}
show() {
  local q=$1 win pp line part c='' at=''
  local -a f
  first "/proc/$q/winpid" win
  first "/proc/$q/ppid" pp
  first "/proc/$q/stat" line
  read -r -a f <<< "$line"
  if [[ ${f[21]:-} =~ ^[0-9]+$ ]]; then printf -v at '%(%Y-%m-%dT%H:%M:%S%z)T' $(( BTIME + f[21] / HZ )); fi
  while IFS= read -r -d '' part; do c="$c$part "; done 2> /dev/null < "/proc/$q/cmdline"
  echo "PROC msys=$q winpid=$win parent=$pp start=$at cmd=[${c:0:200}]"
}
table() {
  local d
  echo "PROCESS_LIST_$1 $(date -Iseconds)"
  for d in /proc/[0-9]*; do show "${d##*/}"; done
  echo "PROCESS_LIST_$1_END"
}
descendants() {  # one snapshot of every parent, then the tree below $1
  local d pp q again=1
  local -A parent=() inside=()
  for d in /proc/[0-9]*; do
    first "$d/ppid" pp
    [ -n "$pp" ] && parent[${d##*/}]=$pp
  done
  inside[$1]=1
  while [ "$again" = 1 ]; do
    again=0
    for q in "${!parent[@]}"; do
      if [ -n "${inside[${parent[$q]}]:-}" ] && [ -z "${inside[$q]:-}" ] && [ "$q" != "$$" ]; then
        inside[$q]=1
        again=1
        echo "$q"
      fi
    done
  done
}

'''


def save(src, dst, new):
    assert '\r' not in new
    with open(H / dst, 'x', encoding='utf-8', newline='\n') as f:
        f.write(new)
    old = (H / src).read_bytes().decode('utf-8')
    d = difflib.unified_diff(old.splitlines(), new.splitlines(), src, dst, lineterm='', n=0)
    with open(H / ('records/s16_%s.diff' % pathlib.PurePosixPath(dst).name), 'x', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(d) + '\n')
    print('CANDIDATE %s %s (not run)' % (hashlib.sha256(new.encode('utf-8')).hexdigest(), dst))


old = (H / 'checks/s16_end_watcher_v1.sh').read_bytes().decode('utf-8')
a, b = old.index('refuse() {'), old.index('main() {')
new = old[:a] + HELPERS + old[b:]
new = new.replace('checks/s16_end_watcher_v1.sh inspect|end', 'checks/s16_end_watcher_v2.sh inspect|end')
assert new[new.index('main() {'):] == old[b:]
save('checks/s16_end_watcher_v1.sh', 'checks/s16_end_watcher_v2.sh', new)
print('MAIN_IDENTICAL True')

old = (H / 'checks/s16_rehearse_end_watcher_v1.sh').read_bytes().decode('utf-8')
new = old
for x, y in (
    ('rehearsal of s16_end_watcher_v1.sh', 'rehearsal of s16_end_watcher_v2.sh'),
    ('# usage: bash checks/s16_rehearse_end_watcher_v1.sh', '# usage: bash checks/s16_rehearse_end_watcher_v2.sh'),
    ('( sleep 301; : ) &', '( sleep 2999; : ) &'),
    ('while true; do sleep 300; done', 'while true; do sleep 2998; done'),
    ('sleep 400 > /dev/null 2>&1 < /dev/null &\nBY=$!\n',
     'sleep 3000 > /dev/null 2>&1 < /dev/null &\nBY=$!\nBY_TICKS=$(awk \'{print $22}\' "/proc/$BY/stat")\n'),
    ('E="$H/checks/s16_end_watcher_v1.sh"', 'E="$H/checks/s16_end_watcher_v2.sh"'),
    ('kill -TERM "$BY"\n', '[ -d "/proc/$BY" ] && [ "$(awk \'{print $22}\' "/proc/$BY/stat")" = "$BY_TICKS" ] && kill -TERM "$BY"\n'),
):
    assert new.count(x) == 1, x
    new = new.replace(x, y)
checks = lambda text: [x for x in text.split('\n') if x.startswith(('check ', 'if [ "$(printf'))]
assert checks(old) == checks(new) and len(checks(old)) == 8
save('checks/s16_rehearse_end_watcher_v1.sh', 'checks/s16_rehearse_end_watcher_v2.sh', new)
print('EXPECTATIONS_IDENTICAL items=8')
