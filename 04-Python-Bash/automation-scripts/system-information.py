
#!/usr/bin/env python3

import platform
import socket
import os
import shutil
import getpass
import datetime


def collect_system_information():

    print("=" * 50)
    print("       SYSTEM INFORMATION COLLECTOR")
    print("=" * 50)

    print("\n[ SYSTEM DETAILS ]")

    print("Hostname:", socket.gethostname())
    print("Operating System:", platform.system())
    print("OS Version:", platform.version())
    print("Architecture:", platform.machine())
    print("Processor:", platform.processor())

    print("\n[ USER INFORMATION ]")

    print("Current User:", getpass.getuser())
    print("Python Version:", platform.python_version())

    print("\n[ NETWORK INFORMATION ]")

    try:
        hostname = socket.gethostname()
        ip_address = socket.gethostbyname(hostname)

        print("Hostname:", hostname)
        print("IP Address:", ip_address)

    except socket.gaierror:
        print("Unable to resolve local hostname")

    print("\n[ DISK INFORMATION ]")

    disk = shutil.disk_usage("/")

    print("Total Disk:", round(disk.total / (1024 ** 3), 2), "GB")
    print("Used Disk:", round(disk.used / (1024 ** 3), 2), "GB")
    print("Free Disk:", round(disk.free / (1024 ** 3), 2), "GB")

    print("\n[ TIME INFORMATION ]")

    print("Current Time:", datetime.datetime.now())

    print("\n" + "=" * 50)
    print("System information collection completed.")
    print("=" * 50)


if __name__ == "__main__":
    collect_system_information()
