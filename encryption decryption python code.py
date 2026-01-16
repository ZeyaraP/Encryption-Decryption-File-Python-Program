from cryptography.fernet import Fernet

key = Fernet.generate_key()

#Encryption

fernet = Fernet(key)

#Writing
with open('key', 'wb') as file:
    file.write(key)

#reading
with open('key', 'rb') as file:
    key = file.read()

#read the file
with open('barcode.jpeg', 'rb') as file:
    orignal_file = file.read()

encrypted = fernet.encrypt(orignal_file)

with open('barcode.jpeg', 'wb') as file:
    file.write(encrypted)

# Decryting the file
fernet = Fernet(key)

with open('barcode.jpeg', 'rb') as file:
    encrypted_file = file.read()

decrypted = fernet.decrypt(encrypted_file)

with open('dec barcode.jpeg', 'wb') as file:
    file.write(decrypted)

 

