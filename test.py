from netmiko import ConnectHandler
from getpass import getpass

router = {
    "device_type": "cisco_ios",
    "host": "192.168.171.131",   # đổi thành IP router
    "username": "admin",
    "password": getpass(),
}

with ConnectHandler(**router) as conn:
    print(conn.send_command("show ip interface brief"))