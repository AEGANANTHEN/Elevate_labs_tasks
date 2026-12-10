# Findings — Task 1

## Assessment summary
- Target: `127.0.0.1` (local loopback interface)
- Date/time shown by Nmap: 10 December 2026, approximately 17:55–17:56 India Standard Time
- Scanner: Nmap 7.95
- Scan type: TCP connect scan with service/version detection (`-sT -sV`)
- Authorization boundary: Only the user's own computer was scanned. The college network and other devices were not scanned because permission was unavailable.

## Observed results

| Port | State | Nmap service identification | Notes |
|---|---|---|---|
| 135/tcp | open | Microsoft Windows RPC | Windows RPC service identification |
| 445/tcp | open | microsoft-ds? | Tentative service identification; question mark indicates uncertainty |
| 3306/tcp | open | MySQL 8.0.46 | MySQL version identified by Nmap |

Nmap also reported 997 filtered TCP ports (no response).

## Interpretation
- **135/tcp:** Windows RPC is used by Windows components for communication between processes and services. Its presence on loopback alone does not prove a vulnerability.
- **445/tcp:** Port 445 is commonly associated with SMB file/printer sharing. Nmap's service label is tentative in this output, so the exact service should not be overstated without further confirmation.
- **3306/tcp:** Nmap identified MySQL 8.0.46. This confirms a MySQL service response to the local scan, but does not establish remote accessibility, database authentication strength, or data sensitivity.
- **Filtered ports:** A filtered/no-response result means Nmap did not receive a response sufficient to classify those ports. It does not prove all such ports are closed.

## Conclusion
The localhost scan completed successfully and identified three open TCP ports. These are observations requiring context, not confirmed vulnerabilities. Network-wide exposure was not assessed, and process/PID ownership was not verified.
