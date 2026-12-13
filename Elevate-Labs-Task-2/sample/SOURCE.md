# Sample source and handling

| Item | Value |
|---|---|
| File | `phishing-sample-9795.eml` |
| Origin | Phishing Pot dataset, file `email/sample-9795.eml` — https://github.com/rf-peixoto/phishing_pot |
| Dataset commit | `9bd4695f987b79e67d72c3b274aa91458b041b52` (retrieved 13 Dec 2026) |
| Dataset licence | Creative Commons Attribution-NonCommercial 4.0 (CC BY-NC 4.0) |
| SHA-256 | `680522e1aef4fc7014a68726f0c877bdcd8563ddc57486eaa6334a02849b927f` |
| Nature of sample | **Real** phishing email captured by a honeypot (not created for this task). The dataset maintainers replaced the honeypot recipient address with `phishing@pot`. |

`headers-only.txt` is the header block of the same file, cut at the first blank line by `scripts/analyze_email.py --headers`. It is what was pasted into Google Admin Toolbox Messageheader.

## ⚠ Safety

The `.eml` file contains a **live phishing link**. Do not open it in a mail client that loads content automatically, and do not click the link. Everywhere else in this folder the URL is written in defanged form (`hxxps://script[.]google[.]com/...`).
