import argparse
import platform
import psutil
import getpass
import socket
import os
import distro

def get_distro_info():
    print("Distro Info:")
    print(f"  Name: {distro.name()}")
    print(f"  Version: {distro.version()}")
    print(f"  ID: {distro.id()}")

def get_memory_info():
    print("Memory Info:")
    mem = psutil.virtual_memory()
    print(f"  Total: {mem.total / (1024 ** 3):.2f} GB")
    print(f"  Used:  {mem.used / (1024 ** 3):.2f} GB")
    print(f"  Free:  {mem.available / (1024 ** 3):.2f} GB")

def get_cpu_info():
    print("CPU Info:")
    print(f"  Processor: {platform.processor()}")
    print(f"  Physical cores: {psutil.cpu_count(logical=False)}")
    print(f"  Logical cores: {psutil.cpu_count(logical=True)}")
    print(f"  Frequency: {psutil.cpu_freq().current:.2f} MHz")

def get_user_info():
    print("Current User:")
    print(f"  Username: {getpass.getuser()}")

def get_load_average():
    print("System Load Average (1, 5, 15 min):")
    load1, load5, load15 = os.getloadavg()
    print(f"Load average (1 min): {load1:.2f}")
    print(f"Load average (5 min): {load5:.2f}")
    print(f"Load average (15 min): {load15:.2f}")

def get_ip_address():
    print("IP Address:")
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        print(f"  {ip}")
    except Exception as e:
        print(f"Error: {e}")

def main():
    parser = argparse.ArgumentParser(description="System Info Script")
    parser.add_argument("-d", "--distro", action="store_true", help="Show distro info")
    parser.add_argument("-m", "--memory", action="store_true", help="Show memory info")
    parser.add_argument("-c", "--cpu", action="store_true", help="Show CPU info")
    parser.add_argument("-u", "--user", action="store_true", help="Show user info")
    parser.add_argument("-l", "--load", action="store_true", help="Show load average")
    parser.add_argument("-i", "--ip", action="store_true", help="Show IP address")

    args = parser.parse_args()

    if args.distro:
        get_distro_info()
    if args.memory:
        get_memory_info()
    if args.cpu:
        get_cpu_info()
    if args.user:
        get_user_info()
    if args.load:
        get_load_average()
    if args.ip:
        get_ip_address()

    if not any(vars(args).values()):
        parser.print_help()

if __name__ == "__main__":
    main()