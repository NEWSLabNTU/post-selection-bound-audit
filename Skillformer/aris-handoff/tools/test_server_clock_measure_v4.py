from __future__ import annotations

import hashlib
import json
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

import formal_scaleout_driver_v10 as driver
import server_clock_measure_v2 as target


NOW = datetime(2026, 10, 31, 8, 0, 0, tzinfo=timezone.utc)
EPOCH = int((NOW - datetime(1970, 1, 1, tzinfo=timezone.utc)).total_seconds())


def fake_mono(round_trip):
    values = iter([100.0, 100.0 + round_trip])
    return lambda: next(values)


def server_output(seconds, nanos=0):
    return ("%d.%09d\n" % (seconds, nanos)).encode("ascii")


class ClockMeasurementTests(unittest.TestCase):
    def measure(self, output, round_trip=2.0, code=0, stderr=b""):
        return target.measure(lambda: (code, output, stderr), now_fn=lambda: NOW,
                              mono_fn=fake_mono(round_trip))

    def test_offset_is_server_minus_midpoint(self):
        # Midpoint is NOW + 1 s; a server reading 240 s behind that gives -240.
        record = self.measure(server_output(EPOCH + 1 - 240))
        self.assertEqual(record["server_clock_offset_seconds"], -240)
        self.assertEqual(record["round_trip_seconds"], 2.0)
        self.assertEqual(record["measured_at_utc"], (NOW + timedelta(seconds=1)).isoformat())

    def test_fraction_rounds_toward_the_slower_value(self):
        record = self.measure(server_output(EPOCH + 1 - 240, 500000000))
        self.assertEqual(record["server_clock_offset_seconds"], -240)
        record = self.measure(server_output(EPOCH + 1 - 241, 999999999))
        self.assertEqual(record["server_clock_offset_seconds"], -241)

    def test_failures_are_refused(self):
        cases = [
            ({"output": server_output(EPOCH), "code": 255}, "ssh returned"),
            ({"output": server_output(EPOCH), "stderr": b"warning\n"}, "stderr"),
            ({"output": b"not a time\n"}, "output differs"),
            ({"output": server_output(EPOCH) + b"extra\n"}, "output differs"),
            ({"output": server_output(EPOCH), "round_trip": 10.5}, "round trip"),
        ]
        for kwargs, message in cases:
            with self.subTest(message=message):
                with self.assertRaisesRegex(target.Refused, message):
                    self.measure(**kwargs)

    def test_record_is_accepted_by_the_driver(self):
        record = self.measure(server_output(EPOCH + 1 - 240))
        with tempfile.TemporaryDirectory() as root:
            output = Path(root).resolve() / "clock.json"
            target.write_record(output, record)
            pin = {"path": str(output), "sha256": hashlib.sha256(output.read_bytes()).hexdigest()}
            value = driver.validate_clock_measurement(pin, -240, NOW + timedelta(minutes=5))
            self.assertEqual(value, record)
            with self.assertRaises(OSError):
                target.write_record(output, record)

    def test_policy_must_authorize_this_tool(self):
        with tempfile.TemporaryDirectory() as root:
            path = Path(root) / "policy.json"
            entry = {"server_clock_measurement_authorized": True, "execution_forbidden": False,
                     "approved_tool_sha256": target.sha256_file(target.__file__)}
            path.write_bytes(json.dumps({"clock": entry, "closed": dict(entry, execution_forbidden=True)}).encode())
            digest = target.sha256_file(path)
            target.require_policy(path, digest, "clock")
            with self.assertRaisesRegex(target.Refused, "switch is closed"):
                target.require_policy(path, digest, "closed")
            with self.assertRaisesRegex(target.Refused, "switch is closed"):
                target.require_policy(path, digest, "absent")
            with self.assertRaisesRegex(target.Refused, "SHA-256 differs"):
                target.require_policy(path, "0" * 64, "clock")

    def test_real_policy_does_not_authorize_it(self):
        real = Path(__file__).resolve().parents[1] / "config" / "execution_policy.json"
        with self.assertRaises(target.Refused):
            target.require_policy(real, target.sha256_file(real), "server_clock_measurement_v1")


if __name__ == "__main__":
    unittest.main(verbosity=2)
