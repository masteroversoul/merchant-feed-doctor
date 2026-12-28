# Merchant Feed Doctor
An offline, browser-based Community Edition product-feed audit tool from Evergreen Toolkit.

## Quick start
1. Unzip the package.
2. Open `index.html` in a modern browser (Chrome, Brave, Firefox, Edge).
3. Choose **Try sample feed** or select your own CSV, TSV, or RSS/Atom XML feed.
4. Select the expected shipping configuration and currency, then **Run audit**.
5. Filter findings and download a CSV report for your manual corrections.

No install, server, account, external JS library or API key is needed. The application reads files locally and does not transmit feed data. The official documentation link opens externally only if clicked. Example URLs are fictional and aren't fetched.

## Supported checks (v0.1.0)
Missing core attributes; length limits; repeated IDs; HTTP(S) format; availability; price and sale-price format; currency mismatch; condition; GTIN check digit; identifier applicability prompts; feed-level shipping presence if selected; weight format. Each issue includes a recommendation. Reports escape potentially executable spreadsheet formulas. Supports common RSS/Atom XML structures and quoted CSV/TSV.

## Limitations
This is an early community release, not an official Google or Fourthwall integration. No live URL checks, automatic submission, price matching at checkout, policy/eligibility checks, complete category rules, currency-code registry checks, geographic shipping calculation or account-level shipping validation. Structured attributes, repeated XML metadata and complex shipping are not comprehensively validated. Warnings require human judgment. A pass is not a guarantee of Merchant Center approval. Review-only findings are separate from errors and warnings. The report preview shows the first 500 results; the CSV contains all findings. Maximum input: 20 MB or 20,000 products. Interface is currently English. Future localization and supported platform expansion are planned, not included.

Reference: Google's product data specification: https://support.google.com/merchants/answer/7052112?hl=en (checked December 27, 2026).

## Development
The application is one self-contained HTML file. Run core tests with `node tests/test_core.js` (Node.js, no dependencies). Optional browser tests in `tests/test_app.py` use Python Playwright and Chromium, which are development-only dependencies. Open sample files from `examples/`.

## Feedback
Describe the feed format and a redacted sample row when reporting an issue. Never share customer data, credentials, or private catalog prices publicly.

## License
MIT. Evergreen Toolkit is an independent brand; Google Merchant Center and Fourthwall are respective third-party services.


## Try the tool or support development
- [Launch the free web app](https://masteroversoul.github.io/merchant-feed-doctor/). No registration required.
- [Get the free quick-start guide and example catalog on Gumroad](https://evergreentoolkit.gumroad.com/l/kmutzk?utm_source=github&utm_medium=organic&utm_campaign=merchant_feed_doctor). Optional contributions support future development.

<img width="1280" height="720" alt="clipboard" src="https://github.com/user-attachments/assets/59fac56b-4914-4011-84ce-34ec4d1e7615" />
