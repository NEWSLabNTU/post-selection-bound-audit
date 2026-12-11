"""Aggregate only registered S0-5 counts after scenario mapping is verified."""
import collections
import json
from pathlib import Path

ROOT=Path('/mnt/evo/thsxw/womd_probe/stage0')

def main():
    # A separate evidence-based mapping gate must have been recorded first.
    mapping=json.loads((ROOT/'scenario_mapping_gate.json').read_text())
    assert mapping['confirmed'] is True
    labels={r['scenario_id']:r for r in json.loads((ROOT/'label_join_details.json').read_text())}
    totals=collections.Counter()
    types=collections.defaultdict(collections.Counter)
    ranks=collections.defaultdict(collections.Counter)
    windows=collections.defaultdict(set)
    records=[]
    for line in (ROOT/'windows.jsonl').read_text().splitlines():
        row=json.loads(line)
        sid=row['scenario_id']
        if sid not in labels:
            totals['excluded_unannotated_windows']+=1
            continue
        label=labels[sid]
        selected=set(label['selected'])
        if not selected and (label['excluded_missing'] or label['excluded_ambiguous'] or label['unparseable_count']):
            totals['excluded_no_successful_id_join_windows']+=1
            continue
        totals['included_windows']+=1
        context=row['context']
        outside=row['outside']
        selected_context=sum(o['track_id'] in selected for o in context)
        selected_outside=sum(o['track_id'] in selected for o in outside)
        totals['a_numerator_windows']+=selected_outside>0
        totals['b_selected_outside_objects']+=selected_outside
        totals['b_all_matched_selected_objects']+=len(selected)
        totals['b_windows_with_matched_selected_objects']+=bool(selected)
        totals['c_unselected_context_objects']+=len(context)-selected_context
        totals['c_context_objects']+=len(context)
        totals['c_windows_with_context']+=bool(context)
        totals['swap_in_available_windows']+=0<selected_outside<len(outside)
        totals['swap_out_available_windows']+=0<selected_context<len(context)
        candidate_ids={o['track_id'] for o in context+outside}
        totals['matched_selected_non_candidate_objects']+=len(selected-candidate_ids)
        totals['matched_selected_sdc_ids']+=row['sdc_id'] in selected
        for side,objects in [('context',context),('outside',outside)]:
            for obj in objects:
                status='selected' if obj['track_id'] in selected else 'unselected'
                column=side+'_'+status
                types[obj['object_type']][column]+=1
                ranks[obj['rank']][column]+=1
                windows[('type',obj['object_type'],column)].add(sid)
                windows[('rank',obj['rank'],column)].add(sid)
        records.append(dict(scenario_id=sid,selected_total=len(selected),selected_context=selected_context,
            selected_outside=selected_outside,context_occupancy=len(context),L=len(outside)))
    def ratio(n,d): return dict(numerator=n,denominator=d,ratio=n/d if d else None)
    report=dict(counts=dict(totals),
        a=ratio(totals['a_numerator_windows'],totals['included_windows']),
        b=ratio(totals['b_selected_outside_objects'],totals['b_all_matched_selected_objects']),
        c=ratio(totals['c_unselected_context_objects'],totals['c_context_objects']),
        by_type=[dict(object_type=k,counts=dict(v),windows={column:len(windows[('type',k,column)]) for column in v}) for k,v in sorted(types.items())],
        by_rank=[dict(distance_rank=k,counts=dict(v),windows={column:len(windows[('rank',k,column)]) for column in v}) for k,v in sorted(ranks.items())])
    (ROOT/'selected_truncation_windows.json').write_text(json.dumps(records))
    (ROOT/'selected_truncation_summary.json').write_text(json.dumps(report,indent=2))
    print(json.dumps(report),flush=True)

if __name__=='__main__': main()
