"""Read-only C drive inventory for SUPP03 section 4 (research 11, 2026-12-24).  r2.

Supersedes c_scan.py (e5ecaf73...): there a folder excluded at the first level (kids()) was still measured, so the smoke
pass listed 19 browser-profile, key and credential folders.  Here such a folder is recorded with its own folder time only
and never listed.

Measures, twice and GAP seconds apart, the size (sum of st_size), file and folder counts and newest modification time
of the folders SUPP03 section 4 names: Claude and Claude Code data folders (each Claude Code transcript by its id), the
paging, swap and hibernation files, the restore-point store, and the Codex data and temp folders.  Also the C drive free
bytes before and after each pass.

Read-only by construction: os.scandir and DirEntry.stat(follow_symlinks=False) only (on Windows the size and time come
from the directory listing; no file is opened).  Reparse points (links, junctions) are not followed.  Folders that hold
SSH keys, credentials or browser profiles are not entered (EXCLUDED below); they are listed by name and folder time
only.  A folder that cannot be listed is reported as "no permission"; nothing is elevated.  vssadmin is called once in
list mode without elevation.  Writes only the two output files given on the command line.
usage: python -I -B c_scan.py OUT.json OUT.txt GAP_SECONDS"""
import datetime
import fnmatch
import json
import os
import shutil
import stat
import subprocess
import sys
import time

HOME = os.environ['USERPROFILE']
LOCAL = os.environ['LOCALAPPDATA']
ROAM = os.environ['APPDATA']
TEMP = os.environ['TEMP']
REPARSE = 0x400

# Never entered, wherever found.
EXCLUDE_ANY = {'.ssh', '.sandbox-secrets', 'Credentials', 'Protect', 'Vault'}
# Chromium / Electron browser-profile folders: never entered inside the desktop app roots and .codex\browser.
BROWSER = {'Partitions', 'Cache', 'Code Cache', 'GPUCache', 'DawnCache', 'DawnGraphiteCache', 'DawnWebGPUCache',
           'IndexedDB', 'Local Storage', 'Session Storage', 'Network', 'Service Worker', 'WebStorage', 'blob_storage',
           'Shared Dictionary', 'SharedStorage', 'databases', 'Cookies', 'GrShaderCache', 'ShaderCache',
           'Default'}
APP_ROOTS = [os.path.join(LOCAL, 'Claude'), os.path.join(LOCAL, 'Claude-Data'), os.path.join(LOCAL, 'Claude-3p'),
             os.path.join(ROAM, 'Claude'), os.path.join(LOCAL, 'Packages'), os.path.join(LOCAL, 'OpenAI')]


def is_app(path):
    p = os.path.normcase(path)
    return any(p.startswith(os.path.normcase(r) + os.sep) or p == os.path.normcase(r) for r in APP_ROOTS)


def excluded(path, name):
    if name in EXCLUDE_ANY:
        return 'credentials or keys'
    if name in BROWSER and is_app(path):
        return 'browser profile'
    if name == 'browser' and os.path.normcase(os.path.dirname(path)) == os.path.normcase(os.path.join(HOME, '.codex')):
        return 'browser profile'
    return None


def walk(path):
    """Size, counts, newest time of one folder (or file); no file opened."""
    r = dict(bytes=0, files=0, dirs=0, newest=0.0, newest_name='', denied=[], skipped=[], links=[])
    try:
        st = os.stat(path, follow_symlinks=False)
    except PermissionError:
        r['denied'].append(path)
        return r
    except FileNotFoundError:
        r['missing'] = True
        return r
    if not stat.S_ISDIR(st.st_mode):
        r.update(bytes=st.st_size, files=1, newest=st.st_mtime, newest_name=os.path.basename(path))
        return r
    stack = [path]
    while stack:
        d = stack.pop()
        try:
            it = os.scandir(d)
        except PermissionError:
            r['denied'].append(d)
            continue
        except OSError as e:
            r['denied'].append('%s (%s)' % (d, e.__class__.__name__))
            continue
        with it:
            for e in it:
                try:
                    s = e.stat(follow_symlinks=False)
                except OSError:
                    r['denied'].append(e.path)
                    continue
                if getattr(s, 'st_file_attributes', 0) & REPARSE:
                    r['links'].append(e.path)
                    continue
                if stat.S_ISDIR(s.st_mode):
                    why = excluded(e.path, e.name)
                    if why:
                        r['skipped'].append((e.path, why, s.st_mtime))
                        continue
                    r['dirs'] += 1
                    stack.append(e.path)
                else:
                    r['bytes'] += s.st_size
                    r['files'] += 1
                    if s.st_mtime > r['newest']:
                        r['newest'], r['newest_name'] = s.st_mtime, e.name
    return r


