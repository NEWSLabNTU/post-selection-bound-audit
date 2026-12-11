"""Parse compiled CausalLabels messages; compute only coverage and ID-join counts.

This stage exports aggregate evidence before deciding whether S0-5 can proceed.
"""
import collections
import hashlib
import json
import os
import re
import sys
from pathlib import Path

os.environ['CUDA_VISIBLE_DEVICES']=''
os.environ['TF_NUM_INTRAOP_THREADS']='1'
os.environ['TF_NUM_INTEROP_THREADS']='1'
ROOT=Path('/mnt/evo/thsxw/womd_probe')
CODE=Path('/home/thsxw/cl131/cl196_womd_stage0')
sys.path.insert(0,str(CODE/'compiled_proto'))
import tensorflow as tf
from causal_labels_pb2 import CausalLabels

def main():
    tf.config.set_visible_devices([], 'GPU')
    labels={}
    labeler_distribution=collections.Counter()
    records=0
    repeated_within_labeler=0
    raw_positive_occurrences=0
    duplicate_scenario_records=0
    malformed_ids=0
    for raw in tf.data.TFRecordDataset(str(ROOT/'raw/causal_labels.tfrecord')).as_numpy_iterator():
        record=CausalLabels()
        record.ParseFromString(raw)
        records+=1
        labeler_distribution[len(record.labeler_results)]+=1
        if not record.scenario_id: raise RuntimeError('STOP: label record without scenario_id')
        if record.scenario_id in labels: duplicate_scenario_records+=1
        entry=labels.setdefault(record.scenario_id,dict(selected=set(),unparseable=set(),records=0))
        entry['records']+=1
        for labeler in record.labeler_results:
            raw_positive_occurrences+=len(labeler.causal_agent_ids)
            repeated_within_labeler+=len(labeler.causal_agent_ids)-len(set(labeler.causal_agent_ids))
            for value in labeler.causal_agent_ids:
                if re.fullmatch(r'[0-9]+',value.strip()):
                    entry['selected'].add(str(int(value.strip())))
                else:
                    entry['unparseable'].add(value)
                    malformed_ids+=1
    identities=[]
    for path in sorted((ROOT/'converted').glob('*/raw_identity.jsonl')):
        identities.extend(json.loads(line) for line in path.read_text().splitlines())
    candidates=json.loads((ROOT/'stage0/candidate_summary.json').read_text())
    valid_ids={json.loads(line)['scenario_id'] for line in (ROOT/'stage0/windows.jsonl').read_text().splitlines()}
    join=collections.Counter()
    annotation_window_counts=collections.Counter()
    labeled_duration_counts=collections.Counter()
    details=[]
    for identity in identities:
        sid=identity['scenario_id']
        if sid not in labels: continue
        join['annotated_converted_scenarios']+=1
        labeled_duration_counts['%s_frames_%.3f_seconds'%(identity['timestamps'],identity['duration_seconds'])]+=1
        if sid in valid_ids: join['annotated_valid_windows']+=1
        entry=labels[sid]
        counts=identity['track_id_counts']
        matched={i for i in entry['selected'] if counts.get(i,0)==1}
        missing={i for i in entry['selected'] if counts.get(i,0)==0}
        ambiguous={i for i in entry['selected'] if counts.get(i,0)>1}
        bad=len(entry['unparseable'])
        join['union_id_denominator']+=len(entry['selected'])+bad
        join['uniquely_matched_ids']+=len(matched)
        join['missing_ids']+=len(missing)
        join['ambiguous_duplicate_track_ids']+=len(ambiguous)
        join['unparseable_union_strings']+=bad
        join['windows_with_missing_or_bad_id']+=bool(missing or ambiguous or bad)
        if sid in valid_ids:
            for key,number in [('union_id_denominator',len(entry['selected'])+bad),('uniquely_matched_ids',len(matched)),('missing_ids',len(missing)),('ambiguous_duplicate_track_ids',len(ambiguous)),('unparseable_union_strings',bad)]:
                annotation_window_counts[key]+=number
        details.append(dict(scenario_id=sid,selected=sorted(matched),excluded_missing=sorted(missing),excluded_ambiguous=sorted(ambiguous),unparseable_count=bad,valid_window=sid in valid_ids))
    summary=dict(records=records,unique_scenario_ids=len(labels),duplicate_scenario_records=duplicate_scenario_records,
        labelers_per_record=dict(sorted(labeler_distribution.items())),raw_positive_occurrences=raw_positive_occurrences,
        repeated_within_labeler=repeated_within_labeler,malformed_id_occurrences=malformed_ids,
        probe_converted_scenarios=len(identities),probe_valid_windows=candidates['valid_windows'],
        join=dict(join),valid_window_join=dict(annotation_window_counts),
        matched_scenario_duration_distribution=dict(labeled_duration_counts))
    (ROOT/'stage0/label_join_details.json').write_text(json.dumps(details))
    (ROOT/'stage0/label_join_summary.json').write_text(json.dumps(summary,indent=2))
    print(json.dumps(summary),flush=True)
    if not join['annotated_converted_scenarios']:
        raise SystemExit('STOP: no exact scenario ID intersection; scenario mapping cannot be determined')
    if not join['union_id_denominator'] or join['uniquely_matched_ids']/join['union_id_denominator']<0.8:
        raise SystemExit('STOP: ID join branch below 80% or undefined')

if __name__=='__main__': main()
