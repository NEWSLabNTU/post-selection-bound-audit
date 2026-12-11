"""Run unmodified author model, using a synthetic in-memory scene and map features."""
import ast
import gzip
import hashlib
import json
import math
import sys
from pathlib import Path
from types import SimpleNamespace as Obj
from typing import Any, Dict

import torch
from torch_geometric.data import HeteroData

HERE = Path(__file__).resolve().parent
SRC = HERE.parent / 'source' / 'NDPNet-814544e98171f2bd1e27e63f99aa4ba6794f05ab'
sys.path.insert(0, str(SRC))
from predictors import NDPNet
from layers.attention_layer import AttentionLayer
sys.path.insert(0, str(HERE.parents[1] / 'ndpnet_local_synthetic_one_swap'))
import verify as fixture


def agent_method():
    # Compile the exact standalone CPU feature method from the pinned class.
    # Its enclosing dataset module imports TFRecord I/O; no such I/O is used.
    path = SRC / 'datasets/waymo_dataset.py'
    tree = ast.parse(path.read_text(encoding='utf8'))
    cls = next(c for c in tree.body if isinstance(c,ast.ClassDef) and c.name=='WaymoDataset')
    fn = next(f for f in cls.body if getattr(f,'name','')=='get_agent_features')
    ns = dict(torch=torch, Dict=Dict, Any=Any)
    exec(compile(ast.Module([fn],type_ignores=[]), str(path),'exec'),ns)
    return ns['get_agent_features']


def graph(slots, extract):
    ids = list(slots)
    ids.insert(ids.index(163),fixture.SDC)
    tracks = []
    for i in ids:
        ego = i == fixture.SDC
        states = [Obj(center_x=x,center_y=y,heading=math.pi/2 if ego else 0.,
                      velocity_x=0. if ego else 1.,velocity_y=10. if ego else -10.,
                      length=4.,width=2.,height=1.5,valid=v)
                  for f,(x,y),v in fixture.BANK[i][10:21]]
        tracks.append(Obj(id=i,states=states,object_type=1))
    scene = Obj(tracks=tracks,sdc_track_index=ids.index(160),
                tracks_to_predict=[Obj(track_index=ids.index(102))],objects_of_interest=[])
    cfg = Obj(num_steps=91,num_historical_steps=11,dim=2,predict_unseen_agents=False,
              vector_repr=True,split='test')
    agents = extract(cfg,scene)
    assert agents['id'].tolist()==ids and not agents['target_mask'][agents['av_index']]
    data = HeteroData()
    data['agent'].update(agents)
    points = torch.tensor(fixture.ROAD,dtype=torch.float)
    poly = data['map_polygon']
    poly.num_nodes = 1
    poly.position = points[:1].clone()
    poly.orientation = torch.atan2(points[1:,1]-points[:1,1],points[1:,0]-points[:1,0])
    poly.speed_limit = torch.tensor([12.])
    poly.type = torch.zeros(1,dtype=torch.long)
    poly.stop_sign_mask = torch.zeros(1,dtype=torch.bool)
    poly.stop_sign_position = points[:1].clone()
    poly.trafic_signal_mask = torch.ones(1,11,dtype=torch.bool)
    poly.traffic_signal_state = torch.tensor([fixture.SIGNALS[10:21]])
    poly.stop_point = points[:1,None,:].expand(1,11,2).contiguous()
    pt = data['map_point']
    pt.num_nodes = 1
    pt.position = points[:1].clone()
    pt.orientation = poly.orientation.clone()
    pt.magnitude = torch.linalg.vector_norm(points[1:]-points[:1],dim=-1)
    pt.type = pt.side = torch.zeros(1,dtype=torch.long)
    data['map_point','to','map_polygon'].edge_index = torch.zeros(2,1,dtype=torch.long)
    rel = data['map_polygon','to','map_polygon']
    rel.edge_index = torch.empty(2,0,dtype=torch.long)
    rel.type = torch.empty(0,dtype=torch.uint8)
    return data


