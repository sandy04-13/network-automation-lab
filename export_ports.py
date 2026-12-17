import csv
from datetime import datetime
from getpass import getpass
from netmiko import ConnectHandler

devices = ["192.168.171.130", "192.168.171.131"]   # IP các router lab
username = "admin"
password = getpass()

rows = []
for ip in devices:
    try:
        with ConnectHandler(device_type="cisco_ios", host=ip,
                            username=username, password=password) as conn:
            hostname = conn.find_prompt().strip("#>")
            ports = conn.send_command("show ip interface brief", use_textfsm=True)
        for p in ports:
            rows.append({
                "device": hostname,
                "ip": ip,
                "interface": p["interface"],
                "ip_address": p["ip_address"],
                "status": p["status"],
                "proto": p["proto"],
            })
    except Exception as e:
        print(f"[LỖI] {ip}: {type(e).__name__}")
count = {}
for r in rows:
    if r["status"] == "up":
        count[r["device"]] = count.get(r["device"], 0) + 1
print(count)
filename = f"ports_{datetime.now():%Y%m%d_%H%M}.csv"
with open(filename, "w", newline="", encoding="utf-8-sig") as f:
    writer = csv.DictWriter(f, fieldnames=rows[0].keys())
    writer.writeheader()
    writer.writerows(rows)

print(f"Đã lưu {len(rows)} dòng vào {filename}")