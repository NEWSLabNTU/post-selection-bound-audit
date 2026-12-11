"""Bound source observer; copies actual locals, never replaces arrays or sorting."""
import ast
import hashlib
import sys
from pathlib import Path
from h5_contract import BASE_SHA, Rejected, encoded, sha

AGENT_FIELDS = ('obj_trajs', 'obj_trajs_mask', 'obj_trajs_pos', 'obj_trajs_last_pos',
                'obj_trajs_future_state', 'obj_trajs_future_mask')
LOCALS = ('obj_trajs_data', 'obj_trajs_mask', 'obj_trajs_pos', 'obj_trajs_last_pos',
          'obj_trajs_future_state', 'obj_trajs_future_mask')

def fingerprint(value):
    """Lossless bounded descriptors, not JSON dumping numeric input arrays."""
    import numpy as np
    if isinstance(value, (str, np.str_)): return {'text': str(value)}
    if isinstance(value, (bytes, np.bytes_)): return {'text': bytes(value).decode('utf-8')}
    if hasattr(value, 'device') and hasattr(value, 'detach'):
        if value.device.type != 'cpu': raise Rejected('non-CPU native reader output')
        value = value.detach().numpy()
    if isinstance(value, (np.ndarray, np.generic)):
        a = np.asarray(value)
        if a.dtype.kind not in 'biufSU': raise Rejected('unsupported native value dtype')
        if a.shape == () and a.dtype.kind in 'SU': return fingerprint(a.item())
        return {'dtype': a.dtype.str, 'shape': list(a.shape),
                'sha256_C': hashlib.sha256(a.tobytes(order='C')).hexdigest()}
    if type(value) in (int, bool, float): return fingerprint(np.asarray(value))
    if value is None: raise Rejected('None is not a native H5 value')
    if isinstance(value, dict): return {k:fingerprint(v) for k,v in sorted(value.items())}
    if isinstance(value, (list, tuple)): return [fingerprint(v) for v in value]
    raise Rejected('unsupported native descriptor type: ' + type(value).__name__)

def verify_target(row):
    slots = row['slots']; c = row['returned_center_index']
    if len(slots) != 15 or [s['slot'] for s in slots] != list(range(15)):
        raise Rejected('AutoBot 15-slot schema')
    ids = []
    for s in slots:
        if s['padding']:
            if any(s[k] is not None for k in ('agent_id','original_index','filtered_index')):
                raise Rejected('padding identity must be null')
        else:
            if type(s['agent_id']) is not str or not s['agent_id']: raise Rejected('real slot ID')
            ids.append(s['agent_id'])
    if len(ids) != len(set(ids)): raise Rejected('duplicate real slot identity')
    if type(c) is not int or not 0 <= c < 15 or slots[c]['padding'] or slots[c]['agent_id'] != row['target_id']:
        raise Rejected('native center identity mismatch; no slot correction allowed')

