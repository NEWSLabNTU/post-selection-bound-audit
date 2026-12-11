import json
from pathlib import Path

from build_job_signoff import bound_modules
from inspect_job_basis import sha

HERE = Path(__file__).resolve().parent
REVIEW = HERE / "review_bytes/job"


def main():
    payload = json.loads((REVIEW / "job_payload.json").read_bytes())
    job = json.loads((REVIEW / "job.json").read_bytes())
    native = bound_modules(payload)
    config = native["run_config"](payload["runs"][0], {"frozen_sha": job["frozen_sha"]})
    raw = native["config_bytes"](config)
    expected = "6db3b2386be7e9fe81a90599df7901efb6f71fb32551f79b152a9bca075b7096"
    observed = sha(raw)
    print(json.dumps({"expected_native_preview_sha256": expected, "observed": observed}))
    if observed != expected:
        raise ValueError("native config digest differs")
    with (HERE / "PREVIEW_NATIVE_CONFIG_CANONICAL.json").open("xb") as stream:
        stream.write(raw)


if __name__ == "__main__":
    main()
