import os
import base64
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.fernet import Fernet
import getpass


def generate_key(master_password: str, salt: bytes):
    """Generates a key from the master password and salt."""
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=100000,
    )
    key = base64.urlsafe_b64encode(kdf.derive(master_password.encode()))
    return Fernet(key)

def save_password(service, password, master_pw):
    salt = os.urandom(16)
    fernet = generate_key(master_pw, salt)
    encrypted_pw = fernet.encrypt(password.encode())

    with open("passwords.txt", "ab") as f:
        f.write(service.encode() + b"|" + salt + b"|" + encrypted_pw + b"\n")
    print(f"Password for {service} saved securely.")

def load_passwords(master_pw):
    if not os.path.exists("passwords.txt"):
        print("No passwords found.")
        return 
    with open("passwords.txt", "rb") as f:
        for line in f:
            service, salt, encrypted_pw = line.split(b"|")
            try:
                fernet = generate_key(master_pw, salt)
                decrypted_pw = fernet.decrypt(encrypted_pw).decode()
                print(f"Service: {service.decode()}, Password: {decrypted_pw}")
            except:
                    print(f"Failed to decrypt password for {service.decode()}. Incorrect master password?")

master = getpass.getpass("Enter Master Password: ")
choice = input("Do you want to (1) Save a password or (2) Load passwords? ")

if choice == "1":
    service = input("Enter the service name: ")
    password = input("Enter the password: ")
    save_password(service, password, master)        
elif choice == "2":
    load_passwords(master)