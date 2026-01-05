#!/usr/bin/env python3

import sys
import requests
from urllib.parse import urlparse

ARCHIVE_URL = "https://web.archive.org/cdx/search/cdx?url={domain}/*&output=txt&fl=original"

LOGIN_PATHS = (
	"/wp-login.php",
	"/admin/",
	"/login.php",
	"/signin.php",
	"/signup.php",
	"/admin/login.php",
	"/admin/index.php",
	"/administrator/login.php",
	"/administrator/index.php",
	"/admin/admin.php",
	"/admin_area/login.php",
	"/adminarea/login.php",
	"/adminpanel.php",
	"/dashboard/login.php",
	"/panel/login.php",
	"/controlpanel.php",
	"/cp.php",
	"/backend/login.php",
	"/manage.php",
	"/management.php",
	"/manager.php",
	"/sysadmin.php",
	"/user/login.php",
	"/users/login.php",
	"/account/login.php",
	"/accounts/login.php",
	"/member/login.php",
	"/members/login.php",
	"/auth/login.php",
	"/auth/signin.php",
	"/auth/index.php",
	"/auth.php",
	"/dashboard/auth/login.php",
	"/dashboard/admin/login.php",
	"/login_admin.php",
	"/admin_login.php",
	"/administrator.php",
	"/admin1.php",
	"/admin2.php",
	"/admin3.php",
	"/admin123.php",
	"/admin_old.php",
	"/admin-old.php",
	"/admin_backup.php",
	"/admin-backup.php",
	"/admin_test.php",
	"/admin-test.php",
	"/old_admin.php",
	"/old-admin.php",
	"/adminprev.php",
	"/admin_prev.php",
	"/admin_dev.php",
	"/admin-dev.php",
	"/admin_stage.php",
	"/admin-stage.php",
	"/staging/admin/login.php",
	"/test/admin/login.php",
	"/dev/admin/login.php",
	"/beta/admin/login.php",
	"/admn/login.php",
	"/admins/login.php",
	"/adminstrator.php",
	"/administration/login.php",
	"/api/login.php",
	"/api/admin/login.php",
	"/api/auth/login.php",
	"/api/v1/login.php",
	"/api/v1/admin/login.php",
	"/api/v2/login.php",
	"/api/v2/admin/login.php",
	"/secure/login.php",
	"/secure/admin/login.php",
	"/system/login.php",
	"/system/admin/login.php",
	"/console/login.php",
	"/cms/login.php",
	"/cms/admin/login.php",
	"/webadmin/login.php",
	"/siteadmin/login.php"
)
def usage():
    print(f"Usage: {sys.argv[0]} <domain>")
    sys.exit(1)

def main():
    if len(sys.argv) < 2:
        usage()

    domain = sys.argv[1].strip()
    print(f"[+] Target: {domain}")
    print("[*] Fetching Wayback URLs...")

    session = requests.Session()
    session.headers.update({
        "User-Agent": "Mozilla/5.0"
    })

    url = ARCHIVE_URL.format(domain=domain)

    try:
        resp = session.get(url, timeout=15)
        resp.raise_for_status()
    except requests.RequestException as e:
        print(f"[!] Request error: {e}")
        sys.exit(1)

    urls = resp.text.split()

    login_results = []
    query_results = []

    for full_url in urls:
        parsed = urlparse(full_url)
        path = parsed.path.lower()

        # login page detection
        if path.startswith(LOGIN_PATHS):
            login_results.append(full_url)

        # php + query detection
        if path.endswith(".php") and parsed.query:
            query_results.append(full_url)

    if login_results:
        with open("login_page.txt", "a") as f:
            f.write("\n".join(login_results) + "\n")

    if query_results:
        with open("query.txt", "a") as f:
            f.write("\n".join(query_results) + "\n")

    print("\n".join(
        f"{k}: {v}"
        for k, v in {
            "login": len(login_results),
            "query": len(query_results),
        }.items()
        if v
    ))

if __name__ == "__main__":
    main()
