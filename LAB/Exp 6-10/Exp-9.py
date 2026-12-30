
# Brute Force Attack Detection

login_logs = [
    ("192.168.1.10", "Failed"),
    ("192.168.1.20", "Success"),
    ("192.168.1.10", "Failed"),
    ("192.168.1.10", "Failed"),
    ("192.168.1.30", "Success"),
    ("192.168.1.10", "Failed")
]

failed_attempts = {}

# Analyze login logs
for ip, status in login_logs:
    if status == "Failed":
        failed_attempts[ip] = failed_attempts.get(ip, 0) + 1

print("BRUTE FORCE ATTACK DETECTION")
print("--------------------------------")

for ip, count in failed_attempts.items():
    print("IP Address:", ip)
    print("Failed Attempts:", count)

    if count >= 3:
        print("Status: Brute Force Attack Detected")
    else:
        print("Status: Normal Activity")

    print("--------------------------------")

