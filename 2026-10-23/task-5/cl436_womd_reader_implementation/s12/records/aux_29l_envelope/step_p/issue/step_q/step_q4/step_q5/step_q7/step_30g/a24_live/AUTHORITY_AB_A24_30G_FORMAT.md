# A24-AB-30G-01 authority projection

The coordinator binds the SHA-256 of the completed, authenticated `authority.json` to the exact one-time release and the PC sender argument. The original holder stages those bytes at `/home/thsxw/cl436_womd_reader/a24_ab_direct_30g/authority.json`, mode 0600, on 241. The JSON file is absent from the ordinary stage archive. Its digest checks the transfer and binding after the coordinator has authenticated the source evidence.

| JSON key | Exact value or original provider |
| --- | --- |
| `attempt`, `purpose` | `A24-AB-30G-01`, `CL436-A24-AutoBot`. |
| `release_ref` | The actual one-time release reference supplied by the coordinator. |
| `owner_score_sha256` | `4e5777667ffc186c55f044fb2890f7a5ab3966f5f25ef5e51eefdbdc15d2bce5`, the bound owner approval for the three packs. |
| `owner_forecast_sha256` | `6385031bacec1b8a57184a80a35c35d97a4648e54133567a4d48833d3f4e6c20`, the owner decision covering the original eligible forecast fallback. |
| `control_roots` | The exact three roles `original-status`, `original-draw-receipt`, `original-common-axis`. Each value has `sha256` and a nonempty `evidence_ref` from the original keeper. CL436 supplies the original status and shared draw receipt commitments. Research 11 supplies the original same-domain receipt commitment for the permitted axis projection. |
| `scores` | Seed keys `20261006`, `20261007`, `20261008`. Each seed has the fields below from the original CL436 score custodian. |
| `forecasts` | The same three seed keys. Each has `evidence_ref` from the original label-free forward custodian, the issued configuration's `header_sha256` and `index_sha256`, and verified `label_free` equal to true. The evidence ties the approved scope to that original ledger. Leaf digests are selected at the original invocation from the already authenticated INDEX and eligible window order. |

Per seed in `scores` the holder supplies `evidence_ref`, `writer_manifest_sha256` equal to `c5b0a5cacfd94e18d1373f7d57d777783b05312c3140e1c4f0c87b9f39d25987`, verified `same_original_writer` equal to true, and the `columns` list `window_ids_json`, `offsets`, `top1_ade`, `pw_ade`, `min_ade`, `top1_mode`. Verified `no_truth_payload` is true and verified `physical_read_prohibited` is false for each exact original product. These are fields for authenticated facts, with absent or contradictory findings held. The original signed status and each seed's product manifest independently supply the exact archive SHA during the call. The holder checks writer provenance and physical-read restrictions before opening an archive.

Evidence references are administrative identifiers resolved within the original domain. Keep the packet and its sources within that domain. This format describes the packet and carries no issuance or attestation.
