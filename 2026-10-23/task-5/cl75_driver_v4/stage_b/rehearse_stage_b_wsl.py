"""Local rehearsal of remote_stage_b.py in WSL Ubuntu 22.04 (python3.10 like the server; no network, no server).
A fake P tree under /var/tmp: devkit fixtures (nuplan_scenario_queries.py and nuplan_scenario.py are the local
copies from an earlier audit of another host -- not the bound files; ego_state.py, waypoint.py, car_footprint.py,
vehicle_parameters.py are reconstructions of the definitions §2.5 cites, written for this rehearsal only), a .pth
naming the devkit src, a product dir, and a stub serial_driver.py whose launch-accept detaches a child that writes
an acceptance folder and an ACCEPTANCE record after 25 s (4 s in the short-child case).  Checks: positive path (deploy 0444, all devkit
checks true, detached child in its own session (PPID is WSL's per-session init here; PID 1 on the server), wait, collect, done); devkit mismatch (pacifica rear_length
changed) stops with exit 5 before any launch; a second run is refused (exit 3) and changes nothing; a child that ends
inside the 15 s re-parenting window is still seen (first_stat) and its outputs collected."""
import base64
import hashlib
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
WSL = ['wsl.exe', '-d', 'Ubuntu-22.04', '--']
AUDIT = Path(r'D:\Codex\2026-10-07\referenced-chatgpt-conversation-this-is-an-4\outputs\time_source_audit_v1\source\active_devkit\nuplan')
T = '/var/tmp/cl75_stageb'

EGO_STATE = '''
class EgoState(InterpolatableState):
    def __init__(self, car_footprint, dynamic_car_state, tire_steering_angle, is_in_auto_mode, time_point):
        self._car_footprint = car_footprint
        self._dynamic_car_state = dynamic_car_state
        self._time_point = time_point

    @property
    def car_footprint(self):
        return self._car_footprint

    @property
    def waypoint(self):
        return Waypoint(
            time_point=self.time_point, oriented_box=self.car_footprint, velocity=self.dynamic_car_state.rear_axle_velocity_2d
        )

    @classmethod
    def build_from_rear_axle(cls, rear_axle_pose, rear_axle_velocity_2d, rear_axle_acceleration_2d, tire_steering_angle,
                             time_point, vehicle_parameters, is_in_auto_mode=True):
        car_footprint = CarFootprint.build_from_rear_axle(rear_axle_pose=rear_axle_pose, vehicle_parameters=vehicle_parameters)
        return cls(car_footprint=car_footprint, dynamic_car_state=None, tire_steering_angle=tire_steering_angle,
                   is_in_auto_mode=is_in_auto_mode, time_point=time_point)
'''
WAYPOINT = '''
class Waypoint(InterpolatableState):
    def __init__(self, time_point, oriented_box, velocity=None):
        self._time_point = time_point
        self._oriented_box = oriented_box
        self._velocity = velocity

    @property
    def x(self):
        return self._oriented_box.center.x

    @property
    def y(self):
        return self._oriented_box.center.y
'''
CAR_FOOTPRINT = '''
class CarFootprint(OrientedBox):
    def __init__(self, center, vehicle_parameters):
        super().__init__(center, length=vehicle_parameters.length, width=vehicle_parameters.width, height=vehicle_parameters.height)
        self._vehicle_parameters = vehicle_parameters

    @classmethod
    def build_from_rear_axle(cls, rear_axle_pose, vehicle_parameters):
        return cls(
            center=translate_longitudinally(rear_axle_pose, vehicle_parameters.rear_axle_to_center),
            vehicle_parameters=vehicle_parameters,
        )
'''
VEHICLE = '''
class VehicleParameters:
    def __init__(self, width, front_length, rear_length, cog_position_from_rear_axle, wheel_base, vehicle_name,
                 vehicle_type, height=None):
        self.width = width
        self.front_length = front_length
        self.rear_length = rear_length
        self.length = front_length + rear_length
        self.half_length = self.length / 2.0
        self.rear_axle_to_center = self.half_length - self.rear_length


def get_pacifica_parameters():
    return VehicleParameters(vehicle_name="pacifica", vehicle_type="gen1", width=1.1485 * 2.0, front_length=4.049,
                             rear_length=REAR, wheel_base=3.089, cog_position_from_rear_axle=1.67, height=1.777)
'''
STUB_DRIVER = r'''
import json, os, subprocess, sys, time
argv = sys.argv
if argv[1] == "launch-accept":
    cfg = json.load(open(argv[2]))
    ctl = os.path.dirname(argv[2])
    out = open(os.path.join(ctl, "driver-accept.stdout.log"), "xb"); err = open(os.path.join(ctl, "driver-accept.stderr.log"), "xb")
    child = subprocess.Popen([sys.executable, "-B", "-I", __file__, "accept-residual"] + argv[2:], stdin=subprocess.DEVNULL,
                             stdout=out, stderr=err, cwd=ctl, start_new_session=True, close_fds=True)
    print(json.dumps({"event": "driver_launched", "pid": child.pid, "logs": "driver-accept"}))
elif argv[1] == "accept-residual":
    time.sleep(25)
    ctl = os.path.dirname(argv[2]); token = argv[5]
    acc = os.path.join(ctl, "acceptance", token, "run-1"); os.makedirs(acc)
    open(os.path.join(acc, "ACCEPT_RESIDUAL_REPORT.json"), "x").write(json.dumps({"result": "PASS", "rehearsal": True}))
    open(os.path.join(ctl, "acceptance", "ACCEPTANCE_%s.json" % token), "x").write(json.dumps({"result": "PASS", "token": token}))
    print(json.dumps({"event": "acceptance_written"}))
'''


