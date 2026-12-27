import zipfile
z = zipfile.ZipFile('D:/Codex/2026-10-23/task-5/cl1323_keyan10/work/WF21_tree.zip')
for n in z.namelist():
    if n.endswith('.py'):
        t = z.read(n).decode('utf-8', 'replace').splitlines()
        for i, x in enumerate(t, 1):
            if 'selected_ids' in x or 'has_annotation' in x or 'cv_pred' in x or 'gate_cv' in x or 'cv_state' in x:
                print(n, i, x.strip()[:200])
