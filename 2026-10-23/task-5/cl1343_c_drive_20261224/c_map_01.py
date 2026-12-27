"""Match each Claude Code transcript id of the C drive scan to a desktop session (research 11, 2026-12-24, PC only).
usage: python -I -B c_map_01.py <scan json> <session list json> <self transcript id> <self session id> <out tsv>
Reads only the scan's own json (sizes and times, c_scan_r2.py) and the session list returned by the app's list_sessions
tool (saved by this session at 00:51; no transcript content).  A transcript id is matched to the session whose working
folder encodes to the transcript's project folder and whose last activity time is nearest to the transcript's newest
file time; the gap and the gap of the second-nearest candidate are written, so a weak match can be seen.  The app's
list gives no transcript id: the match is by time only and is marked 'near' (gap at most 10 min, second at least
30 min), 'weak' otherwise.  This session's own pair is given on the command line.  Writes only the out tsv."""
import datetime
import json
import re
import sys


def enc(cwd):
    return re.sub(r'[^A-Za-z0-9]', '-', cwd)


def when(s):
    return datetime.datetime.fromisoformat(s.replace('Z', '+00:00')).timestamp()


def main():
    scan, lst, self_t, self_s, out = sys.argv[1:6]
    d = json.load(open(scan, encoding='utf-8'))
    p1 = {r['label']: r for r in d['pass1']['rows']}
    sessions = json.load(open(lst, encoding='utf-8'))
    for s in sessions:
        s['_t'] = when(s['lastActivityAt'])
        s['_p'] = enc(s['cwd'])
    lines = ['group\tid\tproject\tbytes_pass2\tdelta_bytes\tnewest\tsession\ttitle\tarchived\tgap_min\tsecond_gap_min\tmatch']
    for r in d['pass2']['rows']:
        if r['group'] not in ('claude-code-transcripts', 'claude-temp-sessions'):
            continue
        parts = r['label'].replace('/', '\\').split('\\')
        tid, proj = parts[-1], parts[-2]
        old = p1.get(r['label'])
        delta = r['bytes'] - old['bytes'] if old else 'new'
        newest = datetime.datetime.fromtimestamp(r['newest']).astimezone().isoformat(timespec='seconds') if r['newest'] else ''
        if tid == self_t:
            lines.append('\t'.join(map(str, (r['group'], tid, proj, r['bytes'], delta, newest, self_s, '(this session)',
                                             False, '', '', 'self'))))
            continue
        if r['group'] == 'claude-code-transcripts':
            cands = [s for s in sessions if s['_p'] == proj]
        else:
            cands = list(sessions)
        cands.sort(key=lambda s: abs(s['_t'] - r['newest']))
        if not cands or not r['newest']:
            lines.append('\t'.join(map(str, (r['group'], tid, proj, r['bytes'], delta, newest, '', '', '', '', '', 'none'))))
            continue
        g1 = abs(cands[0]['_t'] - r['newest']) / 60
        g2 = abs(cands[1]['_t'] - r['newest']) / 60 if len(cands) > 1 else float('inf')
        kind = 'near' if g1 <= 10 and g2 >= 30 else 'weak'
        lines.append('\t'.join(map(str, (r['group'], tid, proj, r['bytes'], delta, newest, cands[0]['sessionId'],
                                         cands[0]['title'], cands[0]['isArchived'], '%.1f' % g1, '%.1f' % g2, kind))))
    with open(out, 'x', encoding='utf-8') as f:
        f.write('\n'.join(lines) + '\n')
    print('rows', len(lines) - 1)


if __name__ == '__main__':
    main()
