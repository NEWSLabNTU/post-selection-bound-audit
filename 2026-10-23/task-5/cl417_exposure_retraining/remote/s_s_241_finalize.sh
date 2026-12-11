date -Iseconds
H=/home/thsxw/cl417_exposure; E=/mnt/evo/thsxw/cl417_exposure/h5_trainorder; HH=$H/h5_trainorder_home
ls $H/ctl | grep -E '^(pull|ok_)' | tr '\n' ' '; echo
[ -e $H/ctl/pull.failed ] || [ -e $H/ctl/pull_home.failed ] && { echo "STOP: a pull failed"; exit 3; }
[ -e $H/ctl/pull_home.done ] || { echo "STOP: /home pull not done"; exit 3; }
python3 - "$H" "$E" "$HH" <<'PYF'
import json, os, sys
H, E, HH = sys.argv[1:]
roots = [r[0] for r in json.load(open(H + '/ctl/pull_roots_arg.json'))]
place = {}
for r in roots:
    if not os.path.exists(H + '/ctl/ok_' + r):
        sys.exit('STOP: %s has no ok marker' % r)
    where = [d for d in (E, HH) if os.path.isfile(os.path.join(d, r, '0.h5'))]
    if len(where) != 1:
        sys.exit('STOP: %s found in %s' % (r, where))
    place[r] = where[0]
for a in ('mx', 'my'):
    for r in roots:
        d = os.path.join(H, a, 'inputs/data/h5_trainorder', r)
        l = os.path.join(d, '0.h5')
        if os.path.lexists(l):
            sys.exit('STOP: link exists %s' % l)
        os.symlink(os.path.join(place[r], r, '0.h5'), l)
print('PLACEMENT ' + json.dumps(place, sort_keys=True))
print('evo_roots', sum(1 for v in place.values() if v == E), 'home_roots', sum(1 for v in place.values() if v == HH))
PYF
for a in mx my; do
  echo "$a seal_ok=$(cd $H/$a/inputs && sha256sum -c $H/ctl/SEAL_${a}_inputs.sha256 | grep -c ': OK$') links=$(find $H/$a/inputs -type l | wc -l) dangling=$(find $H/$a/inputs -xtype l | wc -l)"
  chmod -R a-w $H/$a/inputs; echo "$a writable_left=$(find $H/$a/inputs -perm /222 -not -type l | wc -l)"
done
chmod -R a-w $E $HH 2>/dev/null; echo "data writable_left=$(find $E $HH -perm /222 -type f | wc -l)"
(cd $E && stat -c '%s %Y %n' */0.h5; cd $HH && stat -c '%s %Y %n' */0.h5) | sort -k3
df -B1 /mnt/evo /home | tail -2
