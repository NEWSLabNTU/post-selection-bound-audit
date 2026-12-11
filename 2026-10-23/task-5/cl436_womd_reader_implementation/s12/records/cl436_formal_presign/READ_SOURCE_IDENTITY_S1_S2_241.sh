set -eu
/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B - <<'PY'
import base64
from datetime import datetime, timedelta, timezone
import gzip
from hashlib import sha256
import json
from pathlib import Path
import socket
import stat
import sys


ROOT = Path('/mnt/evo/thsxw/womd_eval/formal_v1')
SHARDS = (0, 3, 5, 16, 19, 26, 40, 49, 53, 57, 71, 74, 78, 81, 98, 124, 128, 133, 135, 143)
PINS = {
    'CONVERSION_SUMMARY.json': '789a5849bdbff178d0a7884d0359fa337d5846f829c935ca28531a237dc86c54',
    'DONE_conversion': '25352caded694c94edde6aecf203c9ef5ec92565050d2928a2ca89d7574ae694',
    'DONE_windows': 'cb0f3fdda9748fe544624e43f13aa6de7a3388118f62008592b02ffe5ff04a83',
    'stage0/windows.jsonl': '968ef87069c6d46ab80eb243a2455bc9d039feb2e36bc44fff555be407f15bac',
    'INPUT_PROCESS_ACCESS.jsonl': '598be7b7c8f9305ad8e5166bcd9bf127fd6b9c122cb1773fb24192451c229f70',
}
FIELDS = ('device', 'inode', 'size', 'ctime_ns', 'mtime_ns')
S1 = 'S1'
S2 = 'S2'


class Hold(Exception):
    def __init__(self, phase, check, expected, observed):
        self.evidence = {'phase': phase, 'check': str(check), 'expected': expected, 'observed': observed}


def require(ok, phase, check, expected, observed):
    if not ok:
        raise Hold(phase, check, expected, observed)


def stamp(path, expected_kind, phase):
    s = path.lstat()
    resolved = path.resolve(strict=True)
    predicate = stat.S_ISDIR if expected_kind == 'directory' else stat.S_ISREG
    require(resolved == path and predicate(s.st_mode), phase, path,
            {'path': str(path), 'kind': expected_kind}, {'resolved': str(resolved), 'mode': s.st_mode})
    return (s.st_dev, s.st_ino, s.st_size, s.st_ctime_ns, s.st_mtime_ns)


def metadata_leaf(path):
    stamp(path, 'regular_file', S1)
    return path.read_bytes()


def pinned(name):
    raw = metadata_leaf(ROOT/name)
    actual = sha256(raw).hexdigest()
    require(actual == PINS[name], S1, name, PINS[name], actual)
    return raw


def rows(raw):
    return [json.loads(line) for line in raw.splitlines() if line.strip()]


def encode(kind, doc):
    raw = (json.dumps(doc, ensure_ascii=True, sort_keys=True, separators=(',',':'))+'\n').encode()
    digest = sha256(raw).hexdigest()
    print(kind, digest, base64.b64encode(gzip.compress(raw,mtime=0)).decode(), flush=True)
    return digest


def ns(time_text):
    t = datetime.fromisoformat(time_text)
    require(t.tzinfo is not None, S2, 'producer time zone', 'explicit offset', time_text)
    elapsed = t - datetime(1970, 1, 1, tzinfo=timezone.utc)
    return ((elapsed.days * 86400 + elapsed.seconds) * 1_000_000 + elapsed.microseconds) * 1000


def early(path, kind, cutoff_ns):
    s = stamp(path, kind, S2)
    require(s[3] < cutoff_ns and s[4] < cutoff_ns, S2, path, {'mtime_and_ctime_strictly_before_ns': cutoff_ns},
            dict(zip(FIELDS, s)))
    return s


