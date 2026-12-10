
#!/usr/bin/env python3

import socket
import argparse


def check_port(host, port, timeout=2):

    try:
        with socket.create_connection(
            (host, port),
            timeout=timeout
        ):
            return True

    except (OSError, TimeoutError):
        return False


def main():

    parser = argparse.ArgumentParser(
        description="TCP Port Connectivity Checker"
    )

    parser.add_argument(
        "host",
        help="Authorized target hostname or IP address"
    )

    parser.add_argument(
        "-p",
        "--ports",
        nargs="+",
        type=int,
        default=[22, 80, 443, 8080],
        help="Ports to check"
    )

    parser.add_argument(
        "-t",
        "--timeout",
        type=float,
        default=2,
        help="Connection timeout in seconds"
    )

    args = parser.parse_args()

    if not 0 < args.timeout <= 30:
        parser.error("Timeout must be between 0 and 30 seconds")

    if any(port < 1 or port > 65535 for port in args.ports):
        parser.error("Ports must be between 1 and 65535")

    print("=" * 45)
    print("          TCP PORT CHECKER")
    print("=" * 45)

    print("Target:", args.host)

    try:
        resolved_ip = socket.gethostbyname(args.host)
        print("Resolved IP:", resolved_ip)

    except socket.gaierror:
        print("Unable to resolve hostname")
        return

    print("\n[ PORT SCAN RESULTS ]")

    for port in args.ports:

        if check_port(resolved_ip, port, args.timeout):
            print(f"Port {port}: OPEN / ACCEPTING CONNECTIONS")
        else:
            print(f"Port {port}: CLOSED / FILTERED / UNREACHABLE")

    print("\nPort checking completed.")


if __name__ == "__main__":
    main()
