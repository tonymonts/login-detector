# DETECTOR P1: rebuild from scratch, with functions
#
# SETTING at the top: THRESHOLD = 3
#
# FUNCTION 1: count_failed_logins(log_file)
#   - opens the file, keeps "Invalid user" lines, counts per IP
#   - its own tally inside. RETURNS the tally. No print.
#
# FUNCTION 2: print_alerts(tally, threshold)
#   - loops with .items(), prints ALERT lines for IPs over threshold
#   - counts alerts. RETURNS the count.
#
# MAIN PART, left edge, at the bottom:
#   - call function 1 with "sample.log", store it
#   - call function 2 with that and THRESHOLD, store it
#   - if the count is 0: print  No suspicious IPs found
#
# PASS 1 (THRESHOLD = 3):  ALERT: 203.0.113.5 made 4 failed attempts
# PASS 2 (THRESHOLD = 10): No suspicious IPs found
THRESHOLD = 10

def count_failed_logins(log_file):
    with open(log_file) as log_file:
        tally = {}
        invalid_user = "Invalid user"
        for logs in log_file:
            if invalid_user in logs:
                split = logs.split()
                ip = split[9]
                tally[ip] = tally.get(ip, 0) +1
        return(tally)

def print_alerts(tally_input, threshold):
    score = 0
    for address, count in tally_input.items():
        if count > THRESHOLD:
            score = score + 1
            print(f"ALERT: {address} made {count} failed attempts")
    return score



failed_logs = count_failed_logins("sample.log")

alert_count = print_alerts(failed_logs, THRESHOLD)


if alert_count == 0:
    print("No suspicous attempts")





    


    




    





