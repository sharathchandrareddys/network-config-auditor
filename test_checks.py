from checks import (
    check_ssh_version, check_no_telnet, check_password_encryption,
    check_login_banner, check_aaa, check_ntp, check_logging,
    check_no_cdp_global, check_no_http_server, check_snmp_v3
)

# This is a sample config that should pass all 10 checks
sample_config = """
ip ssh version 2
service password-encryption
aaa new-model
aaa authentication login default local
ntp server 10.0.0.1
logging host 10.0.0.50
banner login ^
  WARNING: Authorized access only.
^
no ip http server
no cdp run
snmp-server group NETOPS v3 priv
"""

print("Running all 10 checks against sample config...")
print("-" * 45)
print("SSH v2:            ", check_ssh_version(sample_config))
print("No telnet:         ", check_no_telnet(sample_config))
print("Password enc:      ", check_password_encryption(sample_config))
print("Login banner:      ", check_login_banner(sample_config))
print("AAA new-model:     ", check_aaa(sample_config))
print("NTP server:        ", check_ntp(sample_config))
print("Remote logging:    ", check_logging(sample_config))
print("No CDP:            ", check_no_cdp_global(sample_config))
print("No HTTP server:    ", check_no_http_server(sample_config))
print("SNMP v3:           ", check_snmp_v3(sample_config))
print("-" * 45)
print("Done.")