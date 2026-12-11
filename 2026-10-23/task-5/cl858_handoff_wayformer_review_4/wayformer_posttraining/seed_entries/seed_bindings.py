"""Checkpoint and release bindings for Wayformer seeds 07 and 08."""

CHECKPOINTS = {
    20261007: "1ed3f76a4214269f7747a1ed8fc7f471424283b3fe13979ca42d585a2f3cd98f",
    20261008: "112099a1fc6f7e1a8368616cf1ea99ed418860bde45c550aedfb959f941f33d5",
}
# Populate from the accepted ledger deliveries in the reviewed release.
FORMAL_INDICES = {}
CERTIFICATE_INDICES = {}


def bind_formal(request, ledger):
    seed = request["seed"]
    if type(seed) is not int or seed not in CHECKPOINTS:
        raise ValueError("unsupported scoring seed")
    if ledger.header["model"]["checkpoint_sha256"] != CHECKPOINTS[seed]:
        raise ValueError("formal checkpoint differs from selected seed")
    if request["split"] == "dev" and FORMAL_INDICES.get(seed) != ledger.sha256:
        raise ValueError("formal index lacks a matching release binding")
