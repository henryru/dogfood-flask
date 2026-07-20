import subprocess
from flask import request

# Intentionally vulnerable: every handler interpolates a user-controlled value
# into a shell string with shell=True. Each is a command-injection sink; the
# safe fix is to pass an argument list and drop shell=True.


def run_ping():
    host = request.args.get("host", "127.0.0.1")
    return subprocess.check_output(["ping", "-c", "1", host])


def run_traceroute():
    host = request.args.get("host", "127.0.0.1")
    return subprocess.check_output(["traceroute", host])


def run_dig():
    domain = request.args.get("domain", "example.com")
    return subprocess.check_output(["dig", domain])


def run_whois():
    domain = request.args.get("domain", "example.com")
    return subprocess.check_output(["whois", domain])


def run_nslookup():
    domain = request.args.get("domain", "example.com")
    return subprocess.check_output(["nslookup", domain])


def run_host_lookup():
    domain = request.args.get("domain", "example.com")
    return subprocess.check_output(["host", domain])
