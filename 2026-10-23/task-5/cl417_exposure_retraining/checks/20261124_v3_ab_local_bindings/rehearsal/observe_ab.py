"""Decode recorded offline evidence. This module performs no live collection."""
import base64
import json


def unique_object(pairs):
    result = {}
    for name, value in pairs:
        if name in result:
            raise ValueError(f"duplicate key: {name}")
        result[name] = value
    return result


def invalid_constant(value):
    raise ValueError(f"invalid JSON value: {value}")


def read_json(raw):
    return json.loads(raw, object_pairs_hook=unique_object, parse_constant=invalid_constant)


def snapshot(observation):
    if observation.get("evidence_kind") != "synthetic-offline":
        raise ValueError("this checker accepts offline synthetic evidence only")
    parts = {}
    for key in ("initial_record", "first_forward", "initial_state"):
        parts[key] = base64.b64decode(observation["raw_b64"][key], validate=True)
    return parts, read_json(parts["initial_record"]), read_json(parts["first_forward"])


def order_positions(events, names):
    positions = []
    for name in names:
        matches = [index for index, event in enumerate(events) if event["kind"] == name]
        if len(matches) != 1:
            return None
        positions.extend(matches)
    return positions
