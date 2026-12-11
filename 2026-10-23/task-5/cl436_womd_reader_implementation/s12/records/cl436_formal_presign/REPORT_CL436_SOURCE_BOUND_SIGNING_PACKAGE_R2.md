# CL436 source-bound release and signing package

Tier 3 - an incorrect binding could consume the one authorized read sequence. Hold issuance or execution if the bound identity or authorization differs [N01].
Action: none

The source-bound packet is ready for the owner's single signature [C01][C05]. The original dev35 `check_source_metadata` accepted the 5,867-scene source binding offline [C02][C04]. The issuer's `check-ready` rehashed 18 fixed files and checked the configuration, manifest, credential and path relationships [C01][C05][C06].

## Source identity and administrative read

SSH #5949 joined all 5,867 CL250 scene and SDC identities, including the nine native exceptions, across 20 bound sidecars and stage 0 [C07][C08][C09]. It checked all S2 scene and anchor timestamps against the original producer's first recorded read and reconciled per-shard counts and combined size of 4,106,434,404 bytes [C08][C09]. The S2 receipt retains the exact device, inode, size, ctime and mtime baseline [C08].

The R2 S3 script and its preceding synthetic receipt bind the same script digest [C10][C11]. The fixture passed multi-chunk hashing with one open and refusals for a pre-open mismatch, modification during reading and an out-of-scope path [C11]. The separate 241 probe matched Python and GNU stat on the device, inode, length and nanosecond timestamps of the task controller [C12].

The governing documents require one authorized scan per formal seed and authentication of the actual bytes inside that scan [C13][C14]. The owner classified S3 as a separate administrative digest calculation. The review found no clause counting that calculation as a formal seed read [C13][C14][N01].

SSH #5951 completed one administrative streaming SHA-256 pass over the 5,867 named converted files [C15][C16][C17]. Each file's stat matched S2 both before and after hashing [C10][C15][C16]. R2 emitted a digest only after those guards passed [C10]. The intent was appended as entry 1 before SSH #5951 and the result as entry 2 after it [C15][C18][C19]. The after-intent digest matched the before-result digest. Both appends verified the bytes after flushing under an exclusive handle [C18][C19][C20].

## Fixed bytes and one owner signature

| Fixed file | SHA-256 |
| --- | --- |
| `FORMAL_RELEASE_SIGNING_PACKET.json` | `4dd8a3fbb629f3ef68dec1e2713d75ea765052ece82c333e47390e978dfe919b` [C01] |
| `FORMAL_RELEASE_PRESIGN_BODY.json` | `6ecee8caf7da4666a0b1017a72955c4e9ea3366c4cccd3a23aab0349dfc93f37` [C02] |
| `FORMAL_INPUT_INVENTORY_PRESIGN.json` | `0f34ac9bea75f69892b059123f7033ac9111ede304ece6fe62103c12689ed04f` [C03] |
| `ISSUE_CL436_FORMAL_RELEASE.py` | `2ad544615bcd13c573faf1529a2acc5d41c47eaafddd17eba24fc8ff75ea2599` [C06] |

The fixed body contains the exact locators, annotation digest and track counts, existence designation, seed order, run root, evidence roots, reused CL893 items and final manifest pointer [C02]. The input inventory binds the scientific inputs, source evidence and retained census dependency [C03]. The packet binds those files, the configuration and code manifest, observed layout, issuer and fixed plan fields [C01][C21][C22].

1. The owner signs `USER_RELEASE_RULING.md` once, naming the exact packet SHA-256 and formal run root. The owner records the genuine approval time with its UTC offset [C01][C06][N01].
2. Push the signed ruling and its packet digest through the established timestamp workflow. After verifying the actual push, record the observed commit, signed-ruling SHA-256, packet SHA-256 and genuine push time in `TIMESTAMP_RECORD.md` [C01][C06][N01].
3. Run the issuer with the independently verified digests for the packet, signed ruling, timestamp record and observed push commit. The issuer verifies these links and the time order. The coordinator authenticates the owner's signature and the repository push before supplying them [C06][N01].
4. The issuer generates the three credentials with the genuine approval time and their sorted evidence digests. `final_code_freeze` binds the exact code manifest and embeds its three sections and digest. `fresh_run_state` binds the static layout evidence and run root. `release_for_this_read` binds the signed ruling, fixed packet and same root. It then fills `RELEASE.json` with those credential pointers, the ruling and timestamp references and the observed push commit [C01][C02][C06][C21].
5. `FORMAL_ISSUANCE.json` binds the completed release digest, fixed packet, owner ruling, timestamp, signed inventory and fixed identities. `FORMAL_LAUNCH.json` binds the resulting issuance digest and the same release, alongside exact configuration, manifest, controller, entry, four phases and both support files [C01][C06][C22]. The output index gives the final plan digest for the controller's separate positional argument [C06].

