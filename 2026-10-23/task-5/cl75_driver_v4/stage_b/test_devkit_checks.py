"""Local test of remote_stage_b.devkit_read (contract revision v0.74 §2.5 checks): equivalent code forms of the same
definitions must pass (attribute vs property, Waypoint.x through a `center` property, annotated attributes, other SQL
aliases), changed semantics must fail (the failing check is named).  Fixtures: the rehearsal's (queries file = the
local copy from the earlier audit of another host; the other four are reconstructions)."""
import base64
import json
import shutil
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import rehearse_stage_b_wsl as R  # noqa: E402

ns = {'PAYLOAD_B64': base64.b64encode(b'{}').decode(), '__name__': 'remote_stage_b'}
exec(compile((HERE / 'remote_stage_b.py').read_text(encoding='utf-8'), 'remote_stage_b.py', 'exec'), ns)
devkit_read = ns['devkit_read']

QUERIES = (R.AUDIT / 'database/nuplan_db/nuplan_scenario_queries.py').read_text(encoding='utf-8')
SCENARIO = (R.AUDIT / 'planning/scenario_builder/nuplan_db/nuplan_scenario.py').read_text(encoding='utf-8')
VEHICLE_PROPS = '''
class VehicleParameters:
    def __init__(self, width: float, front_length: float, rear_length: float, cog_position_from_rear_axle: float,
                 wheel_base: float, vehicle_name: str, vehicle_type: str, height: Optional[float] = None):
        """
        :param front_length: [m] distance between rear axle and front bumper
        """
        self.width = width
        self.front_length = front_length
        self.rear_length = rear_length

    @property
    def length(self) -> float:
        """
        :return: [m] length of the vehicle
        """
        return self.front_length + self.rear_length

    @property
    def half_length(self) -> float:
        """
        :return: [m] half length
        """
        return self.length / 2.0

    @property
    def rear_axle_to_center(self) -> float:
        """
        :return: [m] distance between rear axle and center
        """
        return self.half_length - self.rear_length


def get_pacifica_parameters() -> VehicleParameters:
    """
    :return VehicleParameters containing parameters of Pacifica Vehicle.
    """
    return VehicleParameters(vehicle_name="pacifica", vehicle_type="gen1", width=1.1485 * 2.0, front_length=4.049,
                             rear_length=1.127, wheel_base=3.089, cog_position_from_rear_axle=1.67, height=1.777)
'''
WAYPOINT_VIA_CENTER = '''
class Waypoint(InterpolatableState):
    def __init__(self, time_point, oriented_box, velocity=None):
        self._time_point = time_point
        self._oriented_box = oriented_box

    @property
    def center(self) -> StateSE2:
        """
        :return: the center of the oriented box
        """
        return self._oriented_box.center

    @property
    def x(self) -> float:
        """
        :return: The x position of the waypoint
        """
        return self.center.x

    @property
    def y(self) -> float:
        return self.center.y
'''
BASE = {'queries': QUERIES, 'scenario': SCENARIO, 'ego_state': R.EGO_STATE, 'waypoint': R.WAYPOINT,
        'car_footprint': R.CAR_FOOTPRINT, 'vehicle_parameters': R.VEHICLE.replace('REAR', '1.127')}
REL = {'queries': 'nuplan/database/nuplan_db/nuplan_scenario_queries.py',
       'scenario': 'nuplan/planning/scenario_builder/nuplan_db/nuplan_scenario.py',
       'ego_state': 'nuplan/common/actor_state/ego_state.py', 'waypoint': 'nuplan/common/actor_state/waypoint.py',
       'car_footprint': 'nuplan/common/actor_state/car_footprint.py',
       'vehicle_parameters': 'nuplan/common/actor_state/vehicle_parameters.py'}


def sub(key, old, new):
    assert BASE[key].count(old) == 1, (key, old)
    return {key: BASE[key].replace(old, new)}


