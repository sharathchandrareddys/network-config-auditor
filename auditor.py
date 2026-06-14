
import csv
import datetime
from netmiko import ConnectHandler
from checks import (
    check_ssh_version, check_no_telnet, check_password_encryption,
    check_login_banner, check_aaa, check_ntp, check_logging,
    check_no_cdp_global, check_no_http_server, check_snmp_v3
)

# ── Load device inventory ──────────────────────────────────────────────
def load_devices(filename="devices.csv"):
    devices = []
    with open(filename, newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            devices.append(row)
    return devices

# ── Connect and pull config via SSH ───────────────────────────────────
def get_config(device):
    connection = ConnectHandler(
        host=device["hostname"],
        device_type=device["device_type"],
        username=device["username"],
        password=device["password"]
    )
    config = connection.send_command("show running-config")
    connection.disconnect()
    return config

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
    devices = load_devices()
    all_results = []

    check_names = [
        "SSH version 2", "No telnet on VTY", "Password encryption",
        "Login banner", "AAA new-model", "NTP server",
        "Remote logging", "CDP disabled globally",
        "HTTP server disabled", "SNMP v3"
    ]

    for device in devices:
        hostname = device["hostname"]
        print(f"\nConnecting to {hostname}...")
        try:
            config = get_config(device)
            results = run_checks(hostname, config)
            all_results.extend(results)
            passes = sum(1 for r in results if r["result"] == "PASS")
            fails  = sum(1 for r in results if r["result"] == "FAIL")
            print(f"  PASS: {passes}  FAIL: {fails}")
            for r in results:
                status = "OK" if r["result"] == "PASS" else "!!"
                print(f"  [{status}] {r['check']}: {r['result']}")
        except Exception as e:
            print(f"  ERROR connecting to {hostname}: {e}")
            for check_name in check_names:
                all_results.append({
                    "hostname": hostname,
                    "check":    check_name,
                    "result":   "ERROR"
                })

    write_report(all_results)

if __name__ == "__main__":
    main()