The digest order is fixed packet → owner ruling → verified push and timestamp → credentials and release → issuance → launch plan → external launch-plan digest. Earlier artifacts in that order do not contain hashes of their consumers [C01][C06].

### Mechanical inputs

Put the following blocks inside the actual signed Markdown and post-push record, respectively. Values in angle brackets are supplied by the authorized issuer [C06][N01].

````text
```cl436-approval
{"decision":"approved","scope":"CL436 one formal WOMD read sequence","signing_packet_sha256":"<fixed packet SHA-256>","run_root":"/home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root","approved_at":"<actual approval time, ISO 8601 with offset>"}
```

```cl436-timestamp
{"push_commit":"<actual 40-digit commit>","ruling_sha256":"<actual signed ruling SHA-256>","signing_packet_sha256":"<same fixed packet SHA-256>","pushed_at":"<actual push time, ISO 8601 with offset>"}
```
````

From this directory, the verified issuer takes a fresh local output directory. This delivery used its `check-ready` entry [C05][C06].

```text
python -B ISSUE_CL436_FORMAL_RELEASE.py issue --packet-sha256 <fixed-packet-SHA256> --owner-ruling <actual-signed-ruling.md> --owner-sha256 <ruling-SHA256> --timestamp-record <actual-timestamp-record.md> --timestamp-sha256 <timestamp-SHA256> --push-commit <verified-commit> --out issued
```

The output index maps all thirteen items to `/home/thsxw/cl436_womd_reader/formal_dev35_evo20/bindings` [C01][C06]. The four fixed input files are `config.json`, `CODE_MANIFEST.json`, `SIGNED_INPUT_INVENTORY.json` and `FRESH_RUN_STATE_EVIDENCE.json`. The remaining files are the signing packet, ruling, timestamp, three credential JSONs, release, issuance and plan. The controller and both support files already passed static formal deployment verification in `control` [C01][C06][C21][C22].

S4 remains scheduled immediately before formal reading and after joint against the S2 baseline [C01][C08]. Formal launch requires separately issued access and log disposition, fresh admission and resource facts and the original release verification [C01][C13][N01]. The original reader still authenticates the bytes inside each seed's single formal scan [C13][C14].

