# Q7 original-custodian record join

Run the new `check_a24_custody_q7.py` SHA-256 `740191ef0ef33a00518330f10b4d9f7778afea960ea0b761e2cdddce39e4e991` with `a24_custody_q7.py` SHA-256 `4bb6c35609f2acf1c7b155c207042e1dca0e78262b6412bfbf6d8187684bc33f`. Use `python -IB` once and preserve all three first-run streams.

| New property | Passing synthetic evidence | Single-change refusal |
| --- | --- | --- |
| Separate A24 authority and original score custody | A fabricated verified whole-store grant and a distinct custody record at the same exact requested Member produce the existing Q5 decision, with six columns and both verified booleans transcribed intact. | With identical permission, remove the custody record or change just its member SHA. Either leaves the score unadmitted. |
| Separate forecast authority source | The exact seed/path/key/pin and purpose from the independent prediction lookup return its existing Q4 grant. The score lookup is never called. | Change the prediction grant's purpose while preserving its member. It must remain unadmitted for A24. |

No previous archive test, reader or reducer is executed. The A04 handoff is a direct invocation of already accepted code and has no new test run.
