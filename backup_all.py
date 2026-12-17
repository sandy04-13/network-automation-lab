from netmiko import ConnectHandler
from getpass import getpass
from datetime import datetime

devices = ["192.168.171.131", "192.168.171.130"]   # đổi thành IP các router lab
username = "admin"
password = getpass()

for ip in devices:
    try:
        with ConnectHandler(device_type="cisco_ios", host=ip,
                            username=username, password=password) as conn:
            hostname = conn.find_prompt().strip("#>")
            config = conn.send_command("show running-config")
        filename = f"{hostname}_{datetime.now():%Y%m%d_%H%M}.txt"
        with open(filename, "w", encoding="utf-8") as f:
            f.write(config)
        print(f"[OK]   {ip} -> {filename}")
    except Exception as e:
        print(f"[LỖI]  {ip}: {type(e).__name__}")