```claims
C01 | sha | cl436_womd_reader_implementation/s12/records/cl436_formal_presign/FORMAL_RELEASE_SIGNING_PACKET.json | 4dd8a3fbb629f3ef68dec1e2713d75ea765052ece82c333e47390e978dfe919b
C02 | sha | cl436_womd_reader_implementation/s12/records/cl436_formal_presign/FORMAL_RELEASE_PRESIGN_BODY.json | 6ecee8caf7da4666a0b1017a72955c4e9ea3366c4cccd3a23aab0349dfc93f37
C03 | sha | cl436_womd_reader_implementation/s12/records/cl436_formal_presign/FORMAL_INPUT_INVENTORY_PRESIGN.json | 0f34ac9bea75f69892b059123f7033ac9111ede304ece6fe62103c12689ed04f
C04 | sha | cl436_womd_reader_implementation/s12/records/cl436_formal_presign/SOURCE_METADATA_ORIGINAL_CHECK.txt | feb854f8807c61d7ee1d1975691e50d1a51c5f814b6a67cde9b50bbb9ebdd05b
C05 | sha | cl436_womd_reader_implementation/s12/records/cl436_formal_presign/SIGNING_PACKET_OFFLINE_CHECK.json | b4ee28a4490ec73cf3f782568fe10fa5b7f02b61e9e7eace4f7073f5e2f6484e
C06 | sha | cl436_womd_reader_implementation/s12/records/cl436_formal_presign/ISSUE_CL436_FORMAL_RELEASE.py | 2ad544615bcd13c573faf1529a2acc5d41c47eaafddd17eba24fc8ff75ea2599
C07 | sha | cl436_womd_reader_implementation/s12/records/cl436_formal_presign/SOURCE_S1_METADATA_241.json | b09125ae8f819b6aea0601c2107fd39fb5fbe83161399d90f77dd55e72815d53
C08 | sha | cl436_womd_reader_implementation/s12/records/cl436_formal_presign/SOURCE_S2_STAT_241.json | c4dae83fa071ec0c95185662388f0ae9057d624f720c5a28ef18e4a563e34078
C09 | sha | cl131_post_seed2_tools/phase_b/ssh_log/5949_10.4.42.241/meta.json | 216a12dfd911304177f8e43e7710babad5f5742af187bdb5471af8497fd9c8fc
C10 | sha | cl436_womd_reader_implementation/s12/records/cl436_formal_presign/SOURCE_S3_HASH_R2.py | 7a2ea553a686f67c41452ba3ff40c02a5765a2bcb3573d5558259792f574184d
C11 | sha | cl436_womd_reader_implementation/s12/records/cl436_formal_presign/S3_SYNTHETIC_RECEIPT_R2.json | 9a74d7980500ac392f5ac781db101c32f00e2525e9967c81f78e54b78ebfa6d6
C12 | sha | cl436_womd_reader_implementation/s12/records/cl436_formal_presign/S3_STAT_SEMANTICS_241.json | 083a58037bbb13a2b596faf353edca0891aa388e3cf699554dc9cece4b25c572
C13 | sha | cl430_womd_reader_spec/out/SPEC_WOMD_READER_v0_3.md | 6c92681d478f87df574c718c68883c38b176be617af53fe08ccdb86e640e6c12
C14 | sha | cl428_womd_addendum04_freeze/WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C15 | sha | cl131_post_seed2_tools/phase_b/ssh_log/5951_10.4.42.241/meta.json | 74398d1a5a9594e60a6ceba6b0559fb625cd2b1fc38fbd99f9723f26d9a8aa9c
C16 | sha | cl436_womd_reader_implementation/s12/records/cl436_formal_presign/SOURCE_S3_SHA256_REGISTRY_241.json | 09154626d404f0a6fd7498ff701bcc9b3ffb0e197c163416102ba4d8b064ac34
C17 | sha | cl436_womd_reader_implementation/s12/records/cl436_formal_presign/S3_REQUEST_BINDINGS.json | d385a9e2ebf041ebae2364f4e4f86d94125542a8965d339ccaf5ab48cb758f2a
C18 | sha | cl436_womd_reader_implementation/s12/records/cl436_formal_presign/S3_LOG_intent_RECEIPT.json | 75383f3e3d9a3d6f642948d8d42414ac4dd8010b118471026b324022060b359d
C19 | sha | cl436_womd_reader_implementation/s12/records/cl436_formal_presign/S3_LOG_result_RECEIPT.json | ed51b3d662413e8114c0d9fe95f236cf62f01554e104a6e3b5f623c6a437df8c
C20 | sha | cl436_womd_reader_implementation/s12/records/cl436_formal_presign/APPEND_S3_ACCESS_RECORD.ps1 | c089163ffc6c496d6f8ba2d023dd02ce822f2a6d13e91bad2723d17f9ab741b4
C21 | sha | cl436_womd_reader_implementation/s12/records/cl436_formal_presign/FORMAL_CONTROL_LAYOUT_241.json | 539e080b522aa5a7256a35ba046c2ea53249f32d3dcdd7e2925139b5bfe05833
C22 | sha | cl436_womd_reader_implementation/s12/records/cl436_formal_evo_short/formal_serial_controller.py | 8775e2267bc12f00f8ba36c68493f88793cf46a85f2b1f425758982371079006
N01 | nocode | Owner messages authorize S1/S2, administrative S3 with sequenced logging, and source-bound review for one genuine signature. Formal launch and S4 have their separate timing.
```
