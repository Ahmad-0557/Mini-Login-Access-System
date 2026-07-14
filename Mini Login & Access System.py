name = input("Enter your name: ")
password = input("Enter your password: ")
userinfo = {
    "username": "Ahmad",
    "password": "Mr@123456",
}
if name == userinfo["username"] and password == userinfo["password"]:
    print("Login successful!")
else:
    print("Login failed! Please check your username and password.")
