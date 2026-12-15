# Screenshots

Terminal screenshots rendered from the real session output in `../logs/firewall-session.log`. The text is unchanged; only colours were added to make it easier to read.

| File | Shows | PDF hint |
|---|---|---|
| `01-initial-rules-and-baseline-test.png` | UFW version, rules listed (inactive), baseline test: 23 and 22 reachable | 1, 2 |
| `02-rules-added-allow22-deny23.png` | `ufw allow 22/tcp`, `ufw deny 23/tcp`, enable, rules and rules file | 3, 5 |
| `03-test-port23-blocked.png` | Client test: 23 timed out, 22 succeeded, DROP counter | 4 |
| `04-rule-removed-and-retest.png` | Rule deleted, port 23 reachable again, UFW reset to inactive | 6 |
