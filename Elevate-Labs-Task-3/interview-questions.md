# Interview Questions — Task 3

**1. What is vulnerability scanning?**
An automated check of a computer or network for known weaknesses: missing patches, outdated software, weak settings, open ports and exposed services. A scanner such as Nessus compares what it finds against a large database of known vulnerabilities and lists each issue with a severity rating and a suggested fix.

**2. Difference between vulnerability scanning and penetration testing?**
Scanning is automated and broad, and it **finds and lists** possible weaknesses without exploiting them. It is quick and can be repeated often. Penetration testing is mostly manual and targeted: a tester **actually exploits** weaknesses to prove impact (for example, gaining access or stealing data). It needs written permission and skilled people, and is done less often. Scanning answers "what might be wrong?"; pen testing answers "what can an attacker really do?"

**3. What are some common vulnerabilities in personal computers?**
Missing OS and software updates; outdated browsers, Java, Adobe Reader or other apps; weak or reused passwords; unnecessary open ports and services (SMB, RDP); SMB signing not required; weak TLS/SSL settings or self-signed certificates; disabled firewall or antivirus; users with admin rights by default; and default settings left unchanged.

**4. How do scanners detect vulnerabilities?**
They discover open ports and services, then identify software and versions (banner grabbing, service fingerprinting, and registry or file checks in credentialed scans). They compare the versions and settings with plugins/signatures for known CVEs, and send safe test probes (e.g. checking which TLS versions are accepted). Each match becomes a finding with a severity score.

**5. What is CVSS?**
The Common Vulnerability Scoring System: an open standard that rates a vulnerability's severity from **0.0 to 10.0**, based on factors such as attack vector, complexity, privileges needed, user interaction and impact on confidentiality, integrity and availability. Ratings: 0.1–3.9 Low, 4.0–6.9 Medium, 7.0–8.9 High, 9.0–10.0 Critical. Current versions are 3.1 and 4.0.

**6. How often should vulnerability scans be performed?**
At least monthly for normal systems, and weekly or continuously for important or internet-facing systems. Also scan after major changes (new software, configuration changes, patching) and when a serious new vulnerability is announced. Standards such as PCI DSS require at least quarterly scans.

**7. What is a false positive in vulnerability scanning?**
A finding that the scanner reports but that is not really present: for example, the version number looks vulnerable but the fix was backported, or a setting is compensated for elsewhere. False positives are checked manually (by checking the version, testing, or reading vendor advisories) so time isn't wasted. A *false negative* is the opposite: a real problem the scanner missed.

**8. How do you prioritize vulnerabilities?**
Start with severity (CVSS, plus Nessus VPR if available), then consider: is an exploit publicly available or being used in the wild (e.g. CISA KEV, EPSS)? Is the system exposed to the internet? How valuable is the asset or data? Is the fix easy? Fix Critical/High issues that are exploitable and exposed first; Medium issues next; Low and informational issues are accepted or handled during routine maintenance.
