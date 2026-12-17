# Check the user exists, then check the password
users = {"asha": "python123", "ravi": "letmein"}

username = "asha"
password = "python123"

if username in users:
    if users[username] == password:
        print("Login successful!")
    else:
        print("Wrong password.")
else:
    print("No such user.")
