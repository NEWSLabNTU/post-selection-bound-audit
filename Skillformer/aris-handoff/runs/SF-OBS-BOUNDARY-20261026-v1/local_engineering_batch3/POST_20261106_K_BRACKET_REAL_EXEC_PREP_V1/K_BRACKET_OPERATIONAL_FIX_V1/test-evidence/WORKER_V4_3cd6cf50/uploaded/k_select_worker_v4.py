"""CPU K worker v4 with the v7 K-policy/role-freeze schema adapter.

The registered stored-lidar proxy remains the only population that produces
the primary K candidate.  Complete A input-only rows are used only by the
diagnostic bracket.  No raw DB, target, exclusion, B, or GPU access is added.
"""
import argparse
import hashlib
import json
import os
import sys
import time
from pathlib import Path

REVIEWED = {
    'formal_a_lidar_filter_v3.py': '60176898a25ed18424e415ba15296df3656aa17237bb0038618b67fb8d5799c1',
    'formal_a_lidar_filter_v4.py': '995c3f95510294debf3b82e6eb916fef0c9357b5acbb58ec40fd41f573c62be3',
    'formal_data_boundary_v3.py': '4eface625cdbb3c60c8f13b547d284a949466b44cb7203d4d54af14e2849a79b',
    'formal_data_boundary_v5.py': '89d25b391c4e0634b760de7082310be54e1d925c0d7d3ef09ac297bc594641e0',
    'formal_data_extract_v3.py': '7a41a1c446f818127c7c20b9a6fe83c6f4900c75348259ea2f826ca55dee9161',
    'formal_data_extract_v5.py': '32895ddfeed253cc9c068f03d71714968e9031f832a94f3bbabee506669a4a44',
    'formal_data_load_v3.py': 'a6707e4d0f6523b18b621093c84cbd8827152521907a03fab778585108d7c9b6',
    'formal_data_load_v5.py': '877b4c522a8be2d63debd372679d9335908b46189fcb71d5e268fe988d4f18ac',
    'formal_data_store_v5.py': 'd5849640460a53869247fc2ed77a653be243f38dad3f798deffc0b41fa1a888b',
    'formal_data_supervisor_v3.py': 'f972d69b473c691cf9e07fce0d0333e3d37518e8ae646a4d1ea3388e76caef02',
    'formal_k_a_filter_integration_v2.py': 'ddb32fcdd3f22d637a2fe85556c14ed3f58d2ff9328ddcff271a2e31c07bff7d',
    'formal_k_boundary_v6.py': 'd8b448063f4c3d630d895a65ead973b87d3c410f1d9db7e933affcf76fc3a149',
    'formal_k_boundary_v7.py': '479bef0ec54e4bdb51e5d2385c4b4c95ce373d53bc71184bc875aa1e26e9ea24',
    'formal_k_filter_bridge_v4.py': '81273c817ae7f1f32fa2220e2e1c9932ac977a85ee52265363c9bf49ec22eda3',
    'formal_k_math_v2.py': '536aa7a73304353f747dbd3778ef7825581f4cfae51d493ff344c9dc2f94f7e5',
    'formal_k_run_v6.py': 'ae2948c3105574164b74d26dc4d028bd765701626e369da3e47392ce1296ebd8',
    'formal_k_select_v3.py': '3eabee7c043f1101e11dfcaa9348b098ef98bb85a125657d9a3bae00c0cdd2fc',
    'formal_nuplan_processor_v3.py': '45e1313b633de98ec03dd15c717a72dd25092aa5ade3e395e6d15fd3ece7ae7c',
    'formal_nuplan_source_v3.py': '8816703783f71b24a0090f2ad86beda2a143b936c48a5cb3d445c1e54464061c',
    'formal_nuplan_sql_v3.py': 'bb13778aaa9db8cdfbe106e7bbcb7b65023fa5537895656c7abb084a745a4d03',
    'formal_time_grid_v3.py': '78de0e5268c3d56edaefaddbb163531ef350104d6c20fc8442b3c77afafa2538',
    'interface_observations.py': 'e4ce627ce7e2708ef7e045f7aee7c4bc8508bb14d252dab209d1ea3e6d9489c5',
}

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))


def require(ok, message):
    if not ok:
        raise ValueError(message)


def pin(item, cap=128 << 20):
    path = Path(item['path'])
    require(path.is_absolute() and path.is_file() and not path.is_symlink()
            and path.stat().st_size <= cap,
            'worker pin path/cap differs')
    raw = path.read_bytes()
    require(len(raw) <= cap and hashlib.sha256(raw).hexdigest() == item['sha256'],
            'worker pin SHA differs')
    return raw


