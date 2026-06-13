from datetime import datetime

def log_blocked_ip(ip, reason):
    with open("logs/firewall_blocks.csv", "a") as f:
        f.write(f"{datetime.now()}, {ip}, {reason}\n")
