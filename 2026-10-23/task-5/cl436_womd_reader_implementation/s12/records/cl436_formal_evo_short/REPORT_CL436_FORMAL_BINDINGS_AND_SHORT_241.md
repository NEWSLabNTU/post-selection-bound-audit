# CL436 formal bindings and short stand-in on 241

Tier 1 - Review packet for local and on-host administrative evidence. This record prepares a separate future issuance.

Action: none

## Short rehearsal outcome

The single stand-in child was seed 20261006, PID 1670921, under the one-off run root `/home/thsxw/cl436_womd_reader/formal_dev35_evo20_short01/run-root`. Its exit and the controller exit were both 0. The controller measured 70.495 seconds from start intent to child reap. The external entry reported 70,000,000,000 archived bytes and 20,000,000,000 effective bytes. The candidate Writer stayed on its original code path. The administrative receipt confirmed one synthetic access record and the controller recorded completion for seed 20261006 alone [C01][C02][C03][C10][C11][C12][C20][C22].

The prelaunch estimate reused the 160-window fabricated recipe. The earlier receipt interval from request 5601 to request 5606 bounded a larger acceptance sequence at 302 seconds. That evidence supported an estimate below three hours for this separate seed. It did not serve as a bound on a formal-size seed [C03][C16][C17][C18][C23].

## Which manifest the child passed

The controller invoked the original entry with `--mode standin`, the explicit stand-in release, its digest and a fresh external history. The candidate verifies the release, calls `match_manifest` and writes the run release record before provider selection. The child-written `run/RELEASE.json` records both the actual release digest and the manifest digest in `code_manifest_sha256`. The controller matched it to the explicit launch plan and recorded it with the child PID and history [C03][C04][C10][C11][C13][C14][C19].

The stand-in release's `final_code_freeze` item references the manifest and credential. The credential embeds the same manifest and digest. The formal draft references its separate manifest in the corresponding item. The preparer reused the cohort, release and code-binding helpers, collecting the common code sections via the deployed formal entry's override and import paths [C05][C06][C08][C09][C15][C18][C23].

## Offline comparison and formal review status

The downloaded manifests match on `files` (**101 entries**) and `versions` (**2 entries**, Python 3.10.22 and NumPy 2.2.6). The formal `inputs` segment (**75 entries**) equals the dev35 `cfg_inputs(FORMAL_CONFIG.json)` result offline. The stand-in `inputs` segment (**76 entries**) also equals its configuration derivative. Each release points to its own manifest. The compared segments require no adjudication [C03][C05][C06][C07][C08][C09][C14].

The formal config binds an 8,500,000,000-byte disk budget and 25,769,803,776-byte RAM budget. Its task root is `/home/thsxw/cl436_womd_reader/formal_dev35_evo20`. The formal release draft binds `/home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root`. The draft retains reusable administrative evidence and references the proposed final code manifest. Formal issuance, locator and annotation bindings, the designated existence check, and owner-issued credentials and timestamp remain pending. The prepared controller's real-mode branch waits for its separate issuance and admission evidence [C01][C03][C07][C08][C09][N01].

## Delivery identities

The exact JSON bytes and original child history are retained in `readback_5935/`. SSH request 5935 holds the raw receipt and byte-preserving export. The short receipt joins the host evidence with the PC-side comparison [C03][C10][C12][C21].

| Deliverable | SHA-256 |
| --- | --- |
| Formal external entry | `604a5dbc74adc67453be7521f88836491fd727a03ac2bc8bfa5718badb8aabee` [C02] |
| Serial controller | `8775e2267bc12f00f8ba36c68493f88793cf46a85f2b1f425758982371079006` [C01] |
| Short rehearsal receipt | `4efb8189d79c108b4c654eba1dce37c795c8754e54ec1335a4083d2eac37f256` [C03] |
| Stand-in release | `c4eec1b6fa297887682ddd5490d445490d342348360af8c2e325a7df092b4cea` [C05] |
| Stand-in code manifest | `5378951aeaf9fc10dbcd2653c4043566a11c3fb0f1262cf1065d3610245bfef5` [C06] |
| Formal config | `1eca6e2d8678da943eb76a801c85d4291fc2e419567f540f05cb1fb78b8bc8e1` [C07] |
| Formal release review draft | `6c96d48dc59e93f17d3c139c6e364625ff0236e5a9e6d2fb23db3ce536f1f940` [C08] |
| Formal code manifest | `c5b0a5cacfd94e18d1373f7d57d777783b05312c3140e1c4f0c87b9f39d25987` [C09] |
| Candidate release record after manifest match | `4aeeae5e8fd3a224504ff37f9c3d2f6e2a8d0c096759b5369d196cfc6bccfd4b` [C04] |