def record_edges(label, records):
    def hook(module,args):
        x, _, e = args
        a,b = x if isinstance(x,tuple) else (x,x)
        sizes=[len(a),len(b)]
        for axis,size in enumerate(sizes):
            assert not e.numel() or (int(e[axis].min())>=0 and int(e[axis].max())<size)
        records.append(dict(layer=label,sizes=sizes,endpoints=e.tolist()))
    return hook


def tensor_score(xy, logits, anchor):
    idx = int(logits.argmax())
    theta = anchor[2]
    rotation = torch.tensor([[math.cos(theta), math.sin(theta)],[-math.sin(theta),math.cos(theta)]],dtype=torch.float64)
    world = xy[idx,:30].double() @ rotation + torch.tensor(anchor[:2],dtype=torch.float64)
    j = (world - torch.tensor(fixture.WORLD_TRUTH)).norm(dim=-1).mean().item()*1000
    return idx,j


def validate_row(agent, row):
    if int(agent.id[row]) != fixture.SDC:
        raise ValueError('SDC row')


def main():
    torch.set_num_threads(1)
    weights = HERE.parent/'NDPNet.ckpt'
    assert hashlib.sha256(weights.read_bytes()).hexdigest()=='c437f3148045b6391a030104bf16005e2d41bee2bb208382fe44fed62413335a'
    obj = torch.load(weights,map_location='cpu',weights_only=True)
    model = NDPNet(**obj['hyper_parameters']).cpu().eval()
    result = model.load_state_dict(obj['state_dict'],strict=True)
    print('STRICT', result,'history/model,encoder,decoder',model.num_historical_steps,
          model.encoder.agent_encoder.num_historical_steps,model.decoder.num_historical_steps,flush=True)
    extract = agent_method()
    native_data = None
    outputs = {}
    for arm in fixture.EXPECTED:
        slots = fixture.edit(fixture.SLOTS,arm)
        fixture.contract(arm,fixture.adapt(slots))
        data = graph(slots,extract)
        ids = data['agent'].id.tolist()
        assert tuple(i for i in ids if i!=160)==fixture.EXPECTED[arm]
        row=ids.index(160)
        validate_row(data['agent'],row)
        if native_data is None:
            native_data = data
        for i in set(ids) & set(native_data['agent'].id.tolist()):
            baseline_row=native_data['agent'].id.tolist().index(i)
            for field in ('valid_mask','position','velocity','heading','length','width','height','predict_mask'):
                assert torch.equal(data['agent'][field][ids.index(i)],native_data['agent'][field][baseline_row])
        for store in ('map_point','map_polygon',*data.edge_types):
            for field,val in data[store].items():
                if torch.is_tensor(val):
                    assert torch.equal(val,native_data[store][field])
        if arm=='swap':
            try:
                validate_row(data['agent'],native_data['agent'].id.tolist().index(160))
            except ValueError as exc:
                print('EXPECTED REJECT',exc)
            else:
                raise AssertionError('wrong ego row accepted')
        records=[]
        hooks=[m.register_forward_pre_hook(record_edges(n,records)) for n,m in model.named_modules() if isinstance(m,AttentionLayer)]
        with torch.inference_mode():
            pred=model(data)
        for h in hooks:
            h.remove()
        xy=pred['loc_refine_pos']
        pi=pred['pi']
        assert tuple(xy.shape)==(len(ids),6,80,2) and tuple(pi.shape)==(len(ids),6)
        assert bool(xy.isfinite().all() & pi.isfinite().all()) and records
        anch=[*data['agent'].position[row,10].tolist(),data['agent'].heading[row,10].item()]
        mode,j=tensor_score(xy[row],pi[row],anch)
        with gzip.open(HERE/(arm+'_graph.json.gz'),'wt',encoding='utf8') as f:
            json.dump(dict(ids=ids,slots=slots,valid=data['agent'].valid_mask.tolist(),edges=records),f)
        outputs[arm]=dict(ids=ids,sdc_row=row,anchor=anch,xy=xy.tolist(),scores=pi.tolist(),mode=mode,J=j)
        print(arm,ids,'row',row,'attention calls',len(records),'mode',mode,'J',j,flush=True)
    (HERE/'predictions.json').write_text(json.dumps(outputs,allow_nan=False),encoding='utf8')


if __name__=='__main__':
    main()
