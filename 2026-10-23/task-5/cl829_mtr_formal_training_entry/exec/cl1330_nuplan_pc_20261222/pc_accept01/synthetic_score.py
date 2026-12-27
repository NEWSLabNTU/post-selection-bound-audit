"""PC purpose two: synthetic in-memory scoring context, no user inputs or openers."""
import sys, json
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from synthetic_common import D, ES, CK, SEED, Ledger, bind, outputs, np
from wfledger.storage import canonical, digest, file_sha, json_new, npz_new
from wfledger.ledger import action_rows, batch_slices, PACKINGS

work = D / 'score_fixture'
work.mkdir()


def ledger(role, anchor):
    base = work / role
    ix = base / 'index'
    ix.mkdir(parents=True)
    (base / 'w').mkdir()
    header = dict(schema='cl829-mtr-index-v1', K=31, slots=32, queries=64, store='full',
                  packing=role, batch_size=PACKINGS[role], scientific_ledger=True,
                  model=dict(seed=SEED, checkpoint_sha256=CK))
    json_new(ix / 'HEADER.json', header)
    rows = []
    slots, candidates = ['ego'] + [f's{i}' for i in range(1,32)], ['outside']
    actions = action_rows(slots, candidates)
    n = len(actions)
    assert n == 63
    for k, offset in enumerate([1,1,3]):
        day = int(k == 2)
        key = dict(recording_id=f'rec-{day}', anchor_us=k+1, center_id='ego')
        wid = digest(canonical(key))
        rel = 'w/' + wid[:24] + '.npz'
        t = np.zeros((n,64,30,2), np.float32)
        t[:,0,:,0], t[:,1,:,0], t[:,2,:,0] = 3,4,2
        t[0,anchor,:,0] = offset if role == 'formal' else offset+5
        top = np.full(n,anchor,dtype=np.int64)
        top[next(i for i,x in enumerate(actions) if x['kind']=='R')] = 2
        p = np.zeros((n,64),np.float32)
        p[np.arange(n),top] = 1
        npz_new(base / rel,dict(traj=t,probs=p,top1=top,kept_ids=np.tile(np.arange(6),(n,1)),
            kept_traj=t[:,:6].copy(),a_type=np.array(['SDR'.index(x['kind'][0]) for x in actions]),
            o_slot=np.array([x['slot'] for x in actions]),i_index=np.array([x['candidate'] for x in actions])))
        rows.append(dict(key=key,window_id=wid,vehicle_day=f'day-{day}',slot_ids=slots,candidate_ids=candidates,
                         actions=actions,file=rel,shard_sha256=file_sha(base / rel),
                         input_sha256=[digest(canonical([key,x])) for x in actions],
                         batches=[list(b) for b in batch_slices(n,role)]))
    json_new(ix / 'INDEX.json',dict(header_sha256=file_sha(ix / 'HEADER.json'),windows=rows))
    return Ledger(ix,file_sha(ix / 'INDEX.json'))


formal, cert = ledger('formal',0), ledger('certificate',1)
bind(formal.sha256)
from native06_pc import collect_in_original_access, native_from_committed_formal


class SyntheticReader:
    def __init__(self):
        self.calls = []

    def get(self, wid):
        self.calls.append(wid)
        return np.zeros((30,2),np.float32), np.ones(30,dtype=int)


def records(path):
    return [json.loads(r) for r in path.read_bytes().splitlines()]


def verify(root,copy,role,q0,ea0):
    for name in ('RECEIPT.json','ACTIONS.jsonl','WINDOWS.jsonl'):
        assert file_sha(root / role / name) == file_sha(copy / role / name)
    rows = records(root / role / 'ACTIONS.jsonl')
    assert len(rows) == 189
    changed = 0
    for row in rows:
        assert set(row) == {'window_id','action','input_sha256','losses'}
        loss = row['losses']
        kind = row['action']['kind']
        if kind == 'S0':
            assert loss['top1'] == q0
        fields = {'top1','top1_ade_mm','minade_mm','weighted_ade_mm'}
        if kind == 'R' and loss['top1'] != q0:
            fields.add('native_winner_ade_mm')
            assert loss['top1'] == 2 and loss['native_winner_ade_mm'] == ea0
            changed += 1
        assert set(loss) == fields
    assert changed == 3
    return file_sha(root / role / 'RECEIPT.json')


def case(broken):
    root, copy = outputs(D / ('score_bad_cert' if broken else 'score_ok'))
    reader = SyntheticReader()
    ref = dict(path=cert.directory,sha256='0'*64 if broken else cert.sha256)
    try:
        first, second = collect_in_original_access(formal,ref,reader,root,copy)
    except ValueError as exc:
        if not broken or not str(exc).startswith('JSON digest differs:'):
            raise
        assert (root/'CERTIFICATE_FAILURE.json').is_file()
        assert not (root/'certificate').exists()
    else:
        assert not broken
        assert second['sha256'] == verify(root,copy,'certificate',1,4000)
    assert reader.calls == [w['window_id'] for w in formal.windows]
    pin = verify(root,copy,'formal',0,3000)
    order = records(root/'ORDER.jsonl')
    assert [o['stage'] for o in order] == ['formal_committed','certificate_failed' if broken else 'certificate_committed']
    assert order[0]['receipt_sha256'] == pin
    if broken:
        assert order[1]['formal_receipt_sha256'] == pin
    else:
        assert first['sha256'] == pin and order[1]['receipt_sha256'] == second['sha256']
        base = root/'formal'
        entry = dict(seed=SEED,formal_sha256=formal.sha256,checkpoint_sha256=CK,index=str(formal.directory),
                     receipt=first,actions=str(base/'ACTIONS.jsonl'),windows=str(base/'WINDOWS.jsonl'))
        src = ES / 'ego_scorer.py'
        summary = native_from_committed_formal(entry,dict(path=str(src),sha256=file_sha(src)))
        assert summary == dict(mean_mm=2000,n_windows=3,n_days=2,n_recordings=2,n_na_windows=0,n_records=3)
        print('PASS synthetic formal S0 dual native=2000mm windows=3 recordings=2 days=2',
              'q0_F=0 Ea0_F=3000 q0_C=1 Ea0_C=4000 qa=2 changed=3/packing no_gains')
    print('PASS synthetic', [o['stage'] for o in order], 'formal=',pin,'get=3 certificate_extra=0')
    return pin


assert case(False) == case(True)
print('Simulated purposes per independent fixture: scoring=1 F3=0. No service or real read.')
