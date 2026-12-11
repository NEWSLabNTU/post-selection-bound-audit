# CL436 / WOMD — formal read, unsigned working sheet

Tier 3 - A real seed can occupy one evaluation attempt before a scene is read.
Action: none

**Hold for completion of the release bindings and the offline dev35 metadata check. This sheet confers no access.**

| Binding | Reviewed value |
|---|---|
| Host and candidate | 241, dev35 archive SHA-256 `c2c407d71645e205cc03079e24e3e48a199d9089a48c16419fca93015d6acd4b` |
| External entry | `formal_evo_entry.py`, SHA-256 `604a5dbc74adc67453be7521f88836491fd727a03ac2bc8bfa5718badb8aabee` |
| Serial controller | `formal_serial_controller.py`, SHA-256 `8775e2267bc12f00f8ba36c68493f88793cf46a85f2b1f425758982371079006` |
| Configuration | `FORMAL_CONFIG.json`, SHA-256 `1eca6e2d8678da943eb76a801c85d4291fc2e419567f540f05cb1fb78b8bc8e1` |
| Production release | Pre-sign review SHA-256 `387398fc4a414749aa3d5d7201581deb4be90fc6a1ae324eacc028dca11b1e82`. The original offline predicate refused its incomplete locator table. An executable production release digest is unavailable. |
| Run root | `/home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root`, fresh at admission |
| Resources | Disk budget 8,500,000,000 bytes. RAM budget 25,769,803,776 bytes. Each child applies the 20,000,000,000-byte EVO reserve with the original Writer. |
| Order | One admission. Run 20261006, 20261007, 20261008, then joint, serially. Keep the census at its bound path through completion. |
| Stop disposition | After an earlier seed has accessed truth, stop the entire sequence on a later refusal, interruption or failure. Preserve earlier occupation, state and products. Record the failed phase and its own state/access boundary. No automatic retry, continuation under a new root or second joint. |
| Expected time | Plan for about 9 hours from first seed to joint completion. The full-size stand-in took 9 h 04 min 08 s from first seed start to joint exit. Real provider I/O and contention can change the elapsed time. |

**Owner signature withheld.** Complete the offline check on the bound production metadata and assemble the timestamp-linked issuance before admitting any production child.
