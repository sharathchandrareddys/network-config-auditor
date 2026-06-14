def check_ssh_version(config):
    """SSH version 2 must be configured"""
    if "ip ssh version 2" in config:
        return "PASS"
    return "FAIL"

def check_no_telnet(config):
    """Telnet must not be enabled on VTY lines"""
    if "transport input telnet" in config:
        return "FAIL"
    return "PASS"

def check_password_encryption(config):
    """Service password-encryption must be enabled"""
    if "service password-encryption" in config:
        return "PASS"
    return "FAIL"

def check_login_banner(config):
    """A login banner must exist"""
    if "banner login" in config:
        return "PASS"
    return "FAIL"

def check_aaa(config):
    """AAA new-model must be configured"""
    if "aaa new-model" in config:
        return "PASS"
    return "FAIL"

def check_ntp(config):
    """NTP server must be configured"""
    if "ntp server" in config:
        return "PASS"
    return "FAIL"

def check_logging(config):
    """Logging to a remote host must be configured"""
    if "logging host" in config:
        return "PASS"
    return "FAIL"

def check_no_cdp_global(config):
    """CDP should be disabled globally"""
    if "no cdp run" in config:
        return "PASS"
    return "FAIL"

def check_no_http_server(config):
    """HTTP server must be disabled"""
    if "no ip http server" in config:
        return "PASS"
    return "FAIL"

def check_snmp_v3(config):
    """SNMPv3 should be used instead of v1/v2"""
    if "snmp-server group" in config and "v3" in config:
        return "PASS"
    return "FAIL"