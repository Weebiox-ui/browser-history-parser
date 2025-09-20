# Browser History Parser

A Python tool to extract and analyze browser history from **Chrome** and **Firefox**, flag suspicious websites, and export results to CSV.

---

## Features

- Parses **Chrome** and **Firefox** browsing history.
- Converts timestamps to **human-readable format**.
- Flags suspicious URLs containing keywords like `torrent`, `adult`, `hack`, `crack`, `illegal`.
- Exports two CSV files:
  - Complete history (`chrome_history.csv` / `firefox_history.csv`)
  - Suspicious sites only (`chrome_suspicious_sites.csv` / `firefox_suspicious_sites.csv`)

---

## Installation

1. Clone the repository:
```bash
git clone https://github.com/your-username/browser-history-parser.git
cd browser-history-parser

Install dependencies:

pip install pandas