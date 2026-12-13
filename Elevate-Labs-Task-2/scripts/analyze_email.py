#!/usr/bin/env python3
"""
analyze_email.py - offline phishing indicator extractor (Python standard library only).

Usage:
    python3 analyze_email.py <file.eml>            # print report
    python3 analyze_email.py <file.eml> --headers  # print only the raw header block
                                                    # (paste this into Google Admin Toolbox Messageheader)

The script never opens any URL. All URLs in the report are defanged (hxxps, [.]).
"""
import sys
import re
import email
import unicodedata
from email import policy
from email.utils import parsedate_to_datetime, parseaddr
from html.parser import HTMLParser

URGENCY_TERMS = [
    "action needed", "verify", "update", "avoid losing", "suspend", "suspended",
    "immediately", "urgent", "trouble", "losing access", "confirm", "expire",
]


def defang(url: str) -> str:
    return url.replace("http", "hxxp").replace(".", "[.]")


def strip_non_ascii_marks(text: str) -> str:
    """Remove combining marks (category Mn) that are used to break up words."""
    return "".join(c for c in text if unicodedata.category(c) != "Mn")


class LinkParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links, self._href, self._text = [], None, []

    def handle_starttag(self, tag, attrs):
        if tag == "a":
            self._href = dict(attrs).get("href")
            self._text = []

    def handle_data(self, data):
        if self._href is not None:
            self._text.append(data)

    def handle_endtag(self, tag):
        if tag == "a" and self._href is not None:
            self.links.append(("".join(self._text).strip(), self._href))
            self._href = None


