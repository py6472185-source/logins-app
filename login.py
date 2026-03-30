users={}

while True:
    print("\n1.Signup")
    print("2.login")
    print("3.Show user list")
    print("4.Exit")
    
    choice = input("Enter Your Choice: ")
    if choice == "1":
        username = input("Enter the username: ")
        password = input("Enter the password: ")

        if len(password) < 6:
            print("Password must be at least 6 characters ❌")
            continue 
        
        if username in users:
            print("Username Already Exits!!!")
        
        else:
            users[username] = password
            print("Signup Successful")

    elif choice == "2":
        attempt=3
        while attempt > 0:
            username = input("Enter the username: ")
            password = input("Enter the password: ")
        
            if username in users and users[username] == password:
               print("Login Successful")
               break

            else:
               attempt -= 1
               print("Invalid Credential")
    if attempt == 0:
        print("Account Locked")
    
    elif choice == "3":
        print("Registered Users:")
        for user in users:
            print(user)
    
    elif choice == "4":
        print("Good bye")
        break
    else: 
        print("Invalid Choice")
    