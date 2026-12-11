import json
import platform
import sys
import unittest

import test_rchar_formula_v2_draft


def main():
    print(json.dumps({
        "schema": "skillformer_rchar_formula_v2_synthetic_test_run_v1",
        "interpreter": sys.executable,
        "python_version": platform.python_version(),
        "data_scope": "synthetic_integer_arithmetic_only",
        "network_used": False,
        "server_used": False,
        "arrays_opened": False,
    }, sort_keys=True))
    suite = unittest.defaultTestLoader.loadTestsFromModule(test_rchar_formula_v2_draft)
    result = unittest.TextTestRunner(stream=sys.stderr, verbosity=2).run(suite)
    return 0 if result.wasSuccessful() else 1


if __name__ == "__main__":
    raise SystemExit(main())
