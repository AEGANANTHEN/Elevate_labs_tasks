# Indicators of Compromise (IOCs)

All values are taken directly from `sample/phishing-sample-9795.eml`. URLs and domains are **defanged** — do not re-fang or visit them.

| Type | Value | Context |
|---|---|---|
| Sender address | `k3hd513reagvbx6gomyi-2cybutg0qwr4uop4kzpk@nassau-scuba-centre[.]com` | From / Return-Path |
| Sender domain | `nassau-scuba-centre[.]com` | SPF softfail, DMARC none |
| DKIM signing domain | `nassau-scuba-centre-com.20221208.gappssmtp[.]com` | Not aligned with From |
| Sending IP | `209.85.167.66` (`mail-lf1-f66.google[.]com`) | Google mail server; SPF softfail for this domain |
| Message-ID | `<CAOOULE0iveesTdq4pjSu2iKDeY+pXRwBAAeAnOhuU_-tb8afZA@mail.gmail.com>` | Gmail-generated |
| Decoy recipient | `info-support@pub.25979273498239843.i-aws.amazonservices[.]com` | To header |
| Phishing URL | `hxxps://script[.]google[.]com/macros/s/AKfycbw72J8_mH2uGPDgYxnq4F4JzhT4VzqBtxqbPVLqykBv5C-a0O3BYgExCo0I1nVzddpO/exec` | Both links in the email |
| Subject | `[Action Needed] Revise Payment Information - June 15 2023 04:54:12 AM` | |
| Obfuscation | U+073F SYRIAC RWAHA inserted between letters | Display name (14) and body (57) |
| File hash (SHA-256) | `680522e1aef4fc7014a68726f0c877bdcd8563ddc57486eaa6334a02849b927f` | Whole .eml file |

Note: `209.85.167.66` is a shared Google outbound mail server used by many legitimate senders — do **not** block it by IP. Block on sender address and URL instead.
