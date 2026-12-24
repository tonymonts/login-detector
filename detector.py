# Settings and starting values
THRESHOLD = 3
tally = {}
invalid_user = "Invalid user"
alert_count = 0
# Read the log and count failed logins per IP
with open("sample.log") as sample_log:
    for line in sample_log:
        if invalid_user in line:
            split = line.split()
            ip = split[9]
            tally[ip] = tally.get(ip, 0) + 1
# Check each IP and alert if it is over the threshold
for address, count in tally.items():
    if count > THRESHOLD:
        alert_count = alert_count + 1
        print(f"ALERT: {address} made {count} failed attempts") 

# Report when no suspicious IPs were found
if alert_count == 0:
    print("No suspicious IPs found")

