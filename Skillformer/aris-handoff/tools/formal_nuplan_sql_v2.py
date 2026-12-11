"""R03 read-only execution of the unchanged four nuPlan token query functions.

nuPlan's stock query_session opens SQLite in its default mode. This adapter
binds private function globals to a read-only executor instead; installed
modules and their global execute_one/execute_many functions are never changed.
"""
from contextlib import closing
import sqlite3
from pathlib import Path
from types import FunctionType, SimpleNamespace

from formal_data_boundary_v2 import require

QUERY_NAMES = ("get_ego_state_for_lidarpc_token_from_db", "get_tracked_objects_for_lidarpc_token_from_db",
               "get_roadblock_ids_for_lidarpc_token_from_db", "get_traffic_light_status_for_lidarpc_token_from_db")


def connect_readonly(db_file):
    path = Path(db_file)
    require(path.is_absolute() and path.is_file(), "only an existing explicit local DB may be opened")
    connection = sqlite3.connect(path.as_uri() + "?mode=ro&immutable=1", uri=True)
    connection.row_factory = sqlite3.Row
    allowed = {sqlite3.SQLITE_SELECT, sqlite3.SQLITE_READ, sqlite3.SQLITE_FUNCTION}
    connection.set_authorizer(lambda action, arg1, arg2, database, origin:
                             sqlite3.SQLITE_OK if action in allowed else sqlite3.SQLITE_DENY)
    return connection


def execute_one(query, parameters, db_file):
    with closing(connect_readonly(db_file)) as connection:
        with closing(connection.execute(query, parameters)) as cursor:
            return cursor.fetchone()


def execute_many(query, parameters, db_file):
    with closing(connect_readonly(db_file)) as connection:
        with closing(connection.execute(query, parameters)) as cursor:
            yield from cursor


def readonly_queries():
    from nuplan.database.nuplan_db import nuplan_scenario_queries
    functions = {}
    for name in QUERY_NAMES:
        original = getattr(nuplan_scenario_queries, name)
        namespace = dict(original.__globals__, execute_one=execute_one, execute_many=execute_many)
        function = FunctionType(original.__code__, namespace, name, original.__defaults__, original.__closure__)
        function.__kwdefaults__ = original.__kwdefaults__
        functions[name] = function
    return SimpleNamespace(**functions)
