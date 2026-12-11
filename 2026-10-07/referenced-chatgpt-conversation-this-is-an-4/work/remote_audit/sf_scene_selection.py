"""Retrieve an already selected cohort, without sampling a different cohort."""


def manifest_filter_kwargs(requests):
    tokens = sorted({str(row['scenario_token']) for row in requests})
    if not tokens:
        raise ValueError('Empty manifest; refusing an unrestricted database query')
    return dict(scenario_types=None, scenario_tokens=tokens, log_names=None,
                map_names=None, num_scenarios_per_type=None, limit_total_scenarios=None,
                timestamp_threshold_s=None, ego_displacement_minimum_m=None,
                expand_scenarios=False, remove_invalid_goals=False, shuffle=False,
                ego_start_speed_threshold=None, ego_stop_speed_threshold=None,
                speed_noise_tolerance=None)
