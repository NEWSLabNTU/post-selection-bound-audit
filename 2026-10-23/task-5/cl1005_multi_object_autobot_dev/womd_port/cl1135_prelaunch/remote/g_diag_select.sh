date -Iseconds
/usr/bin/python3 -I -S -B - <<'PY'
import json, os, collections
T='/mnt/evo/thsxw/womd_train/converted_v2'
for s in ('00008','00020'):
    c=collections.Counter(); ex=None; heads=collections.Counter()
    for l in open('%s/%s/raw_identity.jsonl'%(T,s)):
        r=json.loads(l); cf=r.get('converted_file') or ''; rp=os.path.realpath(cf)
        c['rows']+=1; c['file_exists']+=os.path.isfile(cf); c['sdc_type_1']+=int(r.get('sdc_type',0))==1; c['current_valid']+=bool(r.get('sdc_current_valid'))
        heads[(os.path.dirname(cf), os.path.dirname(rp))]+=1
        ex=ex or (cf, rp)
    print(s, dict(c)); print('  first converted_file', ex[0]); print('  its realpath       ', ex[1]); print('  folders', dict(heads))
for p in ('/mnt/evo/thsxw/womd_train','/mnt/evo/thsxw/womd_train/converted_v2','/mnt/evo/thsxw/womd_train/converted_v2/00008'):
    print(p, '->', os.path.realpath(p), 'link' if os.path.islink(p) else '')
PY
echo "=== end"
