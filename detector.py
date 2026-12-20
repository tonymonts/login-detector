with open ("./auth.log") as  x:
    y = ("Invalid user")
    for user in x:
        if y in user:
            split = user.split()
            print(f"here are the users: {split[7]} here are the ip: {split[9]} ")
