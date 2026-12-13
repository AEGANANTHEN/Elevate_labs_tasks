# Evidence index

Labels: **REAL** = genuine data or genuine tool output · **PENDING** = to be captured by the analyst · **WRITTEN** = analyst's own write-up. No data in this folder is simulated.

| Evidence | Label | Source / how produced |
|---|---|---|
| `sample/phishing-sample-9795.eml` | REAL | Phishing Pot honeypot dataset (see `sample/SOURCE.md`), unmodified. SHA-256 `680522e1…49b927f` |
| `sample/headers-only.txt` | REAL | Header block of the .eml, extracted by `scripts/analyze_email.py --headers` |
| `analysis-output/offline-analysis.txt` | REAL | Output of `python3 scripts/analyze_email.py sample/phishing-sample-9795.eml` |
| `screenshots/01-messageheader-input.png` | OPTIONAL | Header pasted into Messageheader |
| `screenshots/02-messageheader-summary.png` | REAL | Messageheader live run, 13 Dec 2026. Tabs and bookmarks bar redacted. All values checked against the raw .eml |
| `screenshots/03-messageheader-hops.png` | REAL | Messageheader hop table, same run, same redaction |
| `screenshots/04-link-mismatch-raw-html.png` | PENDING | .eml opened in a text editor |
| `screenshots/05-offline-script-output.png` | OPTIONAL | Script run in a terminal |
| `reports/phishing-analysis-report.md` | WRITTEN | Based only on the REAL items above |
| `reports/indicators-of-compromise.md` | WRITTEN | Values copied from the .eml, URLs defanged |

## Not done (on purpose)

- The phishing URL was **not** opened, so no landing-page evidence exists.
- No live DNS lookup of the sender domain was made; SPF/DKIM/DMARC results are the ones the receiving Microsoft 365 server recorded in June 2023.
