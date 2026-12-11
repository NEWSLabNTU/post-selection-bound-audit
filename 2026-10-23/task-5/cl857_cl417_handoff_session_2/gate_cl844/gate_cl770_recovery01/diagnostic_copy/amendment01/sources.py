"""Read the exact allowed baseline modules without executing legacy launchers."""

import importlib.util
from pathlib import Path
from types import FunctionType, SimpleNamespace

from .common import digest, require


D5_SHA = "acaa60645b0fdd740daf49e351d5a66aacf7c1a4cc370f110eecc2d569e78268"
REPORTS_SHA = "d37092dd8ee84b79ccd0d09c055fe702952acf068d08dbeee32dd1f7862f1907"


def module_at(name, path, expected):
    require(digest(path) == expected, "baseline source SHA differs")
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def baseline(t5):
    root = Path(t5) / "cl770_cl417_eval_implementation/cl770_resume_01/b_eval"
    d5 = module_at("cl770_bound_d5", root / "d5.py", D5_SHA)
    # The reports module has a single sibling import. Bind its globals without touching sys.modules.
    code = (root / "d5_reports.py").read_text(encoding="utf-8")
    require(digest(root / "d5_reports.py") == REPORTS_SHA and code.count("import d5\n") == 1,
            "baseline report dependency changed")
    namespace = {"__name__": "cl770_bound_reports", "__file__": str(root / "d5_reports.py"), "d5": d5}
    exec(compile(code.replace("import d5\n", "", 1), str(root / "d5_reports.py"), "exec"), namespace)
    return d5, SimpleNamespace(**{key: value for key, value in namespace.items() if not key.startswith("__")})
