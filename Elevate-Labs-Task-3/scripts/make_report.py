#!/usr/bin/env python3
"""
make_report.py - fill the Task 3 report from a real Nmap + vulners scan.

Run from the Elevate-Labs-Task-3 folder after the scan:
    python scripts\\make_report.py scan-results\\nmap-vulners.xml

It reads the Nmap XML output, and writes the results into:
    report/vulnerability-scan-report.md   (sections 2 and 3)
    README.md                             (results summary)
Nothing is invented: if the scan found no CVEs, the report says so.
Standard library only.
"""
import sys
import os
import xml.etree.ElementTree as ET


def sev(score):
    try:
        s = float(score)
    except (TypeError, ValueError):
        return "Unknown"
    if s >= 9.0:
        return "Critical"
    if s >= 7.0:
        return "High"
    if s >= 4.0:
        return "Medium"
    if s > 0:
        return "Low"
    return "None"


ORDER = ["Critical", "High", "Medium", "Low", "None", "Unknown"]


def parse(path):
    root = ET.parse(path).getroot()
    info = {
        "args": root.get("args", ""),
        "start": root.get("startstr", ""),
        "version": root.get("version", ""),
        "ports": [],
        "vulns": [],
        "finished": "",
    }
    fin = root.find("runstats/finished")
    if fin is not None:
        info["finished"] = fin.get("timestr", "")
    for host in root.findall("host"):
        addr = host.find("address")
        ip = addr.get("addr") if addr is not None else "?"
        for port in host.findall("ports/port"):
            state = port.find("state")
            if state is None or state.get("state") != "open":
                continue
            svc = port.find("service")
            name = svc.get("name", "") if svc is not None else ""
            product = " ".join(x for x in [
                svc.get("product", "") if svc is not None else "",
                svc.get("version", "") if svc is not None else "",
                svc.get("extrainfo", "") if svc is not None else "",
            ] if x).strip()
            pid = f"{port.get('portid')}/{port.get('protocol')}"
            info["ports"].append((ip, pid, name, product))
            for script in port.findall("script"):
                if script.get("id") != "vulners":
                    continue
                found = False
                for cpe_table in script.findall("table"):
                    cpe = cpe_table.get("key", "")
                    for t in cpe_table.findall("table"):
                        d = {e.get("key"): (e.text or "") for e in t.findall("elem")}
                        if d.get("id"):
                            found = True
                            info["vulns"].append({
                                "port": pid, "service": product or name, "cpe": cpe,
                                "id": d.get("id"), "type": d.get("type", ""),
                                "cvss": d.get("cvss", ""), "exploit": d.get("is_exploit", "false"),
                                "sev": sev(d.get("cvss")),
                            })
                if not found and script.get("output", "").strip():
                    # Fallback: parse text output lines "ID  score  url"
                    for line in script.get("output").splitlines():
                        parts = line.split()
                        if len(parts) >= 2 and not parts[0].startswith("cpe:"):
                            try:
                                float(parts[1])
                            except ValueError:
                                continue
                            info["vulns"].append({
                                "port": pid, "service": product or name, "cpe": "",
                                "id": parts[0], "type": "", "cvss": parts[1],
                                "exploit": "true" if "*EXPLOIT*" in line else "false",
                                "sev": sev(parts[1]),
                            })
    return info


