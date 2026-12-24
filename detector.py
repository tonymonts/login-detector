tally = {}

with open ("sample.log") as x:
    y = ("Invalid user")
    for user in x:
        if y in user:
            split = user.split()
            ip = split[9]
            tally[ip] = tally.get(ip,0 ) + 1
print(tally) 
