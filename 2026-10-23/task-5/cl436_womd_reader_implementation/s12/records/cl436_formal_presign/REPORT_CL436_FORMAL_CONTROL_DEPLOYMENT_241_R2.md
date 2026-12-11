# CL436 formal controller staging on 241

Tier 0 - staging is confined to the approved formal home task root and is recoverable without consuming a read. [N01]
Action: none

SSH request #5947 completed with exit 0 on `newslab-server-241`. The request created `history`, `audit`, `capture`, `control`, `tmp` and `cache` under `/home/thsxw/cl436_womd_reader/formal_dev35_evo20`. All six resolved to their named paths on device 2065, the `/home` device [C01]. The EVO device was 66308. The original deployed `check_layout` passed, and the receipt records zero nested task mounts. [C01][C02][C03]

| File staged under formal `control` | Bytes | SHA-256 |
| --- | ---: | --- |
| `formal_serial_controller.py` | 10,004 | `8775e2267bc12f00f8ba36c68493f88793cf46a85f2b1f425758982371079006` [C01][C04] |
| `a_control.py` | 7,238 | `1ec245985b8daa5bc77c0a20211080c4cc1b27c53a8fc3077eaf0f76b8ce46f7` [C01][C05] |
| `build_a_release.py` | 7,677 | `ddc7f12a99eb4f1ff850fc0acbb82c736a891e70b8ec43429a6f0a21df2ef34f` [C01][C06] |

Each target was created exclusively from its pinned short-rehearsal counterpart and then read back. The run root, admission lock and admission JSONL were absent before and after staging. The controller was loaded under a static check name, and only its layout function was called [C01][C03].

## Separate source authorization hold

Formal source authorization remains held for the full CL250 S1 Track ID count join and S3 per-file converted-scene digest register, covering the 5,867 pre-native scenes. The earlier pre-sign record identifies the producer and the decision required if an approved S3 register is unavailable. Owner issuance remains separate. [C07][N01]

```claims
C01 | sha | cl436_womd_reader_implementation/s12/records/cl436_formal_presign/FORMAL_CONTROL_LAYOUT_241.json | 539e080b522aa5a7256a35ba046c2ea53249f32d3dcdd7e2925139b5bfe05833
C02 | sha | cl131_post_seed2_tools/phase_b/ssh_log/5947_10.4.42.241/meta.json | f706621384aff6474d1438294a59886f6b49d0e54125c796a49f840a4146af89
C03 | sha | cl436_womd_reader_implementation/s12/records/cl436_formal_presign/STAGE_FORMAL_CONTROL_241.sh | 78513017078a60f7a05dfb20ec8f0e774b73e379e4f170e00f2c992b92c27dca
C04 | sha | cl436_womd_reader_implementation/s12/records/cl436_formal_evo_short/formal_serial_controller.py | 8775e2267bc12f00f8ba36c68493f88793cf46a85f2b1f425758982371079006
C05 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep_r3/a_control.py | 1ec245985b8daa5bc77c0a20211080c4cc1b27c53a8fc3077eaf0f76b8ce46f7
C06 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep_r3/build_a_release.py | ddc7f12a99eb4f1ff850fc0acbb82c736a891e70b8ec43429a6f0a21df2ef34f
C07 | sha | cl436_womd_reader_implementation/s12/records/cl436_formal_presign/REPORT_CL436_FORMAL_PRESIGN_R2.md | defd67ab72248f0ca5b346c1576dc76838889fb69eecdbbe0a07f217cee69aaf
N01 | nocode | Owner's staging-only scope and separate source and issuance hold.
```
