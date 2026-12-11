"""Classify the observed CL739 run by command, start identity and ancestry."""

CL739_RUN = '/home/thsxw/cl131/planted_signal_cl739/real_v13'
CL739_PYTHON = '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'


def process_identity(row):
    return {key: row[key] for key in ('boot_id', 'uid', 'pid', 'ppid', 'start_ticks', 'argv', 'cmdline_sha256')}


def controller_role(argv):
    if argv == ['bash', CL739_RUN + '/launch_driver.sh']:
        return 'launcher'
    if argv == [CL739_PYTHON, '-B', '-m', 'cl162.driver_planted', '--config', CL739_RUN + '/driver_real.json']:
        return 'driver'
    return None


def classify_process(row):
    result = dict(row)
    command = ' '.join(row['argv'])
    result['category'] = 'ancestor_metadata'
    if CL739.search(command):
        groups = dict(match.groups() for match in GROUP.finditer(command))
        draw = int(next(iter(groups.values()))) if len(groups) == 1 else None
        result.update(group_names=sorted(groups), draw=draw, category='cl739_wait')
    elif TRAINING.search(command):
        result.update(category='registered_training', timing_path=timing_flag(row['argv']))
    elif row['gpu_compute']:
        result['category'] = 'unclassified_wait'
    return result


class ControllerGate:
    def __init__(self, binding):
        self.uid = binding['uid']
        self.controllers = binding['controllers']
        if set(self.controllers) != {'launcher', 'driver'}:
            raise ValueError('The controller binding lacks an exact launcher and driver')
        for role, row in self.controllers.items():
            if controller_role(row['argv']) != role or row['uid'] != self.uid:
                raise ValueError('The bound controller command or account is invalid')
        if self.controllers['driver']['ppid'] != self.controllers['launcher']['pid']:
            raise ValueError('The bound driver is disconnected from its launcher')
        self.proven_late = False

    def classify(self, snapshot):
        processes = snapshot['processes']
        rows = {row['pid']: classify_process(row) for row in processes}
        if len(rows) != len(processes) or snapshot['uid'] != self.uid:
            raise ValueError('Process snapshot has duplicate PIDs or a different account')
        live = {}
        for role, expected in self.controllers.items():
            observed = rows.get(expected['pid'])
            if (observed and process_identity(observed) == expected and not observed['gpu_compute']
                    and observed['state'] not in ('Z', 'X') and controller_role(observed['argv']) == role):
                live[role] = observed
        continuous = set(live) == set(self.controllers)
        driver = self.controllers['driver']
        control_pids = {row['pid'] for row in self.controllers.values()}
        descendants = set(control_pids)
        while True:
            children = {pid for pid, row in rows.items() if row['ppid'] in descendants}
            if children <= descendants:
                break
            descendants.update(children)
        late = []
        unsafe_descendant = False
        for pid, row in rows.items():
            role = controller_role(row['argv'])
            if pid in control_pids and not role:
                row.update(category='unclassified_wait', reason='bound_controller_command_changed')
                continue
            if role:
                row.update(category='cl739_wait', controller_role=role, reason='controller_identity_or_chain_unproven')
                continue
            if pid in descendants - control_pids:
                prefix = [CL739_PYTHON, '-B', '-m', 'cl162.run_planted']
                group = row.get('group_names', [])
                direct = (continuous and row['ppid'] == driver['pid'] and row['boot_id'] == driver['boot_id']
                          and row['uid'] == driver['uid'] and row['start_ticks'] >= driver['start_ticks'])
                named = (len(group) == 1 and any(arg.startswith(CL739_RUN + '/run/groups/' + group[0] + '/')
                                               for arg in row['argv']))
                allowed = (direct and row['argv'][:4] == prefix and named and row.get('draw') is not None
                           and row['draw'] >= 2)
                if allowed:
                    row.update(category='cl739_draw_02_or_later', controller_identity=driver)
                    late.append(pid)
                else:
                    row.update(category='cl739_wait', reason='early_unknown_or_disconnected_descendant')
                    unsafe_descendant = True
            elif row['category'] == 'cl739_wait':
                row['reason'] = 'workload_has_no_bound_control_chain'
        if not continuous or unsafe_descendant:
            self.proven_late = False
        if continuous and late and not unsafe_descendant:
            self.proven_late = True
        if continuous and self.proven_late and not unsafe_descendant:
            for row in live.values():
                row.update(category='cl739_controller_late', reason='live_late_descendants' if late else 'same_identity_handoff_gap',
                           late_worker_pids=late)
        for entry in snapshot['incomplete']:
            if entry['gpu_compute'] or entry['pid'] in control_pids:
                rows[entry['pid']] = {**entry, 'category': 'unclassified_wait', 'reason': 'incomplete_process_metadata'}
        for pid in snapshot['missing_gpu_pids']:
            rows.setdefault(pid, {'pid': pid, 'category': 'unclassified_wait', 'gpu_compute': True,
                                  'reason': 'owned_gpu_metadata_missing'})
        return sorted(rows.values(), key=lambda row: row['pid'])
