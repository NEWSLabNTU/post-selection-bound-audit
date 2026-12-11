"""Read only the named generated bundle. Role boundaries precede file opens."""
from pathlib import Path, PurePosixPath
import stat

from .common import digest, load, require, valid_sha

PROJECT = Path(__file__).resolve().parents[1]
MODE = "production_rehearsal"
FIELDS = ["center_gt_trajs", "center_gt_trajs_mask"]
PURPOSES = ("minimum_usability_gate", "scoring")
ARM_FILES = {"ledger", "cache", "features", "metadata", "truth", "checkpoint", "window_list",
             "matched", "scene_manifest", "scene_root", "t1_book", *PURPOSES}
DIRECTORIES = {"ledger", "cache", "features", "scene_root"}


def relative(value):
    require(isinstance(value, str) and value and "\\" not in value and ":" not in value,
            "non-relative or ambiguous input path")
    parts = value.split("/")
    require(all(part not in {"", ".", ".."} for part in parts), "unsafe input path components")
    return PurePosixPath(value)


def confined(root, name, *, directory=False):
    relative_path = relative(name)
    path = root
    for part in relative_path.parts:
        path = path / part
        info = path.lstat()
        require(not stat.S_ISLNK(info.st_mode) and not getattr(info, "st_file_attributes", 0) & 0x400,
                "aliased input path")
    require(path.is_dir() if directory else path.is_file(), "wrong input path kind")
    return path


def request_path(value):
    base = PROJECT / "records"
    path = Path(value)
    require(path.is_absolute() and path.is_relative_to(base), "request is outside the local rehearsal records")
    relative_name = path.relative_to(base).as_posix()
    require(path.name == "request.json" and len(relative(relative_name).parts) >= 2,
            "request name or bundle path is not admitted")
    return confined(PROJECT, path.relative_to(PROJECT).as_posix())


def marker(path):
    return "scene" if "scenes" in path.parts else "truth" if path.name == "labels.h5" else None


class InputInventory:
    def __init__(self, root, reference):
        self.root = root
        manifest = confined(root, reference["path"])
        require(manifest == root / "inputs" / "inventory.json" and digest(manifest) == reference["sha256"],
                "input inventory pin differs")
        data = load(manifest)
        require(isinstance(data, dict) and bool(data), "invalid input manifest")
        self.pins = {}
        for name, sha in data.items():
            path = relative(name)
            require(path.parts[0] == "inputs" and valid_sha(sha), "input not in generated namespace")
            self.pins[name] = sha
            # lstat only. Scene and H5 bytes belong to their admitted stages.
            confined(root, name)

    def file(self, name, *, realm=None, content=True):
        path = relative(name)
        require(name in self.pins and marker(path) == realm, "input absent or belongs to another phase")
        physical = confined(self.root, name)
        if content:
            require(digest(physical) == self.pins[name], "generated input bytes differ: " + name)
        return physical

    def ref(self, reference):
        name = reference["path"]
        require(self.pins.get(name) == reference["sha256"], "request reference differs from inventory")
        return self.file(name)

    def arm_files(self, descriptor, name, arm):
        require(set(descriptor) == ARM_FILES, "native arm input roles differ")
        prefix = PurePosixPath("inputs") / (name + "_" + arm)
        result = {}
        for role, value in descriptor.items():
            item = relative(value)
            require(item.is_relative_to(prefix), "arm input namespace differs")
            if role in DIRECTORIES:
                result[role] = confined(self.root, value, directory=True)
                require(any(relative(k).is_relative_to(item) for k in self.pins), "directory missing pinned members")
            else:
                realm = "truth" if role == "truth" else None
                result[role] = self.file(value, realm=realm, content=realm is None)
        require(result["truth"].name == "labels.h5" and result["scene_root"].name == "scenes",
                "native arm source roles are mislabeled")
        return result

    def nested(self, base, name, *, realm=None, content=True):
        relative(name)
        return self.file((base / name).relative_to(self.root).as_posix(), realm=realm, content=content)

    def check_tree(self, base):
        prefix = base.relative_to(self.root).as_posix() + "/"
        for name in self.pins:
            if name.startswith(prefix):
                self.file(name)

    def path_pin(self, path):
        name = path.relative_to(self.root).as_posix()
        require(name in self.pins, "path is not in the fixed input inventory")
        return self.pins[name]


def immutable_inputs(root, inventory, reference):
    original = load(inventory.ref(reference))
    require(isinstance(original, dict) and bool(original), "P6 stand-in baseline missing")
    observed = {}
    for name, sha in original.items():
        require(relative(name).is_relative_to(PurePosixPath("inputs/p6_originals"))
                and inventory.pins.get(name) == sha, "P6 stand-in protection list differs")
        observed[name] = digest(inventory.file(name))
    require(observed == original, "P6 stand-in differs")
    return observed


def identity_fields(candidate):
    return {key: candidate[key] for key in ("arm", "seed", "native_run_id", "checkpoint_sha256", "epoch", "cut_sha256", "recipe_sha256")}


def registration_form(root, candidate, purpose, *, sources, implementation, source_binding, a1_identities):
    require(purpose in PURPOSES, "unsupported registration purpose")
    joint = purpose == "minimum_usability_gate"
    return {
        "schema": "cl770-fake-registration-v1",
        "legal_effect": "none_local_rehearsal_only",
        "bundle": str(root),
        "fixed_registry": str(root / "registry"),
        "identity": identity_fields(candidate),
        "purpose": purpose,
        "split_for_native_parser": "dev",
        "view": "matched" if joint else "full",
        "fields": FIELDS,
        "joint_A1_A2": joint,
        "A1_policy": ("matched scenes, sdc_id, ego type and state.valid[0:51]; document with A2"
                      if joint else None),
        "expected_A1_identities_sha256": a1_identities if joint else None,
        "source_pins": sources,
        "implementation_sha256": implementation,
        "upstream_binding_sha256": source_binding,
    }