EQUIVALENT = {
    'baseline_fixtures': {},
    'vehicle_parameters_as_properties_with_return_docstrings': {'vehicle_parameters': VEHICLE_PROPS},
    'waypoint_xy_through_center_property': {'waypoint': WAYPOINT_VIA_CENTER},
    'annotated_attributes_and_length_over_2': sub('vehicle_parameters',
        'self.length = front_length + rear_length\n        self.half_length = self.length / 2.0\n'
        '        self.rear_axle_to_center = self.half_length - self.rear_length',
        'self.length: float = front_length + rear_length\n        self.half_length = self.length * 0.5\n'
        '        self.rear_axle_to_center = (self.length / 2.0) - self.rear_length'),
    'other_sql_aliases': {'queries': QUERIES.replace('ego_pose AS ep', 'ego_pose AS e').replace('ep.', 'e.')
                          .replace('lp.ego_pose_token', 'l.ego_pose_token').replace('lidar_pc AS lp', 'lidar_pc AS l')
                          .replace('lp.', 'l.')},
}
CHANGED = {
    'rear_axle_to_center_plus_rear_length': (sub('vehicle_parameters', 'self.half_length - self.rear_length',
                                                 'self.half_length + self.rear_length'),
                                             'vehicle_parameters: rear_axle_to_center = half_length - rear_length'),
    'half_length_is_full_length': (sub('vehicle_parameters', 'self.length / 2.0', 'self.length / 1.0'),
                                   'vehicle_parameters: half_length = length / 2'),
    'pacifica_rear_length_1_0': ({'vehicle_parameters': R.VEHICLE.replace('REAR', '1.0')},
                                 'pacifica: rear_axle_to_center = (front_length + rear_length)/2 - rear_length = 1.461 m'),
    'waypoint_x_from_rear_axle': (sub('waypoint', 'return self._oriented_box.center.x', 'return self._oriented_box.rear_axle.x'),
                                  'waypoint: x = oriented_box.center.x'),
    'waypoint_built_from_rear_axle_pose': (sub('ego_state', 'oriented_box=self.car_footprint', 'oriented_box=self.rear_axle'),
                                           'ego_state: waypoint = Waypoint(oriented_box=<car footprint>)'),
    'footprint_center_is_rear_axle': (sub('car_footprint', 'center=translate_longitudinally(rear_axle_pose, vehicle_parameters.rear_axle_to_center)',
                                          'center=rear_axle_pose'),
                                      'car_footprint: center = translate_longitudinally(rear_axle_pose, rear_axle_to_center)'),
    'footprint_not_an_oriented_box': (sub('car_footprint', 'class CarFootprint(OrientedBox):', 'class CarFootprint(StateSE2):'),
                                      'car_footprint: CarFootprint is an OrientedBox'),
}


def check(over):
    tmp = Path(tempfile.mkdtemp(prefix='cl75_dk_'))
    try:
        for key, rel in REL.items():
            p = tmp / rel
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(over.get(key, BASE[key]), encoding='utf-8')
        _, checks, pacifica, sup = devkit_read(str(tmp))
        return checks, pacifica, sup
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def main():
    out, ok = {'equivalent_forms_pass': {}, 'changed_semantics_fail': {}}, True
    for name, over in EQUIVALENT.items():
        checks, pacifica, sup = check(over)
        good = all(checks.values()) and pacifica.get('rear_axle_to_center_computed') == '1.461' and len(checks) == 14
        out['equivalent_forms_pass'][name] = {'all_checks_true': good, 'failing': [k for k, v in checks.items() if not v]}
        ok &= good
    for name, (over, expected) in CHANGED.items():
        checks, _, _ = check(over)
        failing = [k for k, v in checks.items() if not v]
        good = failing == [expected]
        out['changed_semantics_fail'][name] = {'failing': failing, 'expected_failing': expected, 'as_expected': good}
        ok &= good
    out['status'] = 'PASS' if ok else 'FAIL'
    print(json.dumps(out, indent=1, ensure_ascii=False))
    return 0 if ok else 1


if __name__ == '__main__':
    raise SystemExit(main())
