# Network Automation Lab

Python scripts that automate routine tasks on Cisco IOS routers using
[Netmiko](https://github.com/ktbyers/netmiko). Tested in an EVE-NG lab.

## Scripts

| File | What it does |
|---|---|
| `test.py` | Connects to one router and prints `show ip interface brief` |
| `backup_all.py` | Saves the running-config of several routers to timestamped `.txt` files |
| `check_port.py` | Lists interfaces that should be up but are down, and reports unreachable devices |
| `parse_ports.py` | Parses `show ip interface brief` into structured data with TextFSM |
| `export_ports.py` | Collects interface status from several routers into a CSV file |
| `push_config.py` | Pushes an interface description to several routers (lab only) |
| `rollback_config.py` | Reverts the change made by `push_config.py` |
## Requirements

- Python 3.12
- `python -m pip install netmiko`
- Old IOS images that only offer SHA-1 key exchange need `python -m pip install "paramiko<5"`

## Usage

1. Edit the `host` / `devices` values in the script to match your lab.
2. Run, for example: `python backup_all.py`
3. Enter the router password when prompted. Passwords are never stored in the code.

## Notes

- Intended for lab use only. Do not run against production devices without approval.
- Backup files (`*.txt`) are excluded by `.gitignore`.
