"""Bounded builder filter diagnostic; no model, agent extraction or future labels."""
import argparse
from collections import Counter
from contextlib import closing
import hashlib
import inspect
import json
from pathlib import Path
import sqlite3
import sys


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def save(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2), encoding='utf-8')


def filter_kwargs(cls, parameters, goal):
    # Keep all other actual local filter settings unchanged.
    kwargs = dict(inspect.signature(cls).bind(*parameters).arguments)
    if 'remove_invalid_goals' not in kwargs:
        raise ValueError('Unexpected filter signature')
    kwargs['remove_invalid_goals'] = goal
    return kwargs


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--project', default='.')
    p.add_argument('--availability', default='diagnostic_candidate_availability_v1/availability_bundle.json')
    p.add_argument('--map-root', required=True)
    p.add_argument('--output', default='diagnostic_candidate_builder_check_v1')
    args = p.parse_args()
    project = Path(args.project).resolve()
    def local(s):
        path = Path(s)
        return path if path.is_absolute() else project / path
    source = local(args.availability)
    old = json.loads(source.read_text(encoding='utf-8'))
    expected = json.loads(Path(__file__).with_name('protocol.json').read_text(encoding='utf-8'))
    if old['protocol']['split_audit_sha256'] != expected['split_audit_sha256']:
        raise ValueError('Unexpected candidate provenance')
    if old['protocol']['candidate_recordings'] != expected['recordings'] or old['summary']['unique_builder_scenes'] != 0:
        raise ValueError('This diagnostic is only for the reviewed nine-recording zero-builder case')
    dbs = [Path(d['database']) for d in old['db_inventory']]
    if len(dbs) != 9 or any(not d.is_file() for d in dbs):
        raise ValueError('Expected the same nine existing DBs')
    out = local(args.output)
    if out.exists():
        raise FileExistsError('Choose a new output directory')
    sys.path.insert(0, str(project))
    from utils.common_utils import get_filter_parameters, get_scenario_map
    from nuplan.planning.scenario_builder.scenario_filter import ScenarioFilter
    from nuplan.planning.scenario_builder.nuplan_db.nuplan_scenario_builder import NuPlanScenarioBuilder
    from nuplan.planning.scenario_builder.nuplan_db.nuplan_scenario_utils import ScenarioMapping
    from nuplan.planning.utils.multithreading.worker_parallel import SingleMachineParallelExecutor
    parameters = get_filter_parameters(None, None, False)
    strict = filter_kwargs(ScenarioFilter, parameters, True)
    relaxed = filter_kwargs(ScenarioFilter, parameters, False)
    if [k for k in strict if strict[k] != relaxed[k]] != ['remove_invalid_goals']:
        raise ValueError('Control must change exactly one filter')
    if strict['scenario_types'] != old['protocol']['original_scenario_types']:
        raise ValueError('Scenario types changed')
    result = dict(availability_sha256=sha(source), script_sha256=sha(__file__),
                  note='Goal-filter-off is a diagnostic control only, not a new test population.',
                  database_metadata=[], runs=[], source_files={})
    modules = [inspect.getmodule(NuPlanScenarioBuilder), inspect.getmodule(ScenarioMapping), inspect.getmodule(ScenarioFilter)]
    # Record the installed source, since the user's SDK may differ from upstream.
    for mod in modules:
        path = Path(inspect.getfile(mod))
        result['source_files'][str(path)] = dict(sha256=sha(path), text=path.read_text(encoding='utf-8'))
        for name, value in vars(mod).items():
            if inspect.isfunction(value) and ('scenario' in name or 'filter' in name):
                file = inspect.getsourcefile(value)
                if file and str(file) not in result['source_files'] and 'nuplan' in str(file):
                    pp = Path(file)
                    result['source_files'][str(pp)] = dict(sha256=sha(pp), text=pp.read_text(encoding='utf-8'))
    original_types = strict['scenario_types']
    for db, previous in zip(dbs, old['db_inventory']):
        with closing(sqlite3.connect(db.resolve().as_uri() + '?mode=ro', uri=True)) as con:
            con.execute('PRAGMA query_only=ON')
            logs = list(con.execute('SELECT logfile FROM log'))
            if logs != [(previous['logfile'],)]:
                raise ValueError('DB log identity mismatch')
            schemas = {t: [r[1] for r in con.execute('PRAGMA table_info(' + t + ')')]
                       for t in ['scene', 'lidar_pc', 'scenario_tag']}
            row = dict(database=str(db), logfile=previous['logfile'], schema=schemas,
                       original_type_tokens=previous['original_type_tokens'])
            if 'goal_ego_pose_token' in schemas['scene']:
                row['scene_rows_and_nonnull_goals'] = list(con.execute(
                    'SELECT COUNT(*), COUNT(goal_ego_pose_token) FROM scene'))[0]
                if 'scene_token' in schemas['lidar_pc']:
                    query = ('SELECT COUNT(DISTINCT l.token), COUNT(DISTINCT CASE WHEN sc.goal_ego_pose_token IS NOT NULL THEN l.token END) '
                             'FROM scenario_tag s JOIN lidar_pc l ON l.token=s.lidar_pc_token '
                             'LEFT JOIN scene sc ON sc.token=l.scene_token WHERE s.type IN (' + ','.join('?' for _ in original_types) + ')')
                    row['tagged_tokens_and_nonnull_goals'] = list(con.execute(query, original_types))[0]
            result['database_metadata'].append(row)
    out.mkdir(parents=True)
    save(out / 'builder_diagnosis.json', result)
    for name, kwargs in [('original_goal_filter_on', strict), ('control_goal_filter_off', relaxed)]:
        print('Builder count check:', name, flush=True)
        run = dict(name=name, filter=kwargs)
        try:
            builder = NuPlanScenarioBuilder(data_root=str(dbs[0].parent), map_root=args.map_root,
                sensor_root=None, db_files=[str(x) for x in dbs], map_version='nuplan-maps-v1.0',
                scenario_mapping=ScenarioMapping(scenario_map=get_scenario_map(), subsample_ratio_override=.5))
            scenarios = builder.get_scenarios(ScenarioFilter(**kwargs), SingleMachineParallelExecutor(use_process_pool=False))
            by_log = Counter(str(s.log_name) for s in scenarios)
            if set(by_log) - {d['logfile'] for d in old['db_inventory']}:
                raise ValueError('Builder returned unexpected log names; inspect before counting')
            unique_tokens = sorted({str(s.token) for s in scenarios})
            run.update(status='counted', entries=len(scenarios), unique_tokens=len(unique_tokens),
                       per_log=dict(by_log), scenario_types=dict(Counter(str(s.scenario_type) for s in scenarios)))
            print('  entries:', len(scenarios), 'unique tokens:', len(unique_tokens), flush=True)
            del scenarios
        except Exception as e:
            run.update(status='error', error=f'{type(e).__name__}: {e}')
            print(run['error'], flush=True)
        result['runs'].append(run)
        save(out / 'builder_diagnosis.json', result)
    print('Saved:', out / 'builder_diagnosis.json')
    print('No history/map input extraction, prediction, training or population change performed.')


if __name__ == '__main__':
    main()
