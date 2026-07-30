import os
import base64
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes


def derive_key(password, salt):
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,           # 32 bytes = AES-256
        salt=salt,
        iterations=100000,
    )
    return kdf.derive(password.encode())


def encrypt_file(filename, password):

    if not os.path.exists(filename):
        print("File not found.")
        return

    with open(filename, "rb") as file:
        data = file.read()

    salt = os.urandom(16)
    nonce = os.urandom(12)

    key = derive_key(password, salt)

    aes = AESGCM(key)

    encrypted = aes.encrypt(nonce, data, None)

    with open(filename + ".enc", "wb") as file:
        file.write(salt + nonce + encrypted)

    print("\n✅ File encrypted successfully!")
    print("Saved as:", filename + ".enc")


def decrypt_file(filename, password):

    if not os.path.exists(filename):
        print("File not found.")
        return

    with open(filename, "rb") as file:
        data = file.read()

    salt = data[:16]
    nonce = data[16:28]
    encrypted = data[28:]

    key = derive_key(password, salt)

    aes = AESGCM(key)

    try:
        decrypted = aes.decrypt(nonce, encrypted, None)

        output = filename.replace(".enc", "_decrypted.txt")

        with open(output, "wb") as file:
            file.write(decrypted)

        print("\n✅ File decrypted successfully!")
        print("Saved as:", output)

    except Exception:
        print("\n❌ Wrong password or corrupted file.")


print("=" * 40)
print(" Advanced Encryption Tool")
print("=" * 40)

print("1. Encrypt File")
print("2. Decrypt File")
print("3. Exit")

choice = input("\nEnter your choice: ")

if choice == "1":

    filename = input("Enter file name: ")
    password = input("Enter password: ")

    encrypt_file(filename, password)

elif choice == "2":

    filename = input("Enter encrypted file (.enc): ")
    password = input("Enter password: ")

    decrypt_file(filename, password)

elif choice == "3":

    print("Goodbye!")

else:

    print("Invalid choice.")