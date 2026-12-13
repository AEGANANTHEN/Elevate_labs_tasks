# Screenshots

Every image in this folder is a real screen capture taken by the analyst while doing the steps in `reports/practical-steps.md`. The only edits are redactions: the browser tab strip and bookmarks bar are blacked out to hide personal information. Page content and the address bar are untouched.

| File | Shows | Status |
|---|---|---|
| `01-messageheader-input.png` | Headers pasted into Google Admin Toolbox Messageheader | optional |
| `02-messageheader-summary.png` | Messageheader result: MessageId, created/delivered time, From, To, Subject, SPF / DKIM / DMARC | ✅ captured 13 Dec 2026, redacted |
| `03-messageheader-hops.png` | Messageheader DMARC row and hop / delay table | ✅ captured 13 Dec 2026, redacted |
| `04-link-mismatch-raw-html.png` | Saved email file opened as text: visible "amazon.com" text vs real `script.google.com` link (PDF hint 6) | **required — pending** |
| `05-offline-script-output.png` | `analyze_email.py` output in a terminal | optional (full text output already in `analysis-output/offline-analysis.txt`) |
