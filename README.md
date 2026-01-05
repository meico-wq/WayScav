# WayScav

Minimalist Wayback recon tool to harvest archived login pages and PHP endpoints with parameters — common entry points for SQLi, file inclusion, XSS, and auth bypass.

## What it does
- Fetches archived URLs from Wayback Machine
- Detects common admin/login pages
- Finds PHP files with query parameters (potential attack surface)
- Outputs results into files automatically

## Install library
```bash
pip install requests
```

## Usage
```bash
python3 wayback.py example.com
```

## Output
- `login_page.txt` → archived login/admin pages
- `query.txt` → PHP files with parameters

## Notes
This tool is intended for **educational and authorized security testing only**.

## Download
```bash
git clone github.com/meico-wq/WayScav
```
