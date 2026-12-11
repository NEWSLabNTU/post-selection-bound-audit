date -Iseconds
H=/home/thsxw/cl417_exposure; E=/mnt/evo/thsxw/cl417_exposure/h5_trainorder; HH=$H/h5_trainorder_home
python3 - "$H" "$E" "$HH" <<'PYF'
import json, os, stat, sys
H, E, HH = sys.argv[1:]
roots = [r[0] for r in json.load(open(H + '/ctl/pull_roots_arg.json'))]
place = {}
for r in roots:
    where = [d for d in (E, HH) if os.path.isfile(os.path.join(d, r, '0.h5'))]
    if len(where) != 1 or not os.path.exists(H + '/ctl/ok_' + r):
        sys.exit('STOP: %s placement %s' % (r, where))
    place[r] = where[0]
for a in ('mx', 'my'):
    for r in roots:
        d = os.path.join(H, a, 'inputs/data/h5_trainorder', r)
        l = os.path.join(d, '0.h5')
        if os.path.lexists(l):
            sys.exit('STOP: link exists %s' % l)
        mode = stat.S_IMODE(os.stat(d).st_mode)
        os.chmod(d, mode | stat.S_IWUSR)
        os.symlink(os.path.join(place[r], r, '0.h5'), l)
        os.chmod(d, mode)
print('PLACEMENT ' + json.dumps(place, sort_keys=True))
print('evo_roots', sum(v == E for v in place.values()), 'home_roots', sum(v == HH for v in place.values()))
PYF
for a in mx my; do
  echo "$a seal_ok=$(cd $H/$a/inputs && sha256sum -c $H/ctl/SEAL_${a}_inputs.sha256 | grep -c ': OK$') links=$(find $H/$a/inputs -type l | wc -l) dangling=$(find $H/$a/inputs -xtype l | wc -l) writable=$(find $H/$a/inputs -perm /222 -not -type l | wc -l)"
done
(cd $E && stat -c '%s %Y %n' */0.h5; cd $HH && stat -c '%s %Y %n' */0.h5) | sort -k3 | sha256sum