```claims
C01 | sha | cl436_womd_reader_implementation/s12/records/cl436_formal_evo_short/formal_serial_controller.py | 8775e2267bc12f00f8ba36c68493f88793cf46a85f2b1f425758982371079006
C02 | sha | cl436_womd_reader_implementation/s12/records/cl436_formal_evo_preaccess/formal_evo_entry.py | 604a5dbc74adc67453be7521f88836491fd727a03ac2bc8bfa5718badb8aabee
C03 | sha | cl436_womd_reader_implementation/s12/records/cl436_formal_evo_short/readback_5935/SHORT_REHEARSAL_RECEIPT.json | 4efb8189d79c108b4c654eba1dce37c795c8754e54ec1335a4083d2eac37f256
C04 | sha | cl436_womd_reader_implementation/s12/records/cl436_formal_evo_short/readback_5935/20261006_RUN_RELEASE_RECORD.json | 4aeeae5e8fd3a224504ff37f9c3d2f6e2a8d0c096759b5369d196cfc6bccfd4b
C05 | sha | cl436_womd_reader_implementation/s12/records/cl436_formal_evo_short/readback_5935/STANDIN_RELEASE.json | c4eec1b6fa297887682ddd5490d445490d342348360af8c2e325a7df092b4cea
C06 | sha | cl436_womd_reader_implementation/s12/records/cl436_formal_evo_short/readback_5935/STANDIN_CODE_MANIFEST.json | 5378951aeaf9fc10dbcd2653c4043566a11c3fb0f1262cf1065d3610245bfef5
C07 | sha | cl436_womd_reader_implementation/s12/records/cl436_formal_evo_short/readback_5935/FORMAL_CONFIG.json | 1eca6e2d8678da943eb76a801c85d4291fc2e419567f540f05cb1fb78b8bc8e1
C08 | sha | cl436_womd_reader_implementation/s12/records/cl436_formal_evo_short/readback_5935/FORMAL_RELEASE_REVIEW.json | 6c96d48dc59e93f17d3c139c6e364625ff0236e5a9e6d2fb23db3ce536f1f940
C09 | sha | cl436_womd_reader_implementation/s12/records/cl436_formal_evo_short/readback_5935/FORMAL_CODE_MANIFEST.json | c5b0a5cacfd94e18d1373f7d57d777783b05312c3140e1c4f0c87b9f39d25987
C10 | sha | cl436_womd_reader_implementation/s12/records/cl436_formal_evo_short/readback_5935/20261006_HISTORY.jsonl | 5b0fed4f44adcd7af9ee058e23f6169d552f03ac9029d11020dad5dd11a27057
C11 | sha | cl436_womd_reader_implementation/s12/records/cl436_formal_evo_short/readback_5935/ADMISSION.jsonl | 0d1813a8a86fb0606055e9bb463bb44bdb095ec554a12d0d63ddba7d3a505486
C12 | sha | cl131_post_seed2_tools/phase_b/ssh_log/5935_10.4.42.241/stdout.txt | 2443f71fbc80f6f640c7127df4b2984537bce777d3e40b0ba2f0d46b2a72a03a
C13 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/seed_main.py | c53e6535ce7602fc125ea339818069db215e3cf4b25d6b6c4c6d158b7fdc231a
C14 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/release.py | eff5a314389f556c0b5c170df13d9a8495ea97ca6369108fe8335afc6d1c6e27
C15 | sha | cl436_womd_reader_implementation/s12/records/cl436_formal_evo_short/readback_5935/STANDIN_FINAL_CODE_CREDENTIAL.json | 727e79b41739525730914657cf33015d5abe5e1e4d85b7dd8c8c4b407b46c018
C16 | sha | cl131_post_seed2_tools/phase_b/ssh_log/5601_10.4.42.241/meta.json | 218947cd4b92e84ea5aae139d2ad3a4787b0fe810536f49dc30a48bba605a660
C17 | sha | cl131_post_seed2_tools/phase_b/ssh_log/5606_10.4.42.241/meta.json | 7a05b7a75022209f43f7acc4f3904b3bd6f9630651699720e19dc6021af47fcc
C18 | sha | cl436_womd_reader_implementation/s12/records/cl436_formal_evo_short/prepare_review_and_short.py | 70b1cdcb5ee5da230961da27c4ef62c7afea14b29aade5903fb620f2c514a6cd
C19 | sha | cl436_womd_reader_implementation/s12/records/cl436_formal_evo_short/readback_5935/STANDIN_LAUNCH.json | 0f709ef8cefd2d8f22385a94c6e97eb5baa1a10fc790e6c63213db0d16c61558
C20 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/writers.py | 6a3935a6f2884f3500d3f1f0b91ab1e1b2ac3a15ed96b0f3569cded4b408caba
C21 | sha | cl436_womd_reader_implementation/s12/records/cl436_formal_evo_short/READ_CL436_SHORT_AND_REVIEW.sh | 420dd30603652c49317148b41296f612b7152328bbd4c35b4aa55509f4690315
C22 | sha | cl131_post_seed2_tools/phase_b/ssh_log/5934_10.4.42.241/stdout.txt | 4afb6fa851046f702fbfca7e349da7efc81a7fa8793e62f3e851b420182c4279
C23 | sha | cl436_womd_reader_implementation/s12/records/cl436_formal_evo_short/readback_5935/PREP_RECEIPT.json | 3049cae98206c43be8516bf7a60a04694dba990b502aae564f994126d34c7060
N01 | nocode | Owner scope allows one fabricated seed and review-only preparation of formal bindings. Formal issuance remains separate.
```
