THRESHOLD = 3

def count_failed_logins(log_file):
    tally = {}
    try:
        with open(log_file) as logged:
            invalid_user = "Invalid user"
            for logs in logged:
                if invalid_user in logs:
                    split = logs.split()
                    ip = split[9]
                    tally[ip] = tally.get(ip, 0) +1

    except FileNotFoundError:
        print(f"Error: could not find {log_file}")

    return (tally)

def print_alerts(tally_input, threshold):
    total = 0
    for address, count in tally_input.items():
        if count > threshold:
            total = total + 1
            print(f"ALERT: {address} made {count} failed attempts")
    return total


tally_count = count_failed_logins("sample.log")
alert_count_name = print_alerts(tally_count, THRESHOLD)

if len(tally_count) > 0 and alert_count_name == 0:
    print("No suspicious IPs found")








    


    




    





