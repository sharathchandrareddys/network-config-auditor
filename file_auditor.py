import os
import csv
import datetime
from checks import (
    check_ssh_version, check_no_telnet, check_password_encryption,
    check_login_banner, check_aaa, check_ntp, check_logging,
    check_no_cdp_global, check_no_http_server, check_snmp_v3
)

# ── Load config from a local file ─────────────────────────────────────
def load_config_file(filepath):
    with open(filepath, "r") as f:
        return f.read()

# ── Run all checks against a config ───────────────────────────────────
def run_checks(hostname, config):
    results = []
    checks = [
        ("SSH version 2",         check_ssh_version),
        ("No telnet on VTY",      check_no_telnet),
        ("Password encryption",   check_password_encryption),
        ("Login banner",          check_login_banner),
        ("AAA new-model",         check_aaa),
        ("NTP server",            check_ntp),
        ("Remote logging",        check_logging),
        ("CDP disabled globally", check_no_cdp_global),
        ("HTTP server disabled",  check_no_http_server),
        ("SNMP v3",               check_snmp_v3),
    ]
    for check_name, check_fn in checks:
        result = check_fn(config)
        results.append({
            "hostname": hostname,
            "check":    check_name,
            "result":   result
        })
    return results

# ── Write results to CSV report ────────────────────────────────────────
def write_report(all_results):
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"audit_report_{timestamp}.csv"
    with open(filename, "w", newline="") as f:
        writer = csv.DictWriter(f,
            fieldnames=["hostname", "check", "result"])
        writer.writeheader()
        writer.writerows(all_results)
    print(f"\nReport saved: {filename}")
    return filename

# ── Main ───────────────────────────────────────────────────────────────
def main():
    config_folder = "sample_configs"
    all_results = []

    config_files = [f for f in os.listdir(config_folder)
                    if f.endswith(".txt")]

    if not config_files:
        print("No config files found in sample_configs folder.")
        return

    for filename in config_files:
        hostname = filename.replace(".txt", "")
        filepath = os.path.join(config_folder, filename)
        print(f"\nAuditing {hostname}...")

        config = load_config_file(filepath)
        results = run_checks(hostname, config)
        all_results.extend(results)

        passes = sum(1 for r in results if r["result"] == "PASS")
        fails  = sum(1 for r in results if r["result"] == "FAIL")
        print(f"  PASS: {passes}  FAIL: {fails}")

        for r in results:
            status = "OK" if r["result"] == "PASS" else "!!"
            print(f"  [{status}] {r['check']}: {r['result']}")

    filename = write_report(all_results)
    os.startfile(filename)

if __name__ == "__main__":
    main()