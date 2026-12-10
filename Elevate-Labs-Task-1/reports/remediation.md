# Security Recommendations

These are defensive recommendations, not changes performed during this assessment.

1. **Windows RPC (TCP 135):** Keep Windows updated. Review whether remote RPC is required and restrict inbound access using Windows Firewall to trusted systems/networks. Do not disable core Windows services blindly.
2. **SMB (TCP 445):** If file/printer sharing is unnecessary, disable it through supported Windows settings. If required, disable SMBv1, use current SMB versions, enforce authentication, review share permissions, and restrict firewall scope.
3. **MySQL (TCP 3306):** If MySQL is unnecessary, stop or uninstall it using supported application controls. If needed, patch it, use strong unique credentials, apply least privilege, and bind it to localhost when remote access is not required.
4. **Validate exposure only with authorization:** A loopback scan cannot establish reachability from other machines. Any scan of a LAN interface, another host, or an institutional subnet requires explicit authorization and a defined scope.
5. **Maintain an inventory:** Periodically review listening services, application ownership, firewall rules, and patch status.

No configuration changes were made as part of this task.
