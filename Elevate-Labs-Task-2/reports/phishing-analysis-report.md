# Phishing Email Analysis Report

**Task:** Elevate Labs Cyber Security Internship — Task 2: Analyze a Phishing Email Sample · **Date:** 13 Dec 2026

## 0. Task checklist (Hints / Mini Guide from the task PDF)

| # | PDF hint | Done | Where / result |
|---|---|---|---|
| 1 | Obtain a sample phishing email | ✅ | Real sample from the free Phishing Pot dataset → `sample/phishing-sample-9795.eml` |
| 2 | Examine sender's email address for spoofing | ✅ | Name "Amazon.com Customer Support" but address `@nassau-scuba-centre.com`: **spoofed display name** (§3, #1–2) |
| 3 | Check email headers for discrepancies (online header analyzer) | ✅ | Google Admin Toolbox Messageheader: SPF softfail, DKIM not aligned, DMARC none, sent from Google servers, not Amazon (§4) |
| 4 | Identify suspicious links or attachments | ✅ | 2 links, both to a Google Apps Script page; **no attachments** (§3, #8–9) |
| 5 | Look for urgent or threatening language | ✅ | "[Action Needed]", "To avoid losing access to your service" (§3, #10) |
| 6 | Note mismatched URLs (hover to see real link) | ✅ | Text shows `https://www.amazon.com/`, real link `hxxps://script[.]google[.]com/…` (§3, #8; screenshot 04) |
| 7 | Verify spelling or grammar errors | ✅ | No real spelling mistakes; unnatural wording; words broken up with hidden characters (§3, #2 and #14) |
| 8 | Summarize phishing traits found | ✅ | §1 Summary, §3 Indicators table, §5 Social engineering |
| — | Interview questions | ✅ | `interview-questions.md` |

## 1. Summary

| Field | Value |
|---|---|
| Sample | `sample/phishing-sample-9795.eml` (real honeypot capture, see `sample/SOURCE.md`) |
| Claimed sender | "Amazon.com Customer Support" |
| Real sender address | `k3hd513reagvbx6gomyi-2cybutg0qwr4uop4kzpk@nassau-scuba-centre.com` |
| Subject | `[Action Needed] Revise Payment Information - June 15 2023 04:54:12 AM` |
| Sent | Fri, 16 Jun 2023 04:55:46 -0700 (11:55:46 UTC) |
| Attack type | Brand impersonation → credential / payment-card harvesting |
| Verdict | **Phishing (high confidence)** |

The email pretends to be Amazon customer support and says the recipient's payment failed. It pushes the reader to click "Revise Payment Information". Both links in the email go to a Google Apps Script page (`script.google.com`), not to Amazon, and the message was sent through Google's mail servers from an unrelated scuba-diving business domain. Invisible Unicode characters were inserted into the sender name and body to get past keyword filters; the Microsoft 365 headers show the message was delivered to the inbox.

## 2. Method

1. Took a real phishing sample from the public Phishing Pot dataset (no sample was invented).
2. Ran `scripts/analyze_email.py` (Python standard library, offline, never opens links). Output: `analysis-output/offline-analysis.txt`.
3. Pasted `sample/headers-only.txt` into **Google Admin Toolbox Messageheader** (https://toolbox.googleapps.com/apps/messageheader/) — screenshots in `screenshots/`.
4. Read the decoded body for social-engineering language, links, attachments and spelling.

## 3. Phishing indicators found

| # | Indicator | Evidence (from the sample) | Why it matters |
|---|---|---|---|
| 1 | **Display-name spoofing** | Name says "Amazon.com Customer Support"; address is a random 41-character mailbox at `nassau-scuba-centre.com` | Amazon does not send from an unrelated scuba-centre domain. Mail apps often show only the name. |
| 2 | **Hidden characters in the sender name and body** | 14 × U+073F (SYRIAC RWAHA) in the display name and 57 in the body, placed between letters of words such as "Amazon", "payment", "verify" and "bank" | Breaks words like "Amazon" and "payment" so spam filters do not match them, while a human still reads them. |
| 3 | **SPF softfail** | `spf=softfail (sender IP is 209.85.167.66) smtp.mailfrom=nassau-scuba-centre.com`; `Received-SPF: SoftFail` | The sending IP is not authorised by the sender domain's SPF record. |
| 4 | **DKIM passes, but not for the From domain** | `dkim=pass header.d=nassau-scuba-centre-com.20221208.gappssmtp.com` vs From domain `nassau-scuba-centre.com` | The signature is Google's default Workspace domain, so it does not prove the message came from the From domain (no alignment). |
| 5 | **No DMARC protection** | `dmarc=none action=none header.from=nassau-scuba-centre.com`; `X-SID-Result: FAIL` | Nothing told the receiver to reject the failing mail. |
| 6 | **Origin is not Amazon infrastructure** | First hop `mail-lf1-f66.google.com (209.85.167.66)`; `Message-ID: <…@mail.gmail.com>` | Sent from a Google Workspace / Gmail account. Consistent with an abused or compromised account of an unrelated business. |
| 7 | **Fake "To", real victim in Bcc** | `To: info-support@pub.25979273498239843.i-aws.amazonservices.com`, `Bcc: phishing@pot` | Official-looking decoy recipient; real targets hidden in Bcc for bulk sending. |
| 8 | **Mismatched URL (hover test)** | Visible text `https://www.amazon.com/` → real link `hxxps://script[.]google[.]com/macros/s/AKfycbw72J8_…/exec` | Classic link mismatch. Hovering shows the true destination. |
| 9 | **Abuse of a trusted domain** | Both links point to a Google Apps Script web app (`/macros/s/…/exec`) | `google.com` has a good reputation, so URL filters may let it through; anyone can host a form there. |
| 10 | **Urgency and threat** | Subject `[Action Needed]`; "We are having trouble authorizing your payment"; "To avoid losing access to your service" | Pressures the reader to act before thinking. |
| 11 | **Request for sensitive data** | "Please verify or update your payment method" | Goal is payment-card / account details. |
| 12 | **Generic greeting, no account details** | Starts "Hello," — no name, order number or partial card number | Real service notices usually personalise. |
| 13 | **Inconsistent timestamp** | Subject/footer say "June 15 2023 04:54:12 AM"; actual `Date:` is 16 Jun 2023 04:55:46 | Fake "system generated" time to look automated and official. |
| 14 | **Odd phrasing** | "This message was generated by our customer service"; "Revise Payment Information" | Unnatural wording for a large brand. After removing hidden characters, no outright spelling errors were found — the "broken" look of the words comes from the inserted characters. |
| 15 | **Filter evasion worked** | `X-MS-Exchange-Organization-SCL: 1`; `X-Microsoft-Antispam-Mailbox-Delivery: … dest:I` | Microsoft 365 scored it as low spam and delivered it to the inbox — shows why users must check manually. |

**Attachments:** none.

## 4. Header analysis

### 4.1 Delivery path (from the raw `Received` headers)

| Hop | From | By | Time (UTC) |
|---|---|---|---|
| 1 | (sender's mail client) | `mail-lf1-f66.google.com` | 11:56:01 |
| 2 | `mail-lf1-f66.google.com` (209.85.167.66) | `MW2NAM10FT033.mail.protection.outlook.com` | 11:56:01 |
| 3 | `MW2NAM10FT033.eop-nam10.prod.protection.outlook.com` | `MW4PR03CA0132.outlook.office365.com` | 11:56:00 |
| 4 | `MW4PR03CA0132.namprd03.prod.outlook.com` | `SA1PR19MB6917.namprd19.prod.outlook.com` | 11:56:01 |
| 5 | `SA1PR19MB6917.namprd19.prod.outlook.com` | `MN0PR19MB6312.namprd19.prod.outlook.com` | 11:56:02 |

Path: Google mail servers → Microsoft Exchange Online Protection → recipient's Microsoft 365 mailbox. About 16 seconds from the `Date:` header to final delivery. The −1 s at hop 3 is normal clock difference between Microsoft servers. No Amazon server appears anywhere in the path.

### 4.2 Google Admin Toolbox Messageheader

Live run on 13 Dec 2026. Evidence: `screenshots/02-messageheader-summary.png`, `screenshots/03-messageheader-hops.png`.

| Field shown by Messageheader | Value in the tool | Raw header | Match |
|---|---|---|---|
| MessageId | `CAOOULE0iveesTdq4pjSu2iKDeY+pXRwBAAeAnOhuU_-tb8afZA@mail.gmail.com` | same | ✅ |
| Created at | 6/16/2023, 5:25:46 PM (shown in the browser's local time zone; Delivered after **16 sec**) | `Date: Fri, 16 Jun 2023 04:55:46 -0700` = 11:55:46 UTC | ✅ |
| From | Amazon.com Customer Support <k3hd513reagvbx6gomyi-2cybutg0qwr4uop4kzpk@nassau-scuba-centre.com> | same (the hidden U+073F characters are invisible on screen) | ✅ |
| To | info-support@pub.25979273498239843.i-aws.amazonservices.com | same | ✅ |
| Subject | [Action Needed] Revise Payment Information - June 15 2023 04:54:12 AM | same | ✅ |
| SPF | **softfail** with IP Unknown! | `spf=softfail (sender IP is 209.85.167.66)` | ✅ result; IP not parsed by tool |
| DKIM | **pass** with domain Unknown! | `dkim=pass header.d=nassau-scuba-centre-com.20221208.gappssmtp.com` | ✅ result; domain not parsed by tool |
| DMARC | **none** | `dmarc=none action=none` | ✅ |

**Hop table shown by the tool:**

| # | Delay | From | To | Protocol |
|---|---|---|---|---|
| 0 | 13 sec | — | 2002:a05:6512:32a5:b0:4f8:4de1:5ae9 | |
| 1 | 2 sec | — | [Google] mail-lf1-f66.google.com | SMTP |
| 2 | −1 sec | MW2NAM10FT033.eop-nam10.prod.protection.outlook.com | MW4PR03CA0132.outlook.office365.com | |
| 3 | 2 sec | SA1PR19MB6917.namprd19.prod.outlook.com | MN0PR19MB6312.namprd19.prod.outlook.com | |

**Comparing the tool with the raw headers:**
- Hop 0 comes from the `X-Received` header (Google's internal server, 04:55:59 −0700 = 13 s after `Date:`). The offline script reads only `Received` headers, so it does not show this step.
- The tool shows 4 rows; the raw message has 5 `Received` headers. Two raw hops are not listed as separate rows: Google → `MW2NAM10FT033.mail.protection.outlook.com` and `MW4PR03CA0132` → `SA1PR19MB6917`. The per-row delays still add up to the same total (13 + 2 − 1 + 2 = **16 s**), so no time is unaccounted for.
- "IP Unknown!" and "domain Unknown!" mean the tool did not extract those values from Microsoft's `Authentication-Results` format. The raw header gives them: IP `209.85.167.66` and DKIM domain `…gappssmtp.com`. This is why the raw headers should always be read alongside an automated analyser.
- **Conclusion:** the tool confirms the main findings: a spoofed Amazon display name on an unrelated domain, SPF softfail, DMARC none, and delivery through Google servers to Microsoft 365 in 16 seconds.

## 5. Social-engineering techniques

- **Authority / brand trust:** pretends to be Amazon, a service most people use.
- **Fear of loss:** threatens loss of access to the service.
- **Urgency:** "[Action Needed]" in the subject.
- **Plausibility:** a failed card payment is a believable, everyday event; it even advises contacting the bank, which makes it sound genuine.
- **Disguise:** the link text is the real Amazon address, hiding the real destination.

## 6. Risk

If the link is followed, the user would most likely be shown a fake Amazon login or payment form hosted on Google Apps Script. Entering details could lead to account takeover, card fraud and reuse of the stolen password on other sites. **Risk: High.** (The link was not opened during this analysis.)

## 7. Recommended actions

**For the user:** do not click or reply; report it with the mail client's "Report phishing" button; delete it; if details were entered, change the Amazon password, enable 2-step verification and call the bank.

**For the organisation:** block the sender address and the Apps Script URL at the mail gateway; search mailboxes for the same subject / sender and remove copies; report the script URL to Google (Report abuse) and the email to Amazon (`reportascam@amazon.com`); add a warning banner for external mail whose display name contains a well-known brand; train users on hover-before-click.

## 8. Limitations

- Analysis is based on a 2023 sample from a public dataset; DNS records of the sender domain may have changed since.
- The phishing link was deliberately **not** visited, so the landing page content is inferred, not observed.
- The sender domain may belong to a legitimate business whose account was abused; this report does not accuse the domain owner.