def run(spec, spec_sha):
    require(spec['schema'] == 'skillformer_k_select_action_v1'
            and spec['job'] == 'K_SELECT'
            and spec['read_roles'] == ['D0', 'A']
            and spec['A_future_read'] is False
            and spec['B_access'] is False,
            'K role scope differs')
    require(os.environ.get('CUDA_VISIBLE_DEVICES') == '', 'K must be CPU only')
    require(type(spec['max_seconds']) is int and 1 <= spec['max_seconds'] <= 21600
            and type(spec['max_records']) is int
            and 0 < spec['max_records'] <= 1000000,
            'K limits differ')
    require({key: spec['module_sha256'].get(key) for key in REVIEWED} == REVIEWED,
            'reviewed dependency set differs')
    require('formal_k_bracket_v1.py' in spec['module_sha256']
            and 'k_select_worker_v4.py' in spec['module_sha256'],
            'bounded bracket module/worker pin absent')
    started = time.monotonic()
    deadline = started + spec['max_seconds']
    for name, expected in spec['module_sha256'].items():
        require(Path(name).name == name
                and hashlib.sha256((HERE / name).read_bytes()).hexdigest() == expected,
                'module differs')

    # Imports occur only after the complete uploaded module closure is verified.
    from formal_k_boundary_v7 import read_k_controls, k_gate, check_budget
    from formal_k_select_v3 import feature_functions
    from formal_k_run_v6 import write_candidate, accept_candidate
    from formal_k_bracket_v1 import select_k_with_bounded_bracket
    from k_select_input_stream_v2 import iter_parents
    import formal_k_a_filter_integration_v2 as adapter
    import formal_a_lidar_filter_v4 as lidar_filter
    import formal_data_boundary_v5 as boundary5

    entries = {key: (Path(value['path']), value['sha256'])
               for key, value in spec['controls'].items()}
    extras = {key: entries.pop(key) for key in ('preregistration', 'decision')}
    data, hashes = read_k_controls(entries, extras)
    scope = k_gate(data, hashes, Path(spec['output_dir']))
    request = scope['request']
    check = lambda: check_budget(deadline, scope['auth']['expires_at'])
    frozen = scope['frozen_roles']
    for role in ('D0', 'A'):
        require(request['data_artifacts'][role]['inputs']['parent_logs'] ==
                sorted(parent for parent, assigned in frozen.items()
                       if assigned == role),
                'K requires complete frozen role')

    binding = json.loads(pin(request['a_filter_binding']))
    timeline_entries = []
    require(0 < len(spec['a_timelines']) <= 32, 'timeline source count differs')
    for item in spec['a_timelines']:
        check()
        timeline_entries.append({
            'payload': json.loads(pin(item, 256 << 20)),
            'sha256': item['sha256'],
        })
    rule = pin(spec['matching_rule'], 1 << 20)
    timelines, provenance = adapter.prepare_binding(
        binding,
        a_manifest_sha256=request['data_artifacts']['A']['inputs']['sha256'],
        frozen_a_parents=request['data_artifacts']['A']['inputs']['parent_logs'],
        timeline_entries=timeline_entries,
        matching_rule_sha256_actual=hashlib.sha256(rule).hexdigest(),
    )

    decisions, counter = [], [0]
    seen_ids, seen_identity, seen_grid = set(), set(), set()

    def parents(role):
        yield from iter_parents(
            data, hashes, role=role, check=check, counter=counter,
            max_records=spec['max_records'])

    def classified_a():
        for parent, rows in parents('A'):
            classified = []
            for row in rows:
                check()
                decision = lidar_filter.classify_candidate(
                    {key: row[key] for key in
                     ('parent_log', 'record_id', 'anchor_timestamp_us')},
                    timelines[parent],
                )
                lidar_filter._register_unique(
                    decision, seen_ids, seen_identity, seen_grid)
                decisions.append(decision)
                classified.append((row, decision['eligible_for_K_occupancy']))
            yield parent, classified

    functions = feature_functions(
        request['feature_source'], scope['feature_bytes'])
    result = select_k_with_bounded_bracket(
        parents('D0'), classified_a(), request['feature_source'], check,
        functions,
        missing_ego_pose_count=0,
        missing_report_sha256=scope['pre_K_checks']['missing_ego_pose'],
    )
    sensitivity = result['bounded_bracket_sensitivity']
    provenance = dict(
        provenance,
        A_future_read=False,
        exclusions_read=False,
        proxy_decisions_sha256=hashlib.sha256(
            boundary5.canonical(decisions)).hexdigest(),
        complete_A_input_only_rows=sensitivity['populations'][
            'complete_A_input_only_rows'],
        registered_proxy_rows=sensitivity['populations'][
            'registered_proxy_rows'],
    )
    candidate = write_candidate(scope, result, provenance, deadline)
    completion = accept_candidate(scope, candidate, deadline)
    selection = (Path(spec['output_dir']) / 'selection.json').read_bytes()
    require(hashlib.sha256(selection).hexdigest() ==
            completion['selection_sha256'], 'selection return SHA differs')
    return {
        'schema': 'skillformer_k_select_worker_report_v2',
        'status': sensitivity['status'],
        'registered_selection_status': result['status'],
        'actual_K_frozen': False,
        'registered_K_rule_unchanged': True,
        'spec_sha256': spec_sha,
        'B_access': False,
        'A_future_read': False,
        'completion': completion,
        'selection': json.loads(selection),
        'A_proxy_decisions': decisions,
        'elapsed_seconds': time.monotonic() - started,
    }


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument('--spec', required=True)
    parser.add_argument('--spec-sha256', required=True)
    args = parser.parse_args(argv)
    try:
        raw = pin({'path': args.spec, 'sha256': args.spec_sha256}, 8 << 20)
        spec = json.loads(raw)
        report = run(spec, args.spec_sha256)
        encoded = (json.dumps(report, sort_keys=True, separators=(',', ':'))
                   + '\n').encode()
        require(len(encoded) <= spec['max_output_bytes'],
                'worker report exceeds cap')
        sys.stdout.buffer.write(encoded)
        # A blocked registered candidate is a scientific STOP, not a worker
        # transport failure.  Its completion keeps exit_code=2 as evidence,
        # while the worker returns zero after emitting the complete report so
        # that the runner can validate and preserve that STOP.
        return 0
    except (OSError, ValueError, KeyError, TypeError, ImportError) as exc:
        print(str(exc), file=sys.stderr)
        return 2


if __name__ == '__main__':
    raise SystemExit(main())