def build(info, src):
    v = info["vulns"]
    counts = {s: sum(1 for x in v if x["sev"] == s) for s in ORDER}
    L = []
    w = L.append
    w("## 2. Scan results\n")
    w(f"- Scanner: Nmap {info['version']} with the `vulners` NSE script")
    w(f"- Command: `{info['args']}`")
    w(f"- Started: {info['start']} · Finished: {info['finished']}")
    w(f"- Raw output: `scan-results/{os.path.basename(src)}` and `scan-results/nmap-vulners.txt`\n")
    w("### Open ports and services\n")
    if info["ports"]:
        w("| Port | Service | Product / version detected |")
        w("|---|---|---|")
        for ip, pid, name, product in info["ports"]:
            w(f"| {pid} | {name or '-'} | {product or '(version not detected)'} |")
    else:
        w("No open ports were found on the target.")
    w("")
    w("### Vulnerabilities by severity (CVSS score reported by Vulners)\n")
    w("| Severity | Count |")
    w("|---|---|")
    for s in ORDER[:4]:
        w(f"| {s} | {counts[s]} |")
    w(f"\nTotal vulnerability entries: **{len(v)}** (entries marked as having a public exploit: "
      f"{sum(1 for x in v if x['exploit'] == 'true')})\n")
    if v:
        w("| Severity | CVSS | ID | Port | Affected software | Public exploit |")
        w("|---|---|---|---|---|---|")
        for x in sorted(v, key=lambda x: -float(x["cvss"] or 0))[:40]:
            w(f"| {x['sev']} | {x['cvss']} | {x['id']} | {x['port']} | {x['service'] or x['cpe']} | "
              f"{'Yes' if x['exploit'] == 'true' else 'No'} |")
        if len(v) > 40:
            w(f"\n(Top 40 of {len(v)} shown, sorted by CVSS. The full list is in the raw output.)")
    else:
        w("**No known CVEs were matched** to the services detected. This usually means no services "
          "exposed a version number, or the versions found have no listed CVEs.")
    w("")
    results = "\n".join(L)

    T = []
    t = T.append
    top = sorted(v, key=lambda x: -float(x["cvss"] or 0))
    by_service = {}
    for x in top:
        by_service.setdefault((x["port"], x["service"] or x["cpe"]), []).append(x)
    if by_service:
        t("| # | Port / software | Highest CVSS | Example IDs | Fix |")
        t("|---|---|---|---|---|")
        for i, ((port, svc), items) in enumerate(list(by_service.items())[:5], 1):
            ids = ", ".join(x["id"] for x in items[:3])
            t(f"| {i} | {port} · {svc} | {items[0]['cvss']} ({items[0]['sev']}) | {ids} | "
              f"Update {svc or 'this software'} to the latest vendor version; if the service is not needed, "
              f"stop it and block port {port.split('/')[0]} in Windows Firewall. |")
        t("")
    else:
        t("No CVEs were matched, so there are no critical vulnerabilities to document from this scan.\n")
    t("**General fixes for the open ports found:**")
    t("- Keep Windows Update on automatic and install all pending updates.")
    t("- Update or uninstall the software behind each open port listed above.")
    t("- Close services you do not use (Services app / Windows Features) and keep Windows Firewall on for all profiles.")
    t("- For SMB (445) and RDP (3389), if present: do not expose them to the internet; enable SMB signing and Network Level Authentication.")
    t("")
    top_txt = "\n".join(T)

    summ = (f"Nmap + vulners scan of `127.0.0.1`: **{len(info['ports'])} open ports**, "
            f"**{len(v)} vulnerability entries** (Critical {counts['Critical']}, High {counts['High']}, "
            f"Medium {counts['Medium']}, Low {counts['Low']}). Details in the report.")
    return results, top_txt, summ


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except AttributeError:
        pass
    src = sys.argv[1]
    info = parse(src)
    results, top, summ = build(info, src)

    rp = os.path.join("report", "vulnerability-scan-report.md")
    r = open(rp, encoding="utf-8").read()
    r = r.replace("<!-- SCAN_RESULTS -->", results).replace("<!-- TOP_FINDINGS -->", top)
    open(rp, "w", encoding="utf-8").write(r)

    rm = open("README.md", encoding="utf-8").read()
    rm = rm.replace("<!-- RESULTS_SUMMARY -->\n_To be filled from the real scan export._", summ)
    open("README.md", "w", encoding="utf-8").write(rm)

    print("Report written: report/vulnerability-scan-report.md")
    print(summ)


if __name__ == "__main__":
    main()
