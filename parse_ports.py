from netmiko import ConnectHandler
from getpass import getpass
from pprint import pprint

router = {
    "device_type": "cisco_ios",
    "host": "192.168.171.131",   # đổi thành IP router lab
    "username": "admin",
    "password": getpass(),
}

with ConnectHandler(**router) as conn:
    interfaces = conn.send_command("show ip interface brief", use_textfsm=True)
for item in interfaces:
    if item["status"] == "up" and item["proto"] == "up":
        print(f'{item["interface"]}: {item["ip_address"]}')