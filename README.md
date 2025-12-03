🔐 Password Cracking Lab — Dictionary Attack (Educational)

This repository contains an educational cybersecurity lab that demonstrates how a dictionary-based password attack works in a safe, controlled environment.
The purpose of this project is to help students, developers, and security researchers understand:

How weak passwords can be cracked

Why strong password policies matter

How attackers commonly use wordlists

How to evaluate password strength and cracking effectiveness

This project is NOT intended for malicious use. It is designed strictly for learning and authorized security testing.

📁 Project Structure
cracker.py

Implements the dictionary attack logic.
It takes a wordlist file and attempts to match each word against the stored password hashes.
This helps users explore how quickly common or weak passwords can be guessed.

create_lab_users.py

Creates a set of sample users with hashed passwords.
This script allows you to generate a safe, isolated lab environment with mock user accounts—perfect for training and demonstrations.

evaluate_results.py

Evaluates the results produced by the cracking script.
It shows which accounts were cracked, which passwords were found, and provides insight into the effectiveness of dictionary attacks.

🚀 Getting Started
Requirements

Python 3.x

Hashing libraries (e.g., hashlib)

A wordlist text file (for testing purposes only)

Setup

Clone the repository:

git clone https://github.com/akashsh0804-creator/Password_Cracker
cd <your-repo-folder>

1. Create test users
python create_lab_users.py

2. Run the dictionary attack
python cracker.py

3. Evaluate results
python evaluate_results.py

📊 What You’ll Learn

How dictionary attacks work

How password hashes are stored and compared

The importance of strong, unpredictable passwords

How to analyze cracking results and identify weak credentials

⚠️ Ethical & Legal Notice

This project is provided strictly for educational and authorized security testing.
Using password-cracking techniques on systems you do not own or have explicit permission to test is illegal and unethical.

By using this repository, you agree to use it responsibly and in compliance with all applicable laws.

📜 License

Choose an open-source license (MIT, GPL, Apache, etc.) based on your preference.
