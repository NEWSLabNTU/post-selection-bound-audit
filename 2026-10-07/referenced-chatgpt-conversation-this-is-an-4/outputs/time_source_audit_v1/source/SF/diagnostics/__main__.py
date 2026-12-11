"""Run from repository root: python -m diagnostics --help."""
import argparse
from pathlib import Path

from .common import read_json, write_json


def scenarios(args):
    from nuplan.planning.scenario_builder.nuplan_db.nuplan_scenario_builder import NuPlanScenarioBuilder
    from nuplan.planning.scenario_builder.nuplan_db.nuplan_scenario_utils import ScenarioMapping
    from nuplan.planning.scenario_builder.scenario_filter import ScenarioFilter
    from nuplan.planning.utils.multithreading.worker_parallel import SingleMachineParallelExecutor
    from utils.common_utils import get_scenario_map
    from .scene_selection import manifest_filter_kwargs
    builder = NuPlanScenarioBuilder(data_root=args.data_root, map_root=args.map_root,
                                   sensor_root=None, db_files=None, map_version=args.map_version,
                                   scenario_mapping=ScenarioMapping(scenario_map=get_scenario_map(),
                                                                    subsample_ratio_override=.5))
    selection = ScenarioFilter(**manifest_filter_kwargs(read_json(args.scene_list)))
    return builder.get_scenarios(selection, SingleMachineParallelExecutor(use_process_pool=False))


def main():
    parser = argparse.ArgumentParser(description='Frozen fixed-budget selection headroom diagnostic')
    sub = parser.add_subparsers(dest='command', required=True)
    for name in ('extract', 'physics'):
        p = sub.add_parser(name)
        p.add_argument('--data-root', required=True)
        p.add_argument('--map-root', required=True)
        p.add_argument('--map-version', default='nuplan-maps-v1.0')
        p.add_argument('--scenarios-per-type', type=int, default=100,
                       help='Deprecated; explicit scene-list lookup applies no per-type sampling limit')
        p.add_argument('--scene-list', required=True, help='JSON list of scenario_token + iteration objects')
        p.add_argument('--output', required=True)
        if name == 'physics':
            p.add_argument('--pools', required=True)
    p = sub.add_parser('run')
    p.add_argument('--pools', required=True)
    p.add_argument('--checkpoint', required=True)
    p.add_argument('--output', required=True)
    p.add_argument('--device', default='cpu')
    p.add_argument('--vae-weights')
    p.add_argument('--z-stats')
    p.add_argument('--scene-ids', help='Optional JSON list of scene_id strings for a predeclared sensitivity panel')
    p.add_argument('--epsilon-num', type=float, required=True)
    p.add_argument('--baseline-repeats', type=int, default=3)
    p.add_argument('--level2', action='store_true')
    p.add_argument('--cutoffs', nargs='+', default=['40', '60', 'full'])
    p.add_argument('--max-r', type=int, default=3)
    p.add_argument('--exact-limit', type=int, default=100000)
    p.add_argument('--beam-width', type=int, default=8)
    p.add_argument('--random-repeats', type=int, default=20)
    p.add_argument('--ordering-repeats', type=int, default=20)
    p.add_argument('--seed', type=int, default=42)
    p = sub.add_parser('summarize')
    p.add_argument('--results', required=True)
    p.add_argument('--pools', required=True)
    p.add_argument('--output', required=True)
    p.add_argument('--physics')
    p.add_argument('--legacy')
    p.add_argument('--tiers')
    p.add_argument('--permutations', type=int, default=999)
    p.add_argument('--seed', type=int, default=42)
    args = parser.parse_args()
    if args.command in ('extract', 'physics'):
        from .extract import extract_scenario, extract_physics
        from .common import load_pool
        requests = read_json(args.scene_list)
        wanted = {}
        for row in requests:
            key = (str(row['scenario_token']), int(row.get('iteration', 0)))
            if key in wanted:
                raise ValueError('Duplicate scene+iteration in manifest')
            wanted[key] = row
        found = set()
        for scenario in scenarios(args):
            for token, iteration in wanted:
                if str(scenario.token) != token:
                    continue
                if args.command == 'extract':
                    extract_scenario(scenario, args.output, iteration)
                else:
                    _, meta = load_pool(Path(args.pools)/f'{token}__{iteration}.npz')
                    write_json(Path(args.output)/f'{token}__{iteration}.json', extract_physics(scenario, meta))
                found.add((token, iteration))
                print(args.command, token, iteration, flush=True)
        if found != set(wanted):
            raise ValueError(f'Scenario builder did not return requested scenes: {set(wanted)-found}. Adjust filter or data root.')
    elif args.command == 'run':
        from .run import run
        options = {key: getattr(args, key) for key in ('epsilon_num', 'baseline_repeats', 'level2', 'max_r',
                    'exact_limit', 'beam_width', 'random_repeats', 'ordering_repeats', 'seed')}
        if args.epsilon_num < 0 or args.baseline_repeats < 2 or args.ordering_repeats < 0:
            parser.error('Need nonnegative tolerance, >=2 baseline repeats, >=0 ordering repeats')
        options['cutoffs'] = [None if value == 'full' else int(value) for value in args.cutoffs]
        if any(value is not None and value < 1 for value in options['cutoffs']):
            parser.error('Cutoffs must be positive ranks or full')
        run(args.pools, args.checkpoint, args.output, args.device, options, args.vae_weights,
            args.z_stats, read_json(args.scene_ids) if args.scene_ids else None)
    else:
        from .analysis import summarize
        summarize(args.results, args.pools, args.output, args.physics, args.legacy,
                  args.tiers, args.permutations, args.seed)


if __name__ == '__main__':
    main()