def sha(b): return hashlib.sha256(b).hexdigest()


def item(data): return {'b64': base64.b64encode(data).decode(), 'sha256': sha(data)}


def wsl(cmd, stdin=None, timeout=600):
    return subprocess.run(WSL + ['bash', '-c', cmd], input=stdin, capture_output=True, text=True, timeout=timeout)


def put_file(path, text):
    cp = wsl('mkdir -p "$(dirname %s)" && cat > %s' % (path, path), stdin=text)
    assert cp.returncode == 0, cp.stderr


def setup(rear, child_seconds=25):
    P = T + '/P'
    dk = P + '/env/miniforge3/envs/convert_nuplan/src/nuplan-devkit/nuplan'
    assert wsl('rm -rf %s && mkdir -p %s/runtime %s/code %s/data/h5/b8 %s/env/miniforge3/envs/convert_nuplan/lib/python3.9/site-packages'
               % (T, P, P, P, P)).returncode == 0
    put_file(dk + '/database/nuplan_db/nuplan_scenario_queries.py', (AUDIT / 'database/nuplan_db/nuplan_scenario_queries.py').read_text(encoding='utf-8'))
    put_file(dk + '/planning/scenario_builder/nuplan_db/nuplan_scenario.py',
             (AUDIT / 'planning/scenario_builder/nuplan_db/nuplan_scenario.py').read_text(encoding='utf-8'))
    put_file(dk + '/common/actor_state/ego_state.py', EGO_STATE)
    put_file(dk + '/common/actor_state/waypoint.py', WAYPOINT)
    put_file(dk + '/common/actor_state/car_footprint.py', CAR_FOOTPRINT)
    put_file(dk + '/common/actor_state/vehicle_parameters.py', VEHICLE.replace('REAR', rear))
    put_file(P + '/env/miniforge3/envs/convert_nuplan/lib/python3.9/site-packages/__editable__.nuplan_devkit.pth',
             P + '/env/miniforge3/envs/convert_nuplan/src/nuplan-devkit\n')
    put_file(P + '/data/h5/b8/0.h5', 'h5')
    cfg = json.dumps({'endpoint': {'kind': 'unix', 'path': T + '/missing.sock'}}).encode()
    return {'code_dir': P + '/code/task_CL75_h5_serial_v4', 'control_dir': P + '/runtime/task_CL75_h5_serial',
            'python': '/usr/bin/python3', 'code_files': {'serial_driver.py': item(STUB_DRIVER.replace('time.sleep(25)', 'time.sleep(%d)' % child_seconds).encode()), 'v4_rules.py': item(b'# x\n')},
            'inputs': {'a_ego_exclusions.json': item(b'{}')}, 'config': {**item(cfg), 'name': 'serial_config_v4.json'},
            'devkit_root': P + '/env/miniforge3/envs/convert_nuplan/src/nuplan-devkit',
            'convert_env_root': P + '/env/miniforge3/envs/convert_nuplan',
            'accept': {'batch_id': 'b8', 'token': 'tok8', 'output_root': P + '/data/h5/b8', 'tree_state': 't' * 64,
                       'manifest_sha256': 'm' * 64}, 'wait_seconds': 120}


