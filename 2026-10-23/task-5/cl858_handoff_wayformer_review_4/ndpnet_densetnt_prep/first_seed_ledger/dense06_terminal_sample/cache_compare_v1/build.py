"""Build isolated copies; never edit the production entry or bridge."""
from pathlib import Path
import ast, hashlib, json, difflib

ROOT = Path(__file__).parent
original = ROOT / 'original'
bundle = ROOT / 'bundle'
bundle.mkdir(exist_ok=False)

def replace(text, old, new):
    assert text.count(old) == 1, old
    return text.replace(old, new)

bridge = (original / 'scenario_to_m2i.py').read_text()
cache_class = '''class WindowHistoryCache:
    """History-only, one-window cache. Native encoders receive private copies."""
    def __init__(self, scene, actor_ids, center_id, anchor=20, horizon=60):
        assert anchor == 20 and horizon == 60 and len(actor_ids) == len(set(actor_ids))
        self.scene = scene
        self.center_id, self.anchor, self.horizon = center_id, anchor, horizon
        self.tracks = {t.id: t for t in scene.tracks}
        current = self.tracks[center_id].states[anchor]
        assert current.valid
        self.normalizer = utils.Normalizer(current.center_x, current.center_y, math.pi / 2 - current.heading)
        self.speed = math.hypot(current.velocity_x, current.velocity_y)
        self.slot = {track_id: i for i, track_id in enumerate(actor_ids)}
        self.state = np.zeros((len(actor_ids), anchor + 1, 7), np.float32)
        self.valid = np.zeros((len(actor_ids), anchor + 1), bool)
        self.types = np.asarray([self.tracks[i].object_type for i in actor_ids], np.int32)
        for i, track_id in enumerate(actor_ids):
            for j, value in enumerate(self.tracks[track_id].states[:anchor+1]):
                self.state[i, j] = (value.center_x, value.center_y, value.length, value.width,
                                    value.heading, value.velocity_x, value.velocity_y)
                self.valid[i, j] = value.valid
        self.state[:, :, :2] = utils_cython.get_normalized(self.state[:, :, :2], self.normalizer)
        for array in (self.state, self.valid, self.types):
            array.flags.writeable = False

    def take(self, scene, actor_ids, anchor, horizon):
        assert scene is self.scene and actor_ids[0] == self.center_id
        assert (anchor, horizon) == (self.anchor, self.horizon)
        slots = [self.slot[i] for i in actor_ids]
        # Advanced indexing returns independent arrays, preserving caller order.
        return self.state[slots].copy(), self.valid[slots].copy(), self.types[slots].copy()


'''
bridge = replace(bridge, 'def vector_input(', cache_class + 'def vector_input(')
bridge = replace(bridge, 'with_train_labels, map_fields=None):', 'with_train_labels, map_fields=None, history_cache=None):')
start = bridge.index('    tracks = {track.id: track for track in scene.tracks}', bridge.index('def vector_input'))
end = bridge.index('    actors, spans, _ =', start)
old_setup = bridge[start:end]
bridge = bridge[:start] + '    if history_cache is None:\n' + ''.join('    '+line+'\n' for line in old_setup.splitlines()) + '''    else:
        assert not with_train_labels
        state, valid, types = history_cache.take(scene, actor_ids, anchor, horizon)
        tracks = history_cache.tracks
        center = tracks[actor_ids[0]]
        current = center.states[anchor]
        normalizer = history_cache.normalizer
''' + bridge[end:]
bridge = replace(bridge, 'speed=math.hypot(current.velocity_x, current.velocity_y))',
                 'speed=math.hypot(current.velocity_x, current.velocity_y) if history_cache is None else history_cache.speed)')
(bundle / 'scenario_to_m2i_cached.py').write_text(bridge, encoding='utf-8')

base = (original / 'predict_ledger_133.py').read_text()
cached = replace(base, 'import scenario_to_m2i as bridge', 'import scenario_to_m2i_cached as bridge')
cached = replace(cached, 'scene=cls.FromString(raw);worldmap=bridge.roadgraph(scene)', '''scene=cls.FromString(raw);worldmap=bridge.roadgraph(scene)
                history_cache=bridge.WindowHistoryCache(scene,row['roster']+row['outside'],row['sdc_id'])
                # Independent reference: build directly from protobuf, not cache slots.
                reference_tracks={t.id:t for t in scene.tracks}
                reference={}
                for track_id in row['roster']+row['outside']:
                    track=reference_tracks[track_id]
                    expected=np.asarray([[(v.center_x,v.center_y,v.length,v.width,v.heading,v.velocity_x,v.velocity_y) for v in track.states[:21]]],np.float32)
                    expected[:,:,:2]=bridge.utils_cython.get_normalized(expected[:,:,:2],history_cache.normalizer)
                    reference[track_id]=(expected[0],np.asarray([v.valid for v in track.states[:21]]),track.object_type)''')