def main():
    host = socket.gethostname()
    require(host == 'newslab-server-241', S1, 'host', 'newslab-server-241', host)
    base = ROOT/'converted'
    stamp(base, 'directory', S1)
    conv = json.loads(pinned('CONVERSION_SUMMARY.json'))
    expected = {'shards': 20, 'scenarios': 5867, 'converted': 5867, 'failures': 0}
    got = {k: conv[k] for k in expected}
    require(got == expected, S1, 'registered conversion', expected, got)
    conv_pin, conv_name = pinned('DONE_conversion').decode().split()
    require((conv_name, conv_pin) == ('CONVERSION_SUMMARY.json', PINS['CONVERSION_SUMMARY.json']),
            S1, 'producer conversion pointer', PINS['CONVERSION_SUMMARY.json'], (conv_name, conv_pin))
    win = {line.split()[1]: line.split()[0] for line in pinned('DONE_windows').decode().splitlines()}
    require(win.get('stage0/windows.jsonl') == PINS['stage0/windows.jsonl'], S1,
            'producer census pointer', PINS['stage0/windows.jsonl'], win.get('stage0/windows.jsonl'))
    stage = rows(pinned('stage0/windows.jsonl'))
    by_id = {row['scenario_id']: str(row['sdc_id']) for row in stage}
    require(len(stage) == len(by_id) == 5867, S1, 'stage-0 cardinality', 5867, [len(stage), len(by_id)])

    locators, counts, shard_stats, seen_paths = {}, {}, {}, set()
    for number in SHARDS:
        shard = base/f'{number:05d}'
        stamp(shard, 'directory', S1)
        stats_raw = metadata_leaf(shard/'conversion_stats.json')
        stats = json.loads(stats_raw)
        identities = metadata_leaf(shard/'raw_identity.jsonl')
        identities_pin = sha256(identities).hexdigest()
        require(identities_pin == stats['raw_identity_sha256'], S1,
                shard/'raw_identity.jsonl', stats['raw_identity_sha256'], identities_pin)
        cohort = rows(identities)
        require(stats['shard'] == number and stats['converted'] == len(cohort) == stats['scenarios']
                and stats['failures'] == 0, S1, shard,
                {'shard':number,'scenarios_equals_converted':len(cohort),'failures':0},
                {k:stats[k] for k in ('shard','scenarios','converted','failures')})
        for row in cohort:
            sid, sdc = row['scenario_id'], str(row['sdc_id'])
            require(sid not in locators and by_id.get(sid) == sdc, S1, 'scene and SDC identity',
                    {'scenario_unique':True,'sdc_id':by_id.get(sid)}, {'scenario_id':sid,'sdc_id':sdc})
            named = row['converted_file']
            leaf = Path(named)
            require(leaf.parent == shard and leaf.suffix == '.pkl' and str(leaf) == named and named not in seen_paths,
                    S1, 'source path identity', str(shard)+'/one unique .pkl', named)
            stamp(leaf, 'regular_file', S1)
            track = row['track_id_counts']
            require(isinstance(track,dict) and bool(track) and track.get(sdc)==1 and
                    all(isinstance(k,str) and type(v) is int and v>0 for k,v in track.items()),
                    S1, 'raw Track ID counts', 'positive integer map with SDC once', {'scenario_id':sid})
            locators[sid] = {'path':named,'scenario_id':sid,'sdc_id':sdc}
            counts[sid] = track
            seen_paths.add(named)
        shard_stats[number] = {
            'conversion_stats_sha256':sha256(stats_raw).hexdigest(),
            'raw_identity_sha256':identities_pin,
            **{k:stats[k] for k in ('raw_bytes','scenarios','converted','failures','output_bytes','scenario_pickle_bytes')},
        }

    require(by_id.keys() == locators.keys(), S1, 'census coverage', len(by_id), len(locators))
    for key in ('raw_bytes','scenarios','converted','failures','output_bytes'):
        total = sum(s[key] for s in shard_stats.values())
        require(total == conv[key], S1, 'conversion summary '+key, conv[key], total)
    s1 = encode('S1_PASS', {'host':host, 'scope':'S1', 'root': str(base),
                            'source_pins':{k:v for k,v in PINS.items() if k!='INPUT_PROCESS_ACCESS.jsonl'},
                            'shard_stats':shard_stats,'locators_without_sha256':locators,'track_id_counts':counts})

    process_records = rows(pinned('INPUT_PROCESS_ACCESS.jsonl'))
    expected_sets = {str(base)+'/*/raw_identity.jsonl referenced converted_file ('+suffix+')'
                     for suffix in ('superset','native cache')}
    starts = [r for r in process_records if r['kind']=='start' and r['file_set'] in expected_sets]
    require({r['file_set'] for r in starts} == expected_sets, S2, 'first-read records',
            sorted(expected_sets), [r['file_set'] for r in starts])
    first = min(starts,key=lambda r:ns(r['time']))
    cutoff = ns(first['time'])
    print('S2_CUTOFF',json.dumps({'time':first['time'],'time_ns':cutoff,'pid':first['pid'],
                                 'file_set':first['file_set'],'record_sha256':PINS['INPUT_PROCESS_ACCESS.jsonl']},
                                sort_keys=True),flush=True)
    anchors = {str(base):early(base,'directory',cutoff)}
    for number in SHARDS:
        d = base/f'{number:05d}'
        anchors[str(d)] = early(d,'directory',cutoff)
        for leaf in (d/'raw_identity.jsonl',d/'conversion_stats.json'):
            anchors[str(leaf)] = early(leaf,'regular_file',cutoff)
    source_stats = {}
    by_shard = {number:[0,0] for number in SHARDS}
    for sid, row in locators.items():
        path = Path(row['path'])
        s = early(path,'regular_file',cutoff)
        source_stats[sid] = s
        aggregate = by_shard[int(path.parent.name)]
        aggregate[0] += 1
        aggregate[1] += s[2]
    for number, v in by_shard.items():
        want = [shard_stats[number]['converted'],shard_stats[number]['scenario_pickle_bytes']]
        require(v == want, S2, f'shard {number:05d} count and scene sizes', want, v)
    encode('S2_PASS', {'host':host,'scope':'S2','s1_sha256':s1,'cutoff_ns':cutoff,'cutoff_time':first['time'],
                       'sampled_at_taipei':datetime.now(timezone(timedelta(hours=8))).isoformat(timespec='seconds'),
                       'fields':FIELDS,'source_stats':source_stats,'anchors':anchors,'shard_counts_bytes':by_shard})


try:
    main()
except Hold as exc:
    print('HOLD',json.dumps(exc.evidence,sort_keys=True),flush=True)
    sys.exit(4)
PY
