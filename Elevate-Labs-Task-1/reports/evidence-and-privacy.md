# Evidence and Privacy Notes

## Screenshots included
- `screenshots/02-ipconfig-redacted.png` — network configuration screenshot with personal/network identifiers obscured.
- `screenshots/02b-ipconfig-redacted-duplicate-capture.png` — second supplied capture of the same configuration, redacted.
- `screenshots/03-localhost-scan-redacted.png` — Nmap localhost scan screenshot; username/path and unrelated virtual-adapter address details obscured.

## Redaction applied
The supplied screenshots were edited to obscure:
- Windows user/profile name and prompt path.
- Wi-Fi IPv4 address, subnet mask, default gateway, DNS suffix, and link-local IPv6 address.
- WSL/Hyper-V virtual adapter IPv4, subnet, and IPv6 details.

The localhost target (`127.0.0.1`) and scan findings (ports/services) remain visible because they are required to understand the assessment.

## Integrity and accuracy
The screenshots are edited copies for public sharing. The original screenshots were not altered. The scan text file contains the Nmap output supplied in the conversation. Do not claim the process/PID investigation or a college-network scan was completed.