def domain_of(addr: str) -> str:
    return addr.rsplit("@", 1)[-1].lower() if "@" in addr else ""


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    # Windows consoles / redirected output may not be UTF-8; avoid UnicodeEncodeError.
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except AttributeError:
        pass
    path = sys.argv[1]
    raw = open(path, "rb").read()

    if "--headers" in sys.argv:
        header_block = re.split(rb"\r?\n\r?\n", raw, maxsplit=1)[0]
        sys.stdout.write(header_block.replace(b"\r\n", b"\n").decode("utf-8", "replace") + "\n")
        return

    msg = email.message_from_bytes(raw, policy=policy.default)
    out = []
    p = out.append

    p("=" * 72)
    p(f"OFFLINE PHISHING ANALYSIS: {path}")
    p("=" * 72)

    # ---- 1. Sender identity -------------------------------------------------
    from_hdr = str(msg["From"])
    disp, from_addr = parseaddr(from_hdr)
    rp = parseaddr(str(msg["Return-Path"] or ""))[1]
    to = str(msg["To"])
    p("\n[1] SENDER IDENTITY")
    p(f"  From (decoded)        : {from_hdr}")
    p(f"  Display name (cleaned): {strip_non_ascii_marks(disp)}")
    p(f"  From address          : {from_addr}")
    p(f"  From domain           : {domain_of(from_addr)}")
    p(f"  Return-Path           : {rp}  (domain: {domain_of(rp)})")
    p(f"  Reply-To              : {msg['Reply-To'] or '(none)'}")
    p(f"  To                    : {to}")
    p(f"  Bcc                   : {msg['Bcc'] or '(none)'}")
    p(f"  Subject               : {msg['Subject']}")
    p(f"  Date                  : {msg['Date']}")
    p(f"  Message-ID            : {msg['Message-ID']}")
    hidden = sorted({(hex(ord(c)), unicodedata.name(c, '?')) for c in disp if unicodedata.category(c) == 'Mn'})
    if hidden:
        p(f"  ! Display name contains invisible/combining characters: {hidden}")
        p(f"    count in display name: {sum(1 for c in disp if unicodedata.category(c) == 'Mn')}")

    # ---- 2. Authentication results ------------------------------------------
    p("\n[2] AUTHENTICATION RESULTS (as recorded by the receiving server)")
    for h in msg.get_all("Authentication-Results") or []:
        p("  Authentication-Results: " + " ".join(str(h).split()))
    for h in msg.get_all("Received-SPF") or []:
        p("  Received-SPF: " + " ".join(str(h).split()))
    for k in ("X-SID-Result", "X-Sender-IP", "X-MS-Exchange-Organization-SCL"):
        if msg[k]:
            p(f"  {k}: {msg[k]}")
    dk = msg["DKIM-Signature"]
    if dk:
        d = re.search(r"\bd=([^;\s]+)", str(dk))
        p(f"  DKIM signing domain (d=): {d.group(1) if d else '?'}")
        p(f"  From domain             : {domain_of(from_addr)}")
        if d and not d.group(1).lower().endswith(domain_of(from_addr)):
            p("  ! DKIM d= does NOT align with the From domain (DKIM pass is not for the From domain)")

    # ---- 3. Received chain --------------------------------------------------
    p("\n[3] RECEIVED CHAIN (bottom = first hop, top = final delivery)")
    rec = msg.get_all("Received") or []
    hops = []
    for r in reversed(rec):
        r1 = " ".join(str(r).split())
        frm = re.search(r"from\s+(\S+)(?:\s+\(([^)]*)\))?", r1)
        by = re.search(r"by\s+(\S+)", r1)
        ts = r1.rsplit(";", 1)[-1].strip() if ";" in r1 else ""
        try:
            dt = parsedate_to_datetime(ts)
        except Exception:
            dt = None
        hops.append((frm.group(1) if frm else "-", frm.group(2) if frm and frm.group(2) else "", by.group(1) if by else "-", dt))
    prev = None
    try:
        prev = parsedate_to_datetime(str(msg["Date"]))
    except Exception:
        pass
    for i, (f, ip, b, dt) in enumerate(hops, 1):
        delay = f"{int((dt - prev).total_seconds())}s" if (dt and prev) else "n/a"
        p(f"  Hop {i}: from {f} {('(' + ip + ')') if ip else ''} -> by {b}")
        p(f"         time {dt.isoformat() if dt else '?'}  delay since previous: {delay}")
        prev = dt or prev

    # ---- 4. Links ------------------------------------------------------------
    p("\n[4] LINKS (anchor text vs real destination)")
    lp = LinkParser()
    plain_urls = set()
    for part in msg.walk():
        if part.get_content_type() == "text/html":
            lp.feed(part.get_content())
        elif part.get_content_type() == "text/plain":
            plain_urls.update(re.findall(r"https?://[^\s<>\"]+", part.get_content()))
    for text, href in lp.links:
        clean = strip_non_ascii_marks(text)
        hdom = re.sub(r"^https?://", "", href).split("/")[0]
        p(f"  Shown text : {clean!r}")
        p(f"  Real href  : {defang(href)}")
        p(f"  Real host  : {defang(hdom)}")
        shown_dom = re.sub(r"^https?://", "", clean).split("/")[0] if clean.startswith("http") else ""
        if shown_dom and shown_dom.lower() != hdom.lower():
            p(f"  ! MISMATCH: text shows {defang(shown_dom)} but link goes to {defang(hdom)}")
        p("")
    p(f"  Unique URLs in plain-text part: {len(plain_urls)}")
    for u in sorted(plain_urls):
        p(f"    - {defang(u)}")

    # ---- 5. Attachments ------------------------------------------------------
    p("\n[5] ATTACHMENTS")
    atts = [(a.get_filename(), a.get_content_type()) for a in msg.iter_attachments()]
    p("  " + (str(atts) if atts else "None"))

    # ---- 6. Body language ----------------------------------------------------
    p("\n[6] BODY LANGUAGE")
    body = msg.get_body(preferencelist=("plain",))
    text = body.get_content() if body else ""
    marks = sum(1 for c in text if unicodedata.category(c) == "Mn")
    clean = strip_non_ascii_marks(text)
    p(f"  Invisible combining characters inserted into body text: {marks}")
    low = clean.lower()
    hits = [t for t in URGENCY_TERMS if t in low or t in str(msg["Subject"]).lower()]
    p(f"  Urgency / pressure terms found (subject+body): {hits}")
    p(f"  Greeting line: {clean.strip().splitlines()[0]!r}")
    p("\n  Cleaned body (combining marks removed, URLs defanged):")
    for line in clean.strip().splitlines():
        p("    | " + re.sub(r"https?://\S+", lambda m: defang(m.group(0)), line))

    print("\n".join(out))


if __name__ == "__main__":
    main()
