from cryptography.fernet import Fernet
import os


def write_key():
    key = Fernet.generate_key()
    fd=os.open("key.key",os.O_WRONGLY|os.O_CREAT|os.O_TRUNC,0o6000)
    with os.fdopen(fd, "wb") as key_file:
        key_file.write(key)


def load_key():
    file = open("key.key", "rb")
    key = file.read()
    file.close()
    return key

if not os.path.exists("key.key"):
    if os.path.exists("passwords.txt")>0:
        raise FileNotFoundError("Encryption key is missing, but saved passwords exsit.","Restore the original key.key file.")
    write_key()
key = load_key()
fer = Fernet(key)


def view():
    with open('passwords.txt', 'r') as f:
        for line in f.readlines():
            data = line.rstrip()
            user, passw = data.split("|")
            print("User:", user, "| Password:",
                  fer.decrypt(passw.encode()).decode())


def add():
    name = input('Account Name: ')
    pwd = input("Password: ")

    with open('passwords.txt', 'a') as f:
        f.write(name + "|" + fer.encrypt(pwd.encode()).decode() + "\n")


while True:
    mode = input(
        "Would you like to add a new password or view existing ones (view, add), press q to quit? ").lower()
    if mode == "q":
        break

    if mode == "view":
        view()
    elif mode == "add":
        add()
    else:
        print("Invalid mode.")
        continue