class NativeIdentity:
    def __init__(self, base_class, source, scene, limits):
        self.source = Path(source); self.scene, self.limits = scene, limits
        if sha(self.source) != BASE_SHA: raise Rejected('observer source is not frozen BaseDataset')
        tree = ast.parse(self.source.read_bytes())
        cls = next(n for n in tree.body if isinstance(n, ast.ClassDef) and n.name == 'BaseDataset')
        names = ('preprocess','trajectory_filter','process','get_agent_data','postprocess')
        self.nodes = {n.name:n for n in cls.body if isinstance(n, ast.FunctionDef) and n.name in names}
        self.codes = {}
        for name in names:
            node = self.nodes[name]; code = getattr(base_class,name).__code__
            if Path(code.co_filename) != self.source or code.co_firstlineno != node.lineno:
                raise Rejected('native observer code identity: '+name)
            self.codes[code] = name
        body = self.nodes['get_agent_data'].body
        sort = [i for i,n in enumerate(body) if isinstance(n,ast.Assign) and
            any(isinstance(t,ast.Name) and t.id == 'topk_idxs' for t in n.targets) and
            any(isinstance(x,ast.Attribute) and x.attr == 'argsort' for x in ast.walk(n))]
        if len(sort) != 1: raise Rejected('unique native sort call required')
        self.after_sort = body[sort[0]+1].lineno
        self.calls = {n:0 for n in names}; self.done = set(); self.error = None
        self.copy_bytes = 0; self.rows = {}; self.post_records = {}; self.sorted = False
        self.evidence = {'source_sha256':BASE_SHA,'sort_observation_line':self.after_sort,
                         'algorithm_changed':False,'locals_written':False}

    def copy(self, value):
        import numpy as np
        if type(value) is not np.ndarray or value.dtype.kind not in 'biuf': raise Rejected('observer numeric type')
        self.copy_bytes += value.nbytes
        if self.copy_bytes > self.limits['observer_copy_bytes']: raise Rejected('observer copy cap')
        v = value.copy(); v.flags.writeable = False; return v

    def ids(self, value):
        rows = list(value)
        if len(rows) > self.limits['max_objects'] or any(not isinstance(s,str) or len(s)>256 for s in rows):
            raise Rejected('object identity bound')
        rows = [str(s) for s in rows]
        if len(rows) != len(set(rows)): raise Rejected('duplicate object ID')
        return rows

    def __enter__(self):
        self.prior = sys.gettrace()
        if self.prior is not None: raise Rejected('preexisting trace')
        sys.settrace(self.trace); return self

    def __exit__(self, typ, value, tb):
        sys.settrace(self.prior)
        if self.error is not None: raise Rejected('native identity observation failed') from self.error
        required = {'preprocess','process','get_agent_data','postprocess'}
        if typ is None and (not required <= self.done or not self.sorted or
                            set(self.rows) != set(self.scene['target_ids'])):
            raise Rejected('skipped native output or incomplete observer')
        return False

    def trace(self, frame, event, arg):
        name = self.codes.get(frame.f_code)
        if name is None or self.error is not None: return None
        try: self.observe(name, event, frame.f_locals, arg, frame.f_lineno)
        except BaseException as exc: self.error = exc
        return self.trace

    def observe(self, name, event, loc, value, line):
        import numpy as np
        if event == 'exception':
            raise Rejected('native exception before skip: '+name+': '+str(value[0].__name__)+': '+str(value[1])[:2048])
        if event == 'call':
            self.calls[name] += 1
            if self.calls[name] != 1: raise Rejected('unexpected repeated native stage '+name)
            if name == 'preprocess':
                scene = loc['scenario']
                self.tracks = self.ids(scene['tracks'])
                self.summary = self.ids(scene['metadata']['object_summary'])
                self.evidence.update(tracks_order=self.tracks, object_summary_order=self.summary)
            elif name == 'trajectory_filter':
                data = loc['data']; actual = self.ids(data['track_infos']['object_id'])
                if self.ids(data['object_summary']) != actual:
                    raise Rejected('trajectory_filter enumeration ID/trajs row mismatch')
                self.evidence['trajectory_filter_position_ids_verified'] = True
            elif name == 'process':
                self.object_ids = self.ids(loc['internal_format']['track_infos']['object_id'])
                if self.object_ids != self.tracks: raise Rejected('preprocess object identity changed')
            elif name == 'get_agent_data':
                selected = [int(i) for i in loc['track_index_to_predict']]
                if any(i<0 or i>=len(self.object_ids) for i in selected): raise Rejected('target track index')
                self.target_ids = [self.object_ids[i] for i in selected]
                if (len(selected)>self.limits['max_targets_per_scene'] or len(selected)!=len(set(selected))
                    or set(self.target_ids)!=set(self.scene['target_ids'])): raise Rejected('complete target identity closure')
                for c,i in enumerate(selected):
                    if fingerprint(loc['center_objects'][c]) != fingerprint(loc['obj_trajs_past'][i,-1]):
                        raise Rejected('center trajectory does not match target history')
                self.target_indices = selected
        elif name == 'get_agent_data' and event == 'line' and line == self.after_sort:
            if self.sorted: raise Rejected('duplicate sort observation')
            self.sorted = True
            valid = self.copy(loc['valid_past_mask']); self.topk = self.copy(loc['topk_idxs'])
            if valid.dtype.kind != 'b' or valid.shape != (len(self.object_ids),): raise Rejected('valid-history ID mask')
            self.filtered = [i for i,v in enumerate(valid) if v]
            if self.topk.shape != (len(self.target_ids),min(15,len(self.filtered))) or self.topk.dtype.kind not in 'iu':
                raise Rejected('actual native topk shape')
            self.before = [self.copy(loc[k]) for k in LOCALS]
            self.evidence.update(valid_history_mask=valid.tolist(),filtered_to_original=self.filtered,
                                 actual_topk=self.topk.tolist())
        elif event == 'return':
            if value is None: raise Rejected('native stage returned None: '+name)
            self.done.add(name)
            if name == 'get_agent_data':
                if len(value) != 10 or not self.sorted: raise Rejected('native agent return contract')
                for c,tid in enumerate(self.target_ids):
                    indices = [int(i) for i in self.topk[c]]
                    if len(set(indices)) != len(indices) or any(i<0 or i>=len(self.filtered) for i in indices):
                        raise Rejected('native selection duplicate/outside filtered IDs')
                    slots = [{'slot':s,'padding':False,'agent_id':self.object_ids[self.filtered[i]],
                              'original_index':self.filtered[i],'filtered_index':i} for s,i in enumerate(indices)]
                    slots += [{'slot':s,'padding':True,'agent_id':None,'original_index':None,'filtered_index':None}
                              for s in range(len(slots),15)]
                    for field,(before,after) in enumerate(zip(self.before,value[:6])):
                        if after.shape[0:2] != (len(self.target_ids),15): raise Rejected('agent axis shape')
                        selected = before[c,indices]
                        if field in (1,5): selected = selected.astype(bool)
                        if fingerprint(after[c,:len(indices)]) != fingerprint(selected):
                            raise Rejected('six-field actual selection mapping mismatch '+AGENT_FIELDS[field])
                        if np.any(after[c,len(indices):] != 0): raise Rejected('nonzero agent padding')
                    row = {'target_id':tid,'target_original_index':self.target_indices[c],
                           'slots':slots,'returned_center_index':int(value[9][c]),
                           'verified_agent_axis_fields':list(AGENT_FIELDS)}
                    verify_target(row); self.rows[tid] = row
                self.before = None  # release bounded validation copies at the native return
            elif name == 'postprocess':
                self.post_records = {str(r['center_objects_id']):fingerprint(r) for r in value}
                if len(self.post_records)!=len(value) or set(self.post_records)!=set(self.rows):
                    raise Rejected('postprocess target identity closure')
                for r in value:
                    tid = str(r['center_objects_id'])
                    if int(r['track_index_to_predict']) != self.rows[tid]['returned_center_index']:
                        raise Rejected('postprocess center index changed')

    def sidecar(self, h5_binding, groups, input_binding):
        if sys.gettrace() is not self.prior or self.error: raise Rejected('observer not restored/failed')
        result = []
        for tid in self.scene['target_ids']:
            row = dict(self.rows[tid], recording_id=self.scene['recording_id'],
                actual_anchor_timestamp_us=self.scene['actual_anchor_timestamp_us'],
                scenario_id=self.scene['scenario_id'], source=self.scene['source'],
                h5=h5_binding, group=groups[tid], input_binding=input_binding,
                native_postprocess_fingerprint=self.post_records[tid])
            verify_target(row); result.append(row)
        return {'schema':'autobot-slot-identities-v1','targets':result,'observation':self.evidence,
                'trace_restored':True,'coverage':{'six_agent_axes':list(AGENT_FIELDS),
                'other_fields':'native postprocess/H5 readback fingerprints only, not independent semantic proof',
                's0_or_swap_implemented':False}}
