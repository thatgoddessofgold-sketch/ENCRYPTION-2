# Advanced Encryption Tool

## Objective

This project is a Python-based Advanced Encryption Tool developed for the CODTECH Internship.

The application securely encrypts and decrypts files using AES-256 encryption with password-based key derivation.

---

## Features

### 1. File Encryption

Encrypts a selected file using AES-256 and stores it with the `.enc` extension.

Screenshot:
encrypt.png

---

### 2. File Decryption

Decrypts an encrypted file using the correct password and restores the original contents.

Screenshot:
decrypt.png

---

### 3. Password Protection

Uses PBKDF2 with SHA-256 to derive a secure encryption key from the user's password.

Screenshot:
encrypt.png

---

### 4. AES-256 Encryption

Implements AES-256 encryption using the `cryptography` library for secure file protection.

Screenshot:
decrypt.png

---

## Technologies Used

- Python
- cryptography

---

## Conclusion

This project demonstrates secure file encryption and decryption using modern cryptographic techniques. By combining AES-256 encryption with PBKDF2 key derivation, the application provides a practical example of protecting sensitive files with password-based encryption.