def run_remote(payload):
    script = 'PAYLOAD_B64 = %r\n' % base64.b64encode(json.dumps(payload).encode()).decode() + (HERE / 'remote_stage_b.py').read_text(encoding='utf-8')
    cp = subprocess.run(WSL + ['python3', '-B', '-I', '-S', '-'], input=script.encode(), capture_output=True, timeout=900)
    return cp.returncode, [json.loads(l) for l in cp.stdout.decode().splitlines() if l.startswith('{')], cp.stderr.decode()[-2000:]


def main():
    out = {}
    payload = setup('1.127')
    rc, rows, err = run_remote(payload)
    kinds = [r['kind'] for r in rows if r['kind'] != 'heartbeat']
    dk = next(r for r in rows if r['kind'] == 'devkit_five_places')
    started = next(r for r in rows if r['kind'] == 'accept_started')
    files = next(r for r in rows if r['kind'] == 'control_files')['files']
    assert rc == 0 and kinds[-1] == 'done' and rows[-1]['acceptance'] == 'FINISHED', (rc, kinds, err)
    assert all(dk['checks'].values()), dk['checks']
    assert dk['pacifica']['rear_axle_to_center_computed'] == '1.461'
    assert dk['supplementary']['get_ego_state_at_iteration_calls_queries_function'] is True
    assert any(e.get('mentions_devkit_src') for e in dk['editable_install'])
    # WSL re-parents orphans to its per-session init (not PID 1); on the server v0.72 observed PPID 1
    assert started['first_stat'] is not None and started['stat'] is not None and started['own_session'], started
    assert any(f['path'].endswith('ACCEPTANCE_tok8.json') for f in files)
    deployed = next(r for r in rows if r['kind'] == 'code_deployed')['files']
    assert all(f['mode'] == '0o100444' for f in deployed)
    out['positive'] = {'returncode': rc, 'kinds': kinds, 'devkit_checks': dk['checks'], 'pacifica': dk['pacifica'],
                       'accept_started': {'own_session': started['own_session'], 'ppid_in_wsl': started['stat']['ppid'],
                                          'first_stat': started['first_stat'], 'launcher_view': started['launcher_view'],
                                          'ppid_is_1': started['ppid_is_1']},
                       'heartbeats': sum(1 for r in rows if r['kind'] == 'heartbeat'), 'collected': len(files)}
    before = wsl('find %s -type f | sort | xargs sha256sum' % (T + '/P')).stdout
    rc2, rows2, _ = run_remote(payload)
    after = wsl('find %s -type f | sort | xargs sha256sum' % (T + '/P')).stdout
    assert rc2 == 3 and rows2[-1]['kind'] == 'refused' and before == after
    out['second_run_refused'] = {'returncode': rc2, 'paths': rows2[-1]['paths'], 'tree_unchanged': True}
    # a child that ends inside the 15 s re-parenting window: seen at first, gone afterwards -> no wait, still collected
    payload = setup('1.127', child_seconds=4)
    rc4, rows4, err4 = run_remote(payload)
    st4 = next(r for r in rows4 if r['kind'] == 'accept_started')
    files4 = next(r for r in rows4 if r['kind'] == 'control_files')['files']
    assert rc4 == 0 and rows4[-1]['acceptance'] == 'FINISHED' and st4['first_stat'] is not None and st4['stat'] is None, (rc4, st4, err4)
    assert any(f['path'].endswith('ACCEPTANCE_tok8.json') for f in files4)
    out['short_child_collected'] = {'returncode': rc4, 'first_stat_seen': True, 'stat_after_window': None, 'collected': len(files4)}
    payload = setup('1.0')
    rc3, rows3, _ = run_remote(payload)
    kinds3 = [r['kind'] for r in rows3]
    assert rc3 == 5 and 'devkit_mismatch' in kinds3 and 'launch_command' not in kinds3 and rows3[-1]['acceptance'] == 'NOT_RUN'
    mism = next(r for r in rows3 if r['kind'] == 'devkit_mismatch')
    out['devkit_mismatch_stops'] = {'returncode': rc3, 'failing': mism['failing'], 'launched': False}
    wsl('rm -rf %s' % T)
    out['status'] = 'PASS'
    print(json.dumps(out, indent=1, sort_keys=True))


if __name__ == '__main__':
    main()
