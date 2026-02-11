# 🔐 Secure Python Password Manager

A lightweight, local password manager built with Python that uses **AES-256 encryption** to keep your credentials safe.

## ✨ Features
* **Master Password Security:** Uses PBKDF2 with 100,000 iterations to derive keys.
* **AES-256 Encryption:** Powered by the `cryptography` library (Fernet).
* **Local Storage:** Your data never leaves your machine.
* **Salting:** Every entry has a unique random salt.

## 🚀 How to Use
1. Clone the repo: `git clone https://github.com/YourUsername/Secure-Pass-Manager.git`
2. Install dependencies: `pip install -r requirements.txt`
3. Run the manager: `python manager.py`

## ⚠️ Disclaimer
This project is for educational purposes. Always use a trusted Password Manager.