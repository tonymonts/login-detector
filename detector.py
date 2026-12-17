with open("./auth.log") as x:
    a = ("Invalid user")
    for users in x:
        if a in users:
            print(f"Here are the failed login attempt:{users.strip()}")
