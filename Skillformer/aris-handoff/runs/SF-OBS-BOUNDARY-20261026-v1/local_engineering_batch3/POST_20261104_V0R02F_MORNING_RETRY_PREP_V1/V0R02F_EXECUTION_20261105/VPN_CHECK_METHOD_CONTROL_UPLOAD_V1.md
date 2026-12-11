# v0r02f control-upload VPN check method

- Local timestamp before check: `2026-11-05T08:24:45.2547951+08:00`
- Command: `rasdial`
- Arguments: none
- Purpose: list current Windows RAS connections only; this check does not reconnect VPN and does not contact the research server or port 22.
- Escalation: request `require_escalated` only for this exact no-argument command.
- Pass condition: stdout contains `NEWSLAB442`.
- Failure handling: do not open the gate and do not run the server runner.
- Result: PASS; exit code `0`; stdout contained `NEWSLAB442` and `Command completed successfully.`
