users = {}

def signup():
    name = input("New username: ")
    password = input("New password: ")
    users[name] = password
    print("Account created")

def login():
    name = input("Username: ")
    password = input("Password: ")
    if name in users and users[name] == password:
        print("Login success")
    else:
        print("Wrong username or password")

while True:
    choice = input("1 Signup  2 Login  3 Exit: ")
    if choice == "1":
        signup()
    elif choice == "2":
        login()
    elif choice == "3":
        break
