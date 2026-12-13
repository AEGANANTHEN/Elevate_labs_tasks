# Practical steps (reproduce this analysis)

All tools are free. Nothing here requires clicking the phishing link.

## Step 1 — Header analysis with Google Admin Toolbox Messageheader

1. Open `sample/headers-only.txt` in Notepad / VS Code → **Ctrl+A**, **Ctrl+C**.
2. Open https://toolbox.googleapps.com/apps/messageheader/ in a browser.
3. Paste into the large header box → screenshot → save as `screenshots/01-messageheader-input.png`.
4. Click **Analyze the header above**.
5. Screenshot the top results (sender, subject, SPF / DKIM / DMARC) → `screenshots/02-messageheader-summary.png`.
6. Scroll to the hop / delay table → screenshot → `screenshots/03-messageheader-hops.png`.
7. Copy what the tool shows into the table in `reports/phishing-analysis-report.md` §4.2.

## Step 2 — Mismatched link (safe "hover" check)

1. Open `sample/phishing-sample-9795.eml` in **Notepad / VS Code** (not in a mail client).
2. **Ctrl+F** → search `href=`.
3. The line shows `<a href="https://script.google.com/macros/s/...">` with visible text `h…t…t…p…s…://www.amazon.com/` (letters split by hidden characters).
4. Screenshot → `screenshots/04-link-mismatch-raw-html.png`.

## Step 3 — Offline script

Requires Python 3 (free). From the `Elevate-Labs-Task-2` folder:

```cmd
python scripts\analyze_email.py sample\phishing-sample-9795.eml
```

Screenshot the terminal → `screenshots/05-offline-script-output.png`. The full output is already saved in `analysis-output/offline-analysis.txt`.

To regenerate the header file:

```cmd
python scripts\analyze_email.py sample\phishing-sample-9795.eml --headers > sample\headers-only.txt
```

## Screenshot hygiene

Crop out browser bookmarks, profile pictures, other tabs and your own email address before saving.

## Publishing (task PDF: "Create a new GitHub repository for each task")

1. Before your first commit, go to GitHub → Settings → Emails and turn on **Keep my email addresses private**. Commits made in the GitHub web interface will then show a `noreply` address instead of your personal email.
2. Create a new public repository, e.g. `Elevate-Labs-Task-2`.
3. Upload the **contents** of this folder (README.md at the top level) with **Add file → Upload files**.
4. Open the repo page and check that the README and the screenshots display, then submit the repo link.
