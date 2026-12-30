THRESHOLD = 3

def count_failed_logins(log_file):
    with open(log_file) as logged:
        tally = {}
        invalid_user = "Invalid user"
        for logs in logged:
            if invalid_user in logs:
                split = logs.split()
                ip = split[9]
                tally[ip] = tally.get(ip, 0) +1
        return(tally)

def print_alerts(tally_input, threshold):
    score = 0
    for address, count in tally_input.items():
        if count > threshold:
            score = score + 1
            print(f"ALERT: {address} made {count} failed attempts")
    return score



failed_logs = count_failed_logins("sample.log")

alert_count = print_alerts(failed_logs, THRESHOLD)


if alert_count == 0:
    print("No suspicious IPs found")





    


    




    





