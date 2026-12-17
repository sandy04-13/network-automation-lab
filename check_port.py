from netmiko import ConnectHandler
from getpass import getpass
from netmiko.exceptions import NetmikoTimeoutException, NetmikoAuthenticationException

devices = ["192.168.171.130", "192.168.171.131"]   # đổi thành IP NAT của R1, R2
username = "admin"
password = getpass()

for ip in devices:
    try:
        with ConnectHandler(device_type="cisco_ios", host=ip,
                            username=username, password=password) as conn:
            hostname = conn.find_prompt().strip("#>")
            output = conn.send_command("show ip interface brief")
        print(f"\n=== {hostname} ({ip}) ===")
        for line in output.splitlines()[1:]:
            cols = line.split()
            if len(cols) >= 6:
                name, status, proto = cols[0], cols[-2], cols[-1]
                if status == "up" and proto == "up":
                    print(f"  [UP]   {name}")
                elif "administratively" not in line:
                    print(f"  [DOWN] {name} ({status}/{proto})")
    except NetmikoTimeoutException:
        print(f"[MẤT KẾT NỐI] {ip}: không phản hồi, kiểm tra nguồn hoặc đường quản lý")
    except NetmikoAuthenticationException:
        print(f"[SAI TÀI KHOẢN] {ip}: kiểm tra username hoặc mật khẩu")
    except Exception as e:
        print(f"[LỖI] {ip}: {type(e).__name__}")#thử git
