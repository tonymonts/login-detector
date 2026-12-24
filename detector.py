tally = {}
invalid_user = "Invalid user"

with open("sample.log") as sample_log:
    for line in sample_log:
        if invalid_user in line:
            split = line.split()
            ip = split[9]
            tally[ip] = tally.get(ip, 0) + 1

for address, count in tally.items():
    if count > 3:
        print(f"ALERT: {address} made {count} failed attempts")
