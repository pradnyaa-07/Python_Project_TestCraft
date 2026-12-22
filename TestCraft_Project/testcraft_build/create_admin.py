from database import init_db
from auth import create_user

init_db()
print("Create the first TestCraft administrator")
username = input("Admin username: ").strip()
password = input("Admin password: ")
ok, message = create_user(username, password, "admin")
print(message)
