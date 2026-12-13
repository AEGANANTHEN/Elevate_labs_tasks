# Interview Questions — Task 2

**1. What is phishing?**
A social-engineering attack where the attacker sends a message pretending to be a trusted organisation or person, to trick the victim into giving credentials or money, or into opening malware. Email is the most common channel; SMS (smishing) and voice (vishing) are variants.

**2. How to identify a phishing email?**
Check the real sender address (not just the name), hover over links to see the true destination, look for urgency or threats, generic greetings, requests for passwords or card details, unexpected attachments, and failed SPF/DKIM/DMARC in the headers. In this task's sample: Amazon name but a scuba-centre domain, link text "amazon.com" pointing to `script.google.com`, and "[Action Needed]" urgency.

**3. What is email spoofing?**
Forging the sender information so a message appears to come from someone else. It can be the display name only (as in this sample), the From address itself, or a look-alike domain (e.g. `arnazon.com`). SPF, DKIM and DMARC exist to detect it.

**4. Why are phishing emails dangerous?**
One click can lead to stolen accounts, card fraud, malware or ransomware, and a foothold into a company network. They target people rather than software, so technical defences alone do not stop them — this sample was delivered to the inbox with a low spam score.

**5. How can you verify the sender's authenticity?**
Look at the full From and Return-Path addresses; check `Authentication-Results` for SPF, DKIM and DMARC pass **and** alignment with the From domain; trace the `Received` hops to see which servers really sent it; and confirm through a separate channel (open the official website or app yourself, or call a known number) instead of using links in the email.

**6. What tools can analyse email headers?**
Free options: Google Admin Toolbox Messageheader (used here), Microsoft Message Header Analyzer (MHA), MXToolbox Email Header Analyzer. For links and files: VirusTotal, URLScan.io. Offline: Python's `email` module (the script in this repo), or "Show original" in Gmail.

**7. What actions should be taken on suspected phishing emails?**
Don't click, reply or open attachments. Report it (mail client's "Report phishing" button, the IT/security team, and the impersonated brand — e.g. `reportascam@amazon.com`). Delete it. If you already clicked or entered details: change the password, enable MFA, contact the bank, and tell IT so they can check the device and remove other copies of the email.

**8. How do attackers use social engineering in phishing?**
They exploit human reactions: **authority** (posing as a bank, boss or Amazon), **urgency** ("act now"), **fear** ("account suspended"), **greed/curiosity** (prizes, refunds) and **trust** (familiar logos, real-looking links). The sample used authority + fear of losing access + a believable "payment failed" story.
