from cryptography.fernet import Fernet

with open("secret.key", "rb") as key_file:
    key = key_file.read()

cipher = Fernet(key)

file_name = input("Enter file name to decrypt: ")

with open(file_name, "rb") as file:
    encrypted_data = file.read()

decrypted_data = cipher.decrypt(encrypted_data)

with open(file_name, "wb") as file:
    file.write(decrypted_data)

print("File decrypted successfully!")