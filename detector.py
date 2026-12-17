with open("./auth.log") as x:
    for a in x:
        print(f"Here are the failed login attempt:{a.strip()}") 
