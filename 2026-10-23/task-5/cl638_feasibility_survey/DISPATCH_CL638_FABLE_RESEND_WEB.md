# CL638-F resend: the same packet to Fable 5.2, this time with web access

Tier 1 - if this is wrong we lose one API call; recovered by sending again.
Action: run [a copy of SEND_CL638_FABLE.py with web tools]
Written 2026-11-23 23:35 by the reviewer, under release CL635. To the session that delivered `T5\cl638_feasibility_survey_fable\ANSWER_CL638_FABLE.md` [C02]. Inputs: the packet r2 [C01] and your send script [C03]. Writes: new files in `T5\cl638_feasibility_survey_fable\` with suffix `_r2`; nothing else. Spend: one API call. Downstream: the second, independent answer to sections A and B of the packet.

## Why

Your first call gave Fable no web tools: the request body has model, max_tokens and messages, and no tools [C04], and the added line told it it had no web access [C05]. Fable then stopped at the packet's section 4 stop condition and could not answer A3 or B. That gap came from the packet, which asked for public URLs and licences without arranging web access for recipient (b); it is not your error. The first answer stays as delivered and is not edited.

## What to do

1. Copy `SEND_CL638_FABLE.py` to `SEND_CL638_FABLE_r2.py`. Change these things and nothing else:
   - enable the API's server-side web search tool and web fetch tool in the request (you choose the tool versions the API currently accepts for this model; record them);
   - replace the added line with: "You are recipient (b). You have web search and web fetch in this call; cite a URL for every fact about a paper or repository and mark anything without one as 'unsourced'. You cannot open local paths: for step 0, the packet's receipt is `CLAIMS_PACKET_CL638_FEASIBILITY_SURVEY_r2.txt`, which ends in RESULT: PASS and names digest <PACKET_SHA>. Answer in English." Fill `<PACKET_SHA>` from the script's own `PACKET_SHA` constant, which the script already asserts against the packet bytes [C01].
   - write every output under a name ending in `_r2` (request, raw response, answer, meta), so the first round's files are untouched.
2. Sections 1-6 of the packet go byte-identical, as before, with the same six attached files and the same digest checks.
3. Independence: do not attach, paste or mention the Codex report or anything under `T5\cl638_feasibility_survey_codex\`, and do not open it yourself.
4. Run once. If the API refuses the tool definition, fix the tool fields and retry; record each attempt. Do not change the packet text to get a call through.
5. Deliver: `SEND_CL638_FABLE_r2.py` with its SHA-256 and its diff against the first script; the raw response; the extracted answer; a meta file listing the tools enabled, the number of web searches and fetches the response shows, and the stop reason; one SHA256SUMS file over the `_r2` files.

## Stop and ask

- The answer again says it has no web access, or the response shows zero searches: stop and report; do not resend a third time.
- Anything in this dispatch you do not understand.

Check discipline: `T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md` [C06], rules from the line `---` to the end.

```claims
C01 | sha | T5\cl638_feasibility_survey\PACKET_CL638_FEASIBILITY_SURVEY_r2.md | 0834bb9291c914435455209a5c46d582fb2a021bc37745c41000e781544fcbc9
C02 | sha | T5\cl638_feasibility_survey_fable\ANSWER_CL638_FABLE.md | d1e997135116a0c441445d7aaaff59eeeb0110a15f2255fd5b6ace9ffad70062
C03 | exec | T5\cl638_feasibility_survey_fable\SEND_CL638_FABLE.py | 73bd960a47aa495821fa10ab01c59a63254c48b289d61dc0fff31dd5fad91756
C04 | line | T5\cl638_feasibility_survey_fable\SEND_CL638_FABLE.py | 54 | contains "body = {"
C05 | line | T5\cl638_feasibility_survey_fable\SEND_CL638_FABLE.py | 19 | contains "You have no web access in this call"
C06 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
```
