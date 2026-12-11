# V0 preserved-failure retry execution preparation report V1

## Outcome

Two one-parent bundles were generated locally with reviewed retry preparer v2. Both strict local validations returned exit code 0. No server connection, real-policy change, DB/map/array read or GPU use occurred.

`v0r01` is the only candidate for the next reviewed execution. `v0r02` is retained as a non-executable preview because both bundles pin V0 ledger revision 266. If `v0r01` succeeds, the second retry must be rebuilt from the new ledger; executing the preview would correctly fail the latest-ledger gate.

## V0R01

- parent: `2021.07.22.17.54.22_veh-17`
- plan: `61ddbf6bb7ebde5795442eef1217ff81101c6ddbafe063472954aeef6ebfe48b`
- retry approval: `9e1a437e82cad4a09d8c79b48f7a52b7adc11a099b40a081ee3196925291ba86`
- validation spec: `bd6ccef0feafff068f8b13f04155566fbe5aa4c1bcffc07a0254556b92d1e0b9`
- validation result: `d6ef3e3c285b167d457a1066fc994a3caf293c37f9ad7890ca2f6024589b385b`
- status: `STRICT_BUNDLE_VALIDATED_LOCAL_ONLY_NOT_AUTHORIZED`

## V0R02 preview

- parent: `2021.07.23.00.10.00_veh-47`
- plan: `d51bef2bb4f6d512cea4e3524f882de39df7e2856ae61491c004fa8d29aa46c0`
- retry approval: `11d2e031ee8394356775a3116a887094eb729b388accf7b7255c18636f70c64f`
- validation spec: `3e7c3c00508e709d6159bddc3c4f57d884b637b44cd2bfa3fb94468298fb3770`
- validation result: `ab389d2e00b4055b4ee49fd72541e07dfb6aefa3544c2cb9344d70afd02eda17`
- status: `STRICT_BUNDLE_VALIDATED_LOCAL_ONLY_NOT_AUTHORIZED; STALE_AFTER_V0R01_SUCCESS`

The initial validation-spec attempts are retained: they failed closed because required validation-envelope fields and then the canonical built-batch-spec identity were absent. Neither refusal connected to the server or changed either bundle.