def children(path):
    try:
        with os.scandir(path) as it:
            return sorted((e.path for e in it), key=str.lower)
    except FileNotFoundError:
        return []
    except PermissionError:
        return None


NOT_LISTED = []


def targets():
    """(group, label, path) for every item measured; built fresh in each pass."""
    out = []
    del NOT_LISTED[:]

    def kids(group, root, label=None):
        c = children(root)
        if c is None:
            out.append((group, (label or root) + ' (no permission to list)', root))
            return
        for p in c:
            name = os.path.basename(p)
            why = excluded(p, name) if os.path.isdir(p) else None
            if why:
                NOT_LISTED.append((p, why, os.stat(p, follow_symlinks=False).st_mtime))
            else:
                out.append((group, p, p))

    # Claude Code (CLI) user folder; projects split by transcript id.
    cc = os.path.join(HOME, '.claude')
    for p in children(cc) or []:
        if os.path.basename(p) == 'projects':
            for proj in children(p) or []:
                ids = {}
                for q in children(proj) or []:
                    base = os.path.basename(q)
                    sid = base[:-6] if base.endswith('.jsonl') else base
                    ids.setdefault(sid, []).append(q)
                for sid, paths in sorted(ids.items()):
                    out.append(('claude-code-transcripts', proj + '\\' + sid, paths))
        else:
            out.append(('claude-code-user', p, p))
    for f in ('.claude.json', '.claude.json.backup'):
        out.append(('claude-code-user', os.path.join(HOME, f), os.path.join(HOME, f)))
    # Claude desktop app data.
    kids('claude-desktop', os.path.join(LOCAL, 'Claude'))
    cd = os.path.join(LOCAL, 'Claude-Data')
    for p in children(cd) or []:
        if os.path.isdir(p):
            kids('claude-desktop', p)
        else:
            out.append(('claude-desktop', p, p))
    kids('claude-desktop', os.path.join(LOCAL, 'Claude-3p'))
    kids('claude-desktop', os.path.join(LOCAL, 'claude-cli-nodejs'))
    kids('claude-desktop', os.path.join(ROAM, 'Claude'))
    pk = os.path.join(LOCAL, 'Packages', 'Claude_pzs8sxrjxfjjc')
    kids('claude-desktop', pk)
    # Claude temp folder: per session-hash folder, per transcript id inside; scratchpads per id; the rest by pattern.
    tc = os.path.join(TEMP, 'claude')
    sandbox, other_files = [], []
    for p in children(tc) or []:
        name = os.path.basename(p)
        if name == 's':
            for q in children(p) or []:
                out.append(('claude-temp-scratchpads', q, q))
        elif fnmatch.fnmatch(name, 'C--Users-12254-AppData-Local-Temp-claude-sandbox-status-*'):
            sandbox.append(p)
        elif len(name) == 16 and all(ch in '0123456789abcdef' for ch in name):
            for q in children(p) or []:
                out.append(('claude-temp-sessions', q, q))
        elif os.path.isdir(p):
            out.append(('claude-temp-other', p, p))
        else:
            other_files.append(p)
    out.append(('claude-temp-other', tc + '\\C--...-claude-sandbox-status-* (%d folders)' % len(sandbox), sandbox))
    out.append(('claude-temp-other', tc + '\\loose files (%d)' % len(other_files), other_files))
    # Codex.
    kids('codex-user', os.path.join(HOME, '.codex'))
    kids('codex-app', os.path.join(LOCAL, 'OpenAI'))
    for pkg in ('OpenAI.Codex_2p2nqsd0c76g0', 'OpenAI.CodexPrimaryRuntime.v26-1221-1159-0_3k8sg7r9htsxt'):
        kids('codex-app', os.path.join(LOCAL, 'Packages', pkg))
    groups = {}
    for p in children(TEMP) or []:
        name = os.path.basename(p)
        for pat in ('codex-artifact-session-*', 'codex-file-preview-*', 'codex-clipboard-*', 'codex-lean-gate-paper-*'):
            if fnmatch.fnmatch(name, pat):
                groups.setdefault(pat, []).append(p)
                break
        else:
            if name in ('codex', 'com.openai.sky.CUAService'):
                out.append(('codex-temp', p, p))
    for pat, paths in sorted(groups.items()):
        out.append(('codex-temp', TEMP + '\\' + pat + ' (%d items)' % len(paths), paths))
    return out


def measure(paths):
    if isinstance(paths, str):
        paths = [paths]
    tot = dict(bytes=0, files=0, dirs=0, newest=0.0, newest_name='', denied=[], skipped=[], links=[])
    for p in paths:
        r = walk(p)
        for k in ('bytes', 'files', 'dirs'):
            tot[k] += r[k]
        for k in ('denied', 'skipped', 'links'):
            tot[k] += r[k]
        if r['newest'] > tot['newest']:
            tot['newest'], tot['newest_name'] = r['newest'], r['newest_name']
    return tot


