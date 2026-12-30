# A24 AutoBot authority placement template

Tier 1 - Local administrative handoff for the original holder [C01][C02][C03][C04].
Action: none

## Private keeper inputs

- **Original STATUS.** The original CL436 holder uses the historical STATUS binding recorded in the formal terminal administrative receipt. The accepted terminal report binds that record in C02. The private keeper reference already has a slot in the authority draft [C05][C06].
- **Original draw.** The original CL436 holder supplies the original draw evidence reference already carried in the draft. The draw root retains its null whole-file digest and is validated under the accepted semantic-root procedure [C05].
- **Original common axis.** Research 11 supplies its own same-domain custody reference for the original axis. Its whole-file digest follows the same null semantic-root convention. Coordinator issuance binds the complete authority bytes after the holder and receiver entries are authenticated [C05].
- **Issuer handoff.** Through the existing protected channel, the coordinator supplies the complete issued `authority.json` and a separate one-line `release.sha256` containing the independently issued digest. The template uses that digest and leaves the issued JSON bytes intact [C05][C07][C08].

## Execution after a placement dispatch

The original operator supplies these environment values inside the protected original-domain session. The two files belong in the private issuer directory [C05][C07][C08].

| Environment variable | Operator input |
| --- | --- |
| `A24_ORIGIN_HOST` and `A24_ORIGIN_USER` | Host and account from the approved original installation context [C01][C08]. |
| `A24_ADMIN_DIR` | Absolute canonical path of the existing private installation administration directory [C07][C08]. |
| `A24_ISSUANCE_DIR` | Separate absolute canonical private issuer directory holding the coordinator's two authenticated files [C05][C08]. |

Run the template with the original approved Python in isolated mode. The invocation below assumes that its ordinary reviewed bytes are already available in the original-domain operator's working directory [C01][C07][C08].

```bash
python -IB place_ab_a24_authority_30l.py
```

The template binds the approved installed holder bytes, authenticates the packet against the issuer's release digest, and examines both authority destinations before writing. It creates the administrative copy exclusively and invokes the original `place` entry for exclusive stage placement and readback [C07][C08]. The fixed successful state is `A24-AB-30G-01 AUTHORITY-PLACED`. A refusal leaves any existing state for the original holder [C07][C08]. Business execution requires a separately issued authorization and entry after placement [C01][C03][C05].

The local evidence covers a syntax parse and the predeclared non-Linux rejection. The real protected placement remains unobserved [C08][C09].

```claims
C01 | sha | cl_mainline_coord_resume_20261226/takeover/A24_AB_STAGE_30L.md | 7ebdf384b4fffeea7be6618c5637ee37ddae34c6ad34c2313efdcfece8aa4f64
C02 | sha | cl_mainline_coord_resume_20261226/takeover/CLAIMS_A24_AB_STAGE_30L.txt | cdfc9128eb64ee6b6c310b6a381ede6672c3485b52ec8eab2eec4e14aaccbccb
C03 | sha | cl_mainline_coord_resume_20261226/takeover/W06_A24_SCOPE_30K.md | de6a79293f3f1634d5f86fba0830c895df00d1ebcc802978dd4d9b43c19b2286
C04 | sha | cl_mainline_coord_resume_20261226/takeover/CLAIMS_W06_A24_SCOPE_30K.txt | a678119637d77796246dbcb543d766fb2cdc8c61f7ab816d9350a48ef04d8bb9
C05 | sha | cl436_womd_reader_implementation/s12/records/aux_29l_envelope/step_p/issue/step_q/step_q4/step_q5/step_q7/step_30g/a24_live/HANDOFF_AB_A24_ROOTS_241_r2.md | 49021091a05d290fd6014620166488f78410745cc088c0c3b058205c4973ba85
C06 | sha | cl436_womd_reader_implementation/s12/records/cl436_formal_presign/REPORT_CL436_FORMAL_TERMINAL_241.md | 7c1ff9448c66de5898f047ae386c90504ecad3e912967f6f192b777c8ecd831a
C07 | sha | cl436_womd_reader_implementation/s12/records/aux_29l_envelope/step_p/issue/step_q/step_q4/step_q5/step_q7/step_30g/a24_live/hold_ab_a24_241.py | abf6c70657a47b45ebd23f0a5a518971cc9981505fa75e28b1405eba0e6676d0
C08 | sha | cl436_womd_reader_implementation/s12/records/aux_29l_envelope/step_p/issue/step_q/step_q4/step_q5/step_q7/step_30g/a24_live/place_ab_a24_authority_30l.py | 78119575e3227905d675e32089c68f5cd2d3a5c7c6676e7ba4fc4f7d1d413a79
C09 | sha | cl436_womd_reader_implementation/s12/records/aux_29l_envelope/step_p/issue/step_q/step_q4/step_q5/step_q7/step_30g/a24_live/records/authority_place_30l_local.txt | 35d520a6dbadaf4e1bf8a8cc0fc0ac036695c743e75b228d8893d9c5b429c391
```
