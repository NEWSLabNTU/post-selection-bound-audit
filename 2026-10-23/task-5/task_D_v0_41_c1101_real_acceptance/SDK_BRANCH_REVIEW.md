# Actual installed serial SDK branch

The installed file paths and complete hashes are in SDK_SOURCE_MANIFEST.json.
This was a read-only source capture, without SDK imports or server file writes.

The C anchor adapter checks the supplied DB is a regular file below the bound
DB root before constructing NuPlanScenario. Its constructor calls
download_file_if_necessary; the inspected implementation returns immediately
for that existing local path. The missing-file remote/blob-store branch is not
part of this accepted input path, and no credentials/download are authorized.

NuPlanScenario obtains timestamps and sensor tokens through the synchronous
scenario-utils/DB generators. The actual ScenarioNet convert_nuplan_scenario
calls extract_traffic, extract_traffic_light, route correction and map feature
extraction synchronously. C does not call get_nuplan_scenarios, Hydra's scenario
builder, or its worker setup path. The inspected direct conversion functions
contain no explicit child launch/detach call. SDK module imports still import
other modules; their compatibility is to be tested by the unchanged guarded
worker, not presumed from this limited source review.

This is limited static call-path evidence, not a whole-repository audit or an
absolute assertion about native-library direct syscalls. Any actual protected
launch incompatibility will fail closed and be reported without disabling C's
boundary. The 151+1 run, if successful, only establishes that concrete path.
