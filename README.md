# 🔐 Secure Password Manager & Validator

A Python-based security tool designed to handle user registration, password strength validation, and encrypted storage.
This project simulates a real-world authentication system by ensuring users create high-quality passwords before they are scrambled and stored.

## 🚀 Features

- **Dynamic Strength Validator:** Analyzes passwords in real-time based on a custom point-scoring system (Length, Casing, Digits, and Special Characters).
- **Caesar Cipher Encryption:** Scrambles plain-text passwords using a shifting algorithm before saving them to a physical file.
- **Persistent Storage:** Saves user credentials to a `.txt` file using the `append` mode, ensuring data isn't lost when the program closes.
- **Secure Login System:** Includes a "3-strike" lockout mechanism to prevent brute-force login attempts.
- **Duplicate Prevention:** Checks the existing database to ensure usernames remain unique.

## 📖 How It Works

1. **Register:** The user chooses a unique username.
2. **Validate:** The user creates a password. The system checks if it meets the "Medium" strength threshold (at least 10 points).
3. **Encrypt:** The accepted password is sent to the `caesar_cipher` function, which shifts every character by 3 positions.
4. **Store:** The username and the *encrypted* password are saved to `password1.txt`.
5. **Login:** The user must enter their original credentials to match the record in the active session.

## 💻 Tech Stack
- **Language:** Python 3.x
- **Storage:** Flat File (.txt)