def system_items():
    out = {}
    with os.scandir('C:\\') as it:
        for e in it:
            if e.name.lower() in ('pagefile.sys', 'hiberfil.sys', 'swapfile.sys'):
                try:
                    s = e.stat(follow_symlinks=False)
                    out[e.name] = dict(bytes=s.st_size, mtime=s.st_mtime)
                except OSError as x:
                    out[e.name] = dict(error=x.__class__.__name__)
    try:
        with os.scandir('C:\\System Volume Information') as it:
            out['System Volume Information'] = dict(listed=sum(1 for _ in it))
    except PermissionError:
        out['System Volume Information'] = dict(error='no permission')
    try:
        v = subprocess.run(['vssadmin', 'list', 'shadowstorage'], capture_output=True, timeout=60)
        text = (v.stdout + v.stderr).decode('mbcs', 'backslashreplace')
        out['vssadmin list shadowstorage'] = dict(rc=v.returncode, text=text.strip()[:2000])
    except Exception as x:
        out['vssadmin list shadowstorage'] = dict(error=x.__class__.__name__)
    return out


def iso(t):
    return datetime.datetime.fromtimestamp(t).astimezone().isoformat(timespec='seconds') if t else ''


def one_pass():
    t0 = time.time()
    free0 = shutil.disk_usage('C:\\').free
    rows = []
    for group, label, paths in targets():
        r = measure(paths)
        rows.append(dict(group=group, label=label, **r))
    sysi = system_items()
    free1 = shutil.disk_usage('C:\\').free
    return dict(start=iso(t0), end=iso(time.time()), free_start=free0, free_end=free1, rows=rows, system=sysi,
                not_listed=[(p, why, iso(mt)) for p, why, mt in NOT_LISTED])


def main():
    out_json, out_txt, gap = sys.argv[1], sys.argv[2], int(sys.argv[3])
    for p in (out_json, out_txt):
        if os.path.lexists(p):
            raise SystemExit('HOLD output exists: ' + p)
    a = one_pass()
    print('pass 1', a['start'], a['end'], flush=True)
    time.sleep(gap)
    b = one_pass()
    print('pass 2', b['start'], b['end'], flush=True)
    with open(out_json, 'x', encoding='utf-8') as f:
        json.dump(dict(pass1=a, pass2=b, gap_s=gap), f, ensure_ascii=False, indent=1)
    first = {r['label']: r for r in a['rows']}
    lines = ['pass 1 %s .. %s free %d .. %d' % (a['start'], a['end'], a['free_start'], a['free_end']),
             'pass 2 %s .. %s free %d .. %d' % (b['start'], b['end'], b['free_start'], b['free_end']),
             'free change from pass-1 start to pass-2 end: %d bytes' % (b['free_end'] - a['free_start']),
             'group\tbytes_pass2\tdelta_bytes\tfiles\tnewest_pass2\tnewest_name\tdenied\tskipped\tlinks\tlabel']
    for r in sorted(b['rows'], key=lambda r: -r['bytes']):
        p1 = first.get(r['label'])
        d = r['bytes'] - p1['bytes'] if p1 else 'new'
        lines.append('%s\t%d\t%s\t%d\t%s\t%s\t%d\t%d\t%d\t%s' % (r['group'], r['bytes'], d, r['files'], iso(r['newest']),
                                                               r['newest_name'], len(r['denied']), len(r['skipped']),
                                                               len(r['links']), r['label']))
    gone = set(first) - {r['label'] for r in b['rows']}
    for g in sorted(gone):
        lines.append('gone_in_pass2\t%s\t%d' % (g, first[g]['bytes']))
    lines.append('SYSTEM pass1 ' + json.dumps(a['system'], ensure_ascii=False))
    lines.append('SYSTEM pass2 ' + json.dumps(b['system'], ensure_ascii=False))
    for path, why, mt in b['not_listed']:
        lines.append('NOT_ENTERED\t%s\t%s\t%s' % (why, mt, path))
    for r in b['rows']:
        for path, why, mt in r['skipped']:
            lines.append('NOT_ENTERED\t%s\t%s\t%s' % (why, iso(mt), path))
        for path in r['denied']:
            lines.append('NO_PERMISSION\t%s' % path)
        for path in r['links']:
            lines.append('LINK_NOT_FOLLOWED\t%s' % path)
    with open(out_txt, 'x', encoding='utf-8') as f:
        f.write('\n'.join(lines) + '\n')
    print('wrote', out_json, out_txt)


if __name__ == '__main__':
    main()
