from getpass import getpass
from netmiko import ConnectHandler

devices = ["192.168.171.130", "192.168.171.131"]   # IP các router lab
username = "admin"
password = getpass()

commands = [
    "interface Ethernet0/1",
    "description LAB-LINK-RESERVED",
]

for ip in devices:
    try:
        with ConnectHandler(device_type="cisco_ios", host=ip,
                            username=username, password=password) as conn:
            hostname = conn.find_prompt().strip("#>")
            conn.send_config_set(commands)
            conn.save_config()
            result = conn.send_command("show running-config interface Ethernet0/1")
        print(f"\n=== {hostname} ({ip}) ===")
        print(result)
    except Exception as e:
        print(f"[LỖI] {ip}: {type(e).__name__}")