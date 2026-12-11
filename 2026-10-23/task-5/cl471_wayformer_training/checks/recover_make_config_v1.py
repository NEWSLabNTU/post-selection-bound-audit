"""CL471: rebuild the overwritten make_config.py (recorded SHA 5ccccfd9..., supplement 03 changed two places).  Writes a new file only if
the rebuilt bytes have exactly that SHA; otherwise writes nothing."""
import hashlib, pathlib
h = pathlib.Path(__file__).resolve().parent.parent
want = '5ccccfd9e6519081030d652e7e04001dff2fed62167ff223d7656329a62bf71f'
s = (h / 'remote/make_config.py').read_text(encoding='utf-8')
a = "ENTRY = kv.get('entry_dir', '/home/thsxw/wf_train/entry')  # CL471 supp03: entry_v2 for the DDP test\n"
b = "\nif kv.get('num_nodes'):  # CL471 supp03 (entry_v2 only)\n    f['num_nodes'] = int(kv['num_nodes'])"
assert s.count(a) == 1 and s.count(b) == 1
t = s.replace(a, "ENTRY = '/home/thsxw/wf_train/entry'\n").replace(b, '')
for eol in ('\n', '\r\n'):
    data = t.replace('\n', eol).encode('utf-8')
    got = hashlib.sha256(data).hexdigest()
    print('eol', repr(eol), got, 'MATCH' if got == want else '')
    if got == want:
        with open(h / 'remote/make_config_5ccccfd9_recovered.py', 'xb') as f:
            f.write(data)
        print('RECOVERED remote/make_config_5ccccfd9_recovered.py')
        break
else:
    print('NOT_RECOVERED')
