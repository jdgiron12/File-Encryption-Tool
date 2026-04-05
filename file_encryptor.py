from cryptography.fernet import Fernet

key = Fernet.generate_key()

with open("secret.key", "wb") as key_file:
    key_file.write(key)

cipher = Fernet(key)

file_name = input("Enter file name to encrypt: ")

with open(file_name, "rb") as file:
    file_data = file.read()

encrypted_data = cipher.encrypt(file_data)

with open(file_name, "wb") as file:
    file.write(encrypted_data)

print("File encrypted successfully!")
print("Key saved as secret.key")