cached = replace(cached, 'bridge.vector_input(scene,roster,20,60,dargs,False,worldmap)',
                 'bridge.vector_input(scene,roster,20,60,dargs,False,worldmap,history_cache=history_cache)')
old_expected = '''                    tracks={t.id:t for t in scene.tracks}
                    expected=np.asarray([[ (v.center_x,v.center_y,v.length,v.width,v.heading,v.velocity_x,v.velocity_y) for v in tracks[i].states[:21]] for i in roster],np.float32)
                    expected[:,:,:2]=bridge.utils_cython.get_normalized(expected[:,:,:2],item['normalizer'])'''
cached = replace(cached, old_expected, '                    expected=np.stack([reference[i][0] for i in roster])')
cached = replace(cached, "[[v.valid for v in tracks[i].states[:21]] for i in roster]", "np.stack([reference[i][1] for i in roster])")
cached = replace(cached, "[tracks[i].object_type for i in roster]", "[reference[i][2] for i in roster]")
# This clean candidate is not installed in production.
(bundle / 'predict_ledger_cached.py').write_text(cached, encoding='utf-8')

def instrument(source):
    source = replace(source, 'import argparse,gzip,hashlib,io,json,math,os,sqlite3,sys',
                     'import argparse,gzip,hashlib,io,json,math,os,sqlite3,sys,time\nfrom probe import input_digest')
    source = replace(source, "args=ap.parse_args()", "args=ap.parse_args();main_started=time.perf_counter();timings=[];input_trace=[];window_timings=[]")
    source = replace(source, '    db=sqlite3.connect(args.output/', '''    assert args.rehearsal and args.model=='densetnt'
    assert len(rows)==1 and rows[0]['window_id']=='637f20cafde22ff8' and rows[0]['sdc_id']==2406
    torch.cuda.synchronize()
    actions_started=time.perf_counter()
    db=sqlite3.connect(args.output/''')
    source = replace(source, '        for row in rows:\n', '        for row in rows:\n            window_started=time.perf_counter()\n')
    source = replace(source, '            selected=actions(', "            window_timings.append(time.perf_counter()-window_started)\n            selected=actions(")
    source = replace(source, '            for key,roster,outgoing,incoming in selected:\n', '            for key,roster,outgoing,incoming in selected:\n                action_started=time.perf_counter()\n')
    source = replace(source, '                    try:item=bridge.vector_input', '                    prepare_started=time.perf_counter()\n                    try:item=bridge.vector_input')
    source = replace(source, '                    finally:bridge.utils_cython.get_agents=original', '                    finally:bridge.utils_cython.get_agents=original\n                    prepare_seconds=time.perf_counter()-prepare_started\n                    verify_started=time.perf_counter()')
    source = replace(source, '                    result=model([item],torch.device(args.device));xy=np.asarray(result[0][0]);scores=np.asarray(result[1][0])', '''                    verify_seconds=time.perf_counter()-verify_started
                    trace_started=time.perf_counter()
                    input_trace.append(dict(action=key,consumed=list(consumed),digest=input_digest(item,capture)))
                    trace_seconds=time.perf_counter()-trace_started
                    torch.cuda.synchronize();forward_started=time.perf_counter()
                    result=model([item],torch.device(args.device));xy=np.asarray(result[0][0]);scores=np.asarray(result[1][0])
                    torch.cuda.synchronize();forward_seconds=time.perf_counter()-forward_started''')
    source = replace(source, '                count+=1', '''                timings.append(dict(action=key,prepare_seconds=prepare_seconds,verify_seconds=verify_seconds,trace_seconds=trace_seconds,forward_seconds=forward_seconds,total_seconds=time.perf_counter()-action_started))
                count+=1''')
    source = replace(source, '    db.close()\n', '''    db.close()
    (args.output/'input_trace.json').write_text(json.dumps(input_trace,indent=2))
    (args.output/'timing.json').write_text(json.dumps(dict(window_prepare_seconds=window_timings,actions=timings,post_initialization_seconds=time.perf_counter()-actions_started,main_seconds=time.perf_counter()-main_started),indent=2))
''')
    return source

for name, source in [('predict_old_measured.py', base), ('predict_cached_measured.py', cached)]:
    (bundle/name).write_text(instrument(source),encoding='utf-8')
for name in ['shared_actions.py','registered_pool.py','scenario_descriptor_set.pb']:
    (bundle/name).write_bytes((original/name).read_bytes())
for p in bundle.glob('*.py'):
    ast.parse(p.read_text())
for name, a, b in [('entry.diff',base,cached),('bridge.diff',(original/'scenario_to_m2i.py').read_text(),bridge)]:
    (ROOT/name).write_text(''.join(difflib.unified_diff(a.splitlines(True),b.splitlines(True),fromfile='original',tofile='cached')),encoding='utf-8')
print(json.dumps({p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in bundle.iterdir()},indent=2))
