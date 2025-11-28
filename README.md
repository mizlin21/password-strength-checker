# 🛡️ Password Strength Checker (Python)

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![Status](https://img.shields.io/badge/Project-Active-brightgreen)
![Security](https://img.shields.io/badge/Focus-Cybersecurity-purple)
![License](https://img.shields.io/badge/License-MIT-yellow)

A beginner-friendly yet security-focused Python tool that evaluates password strength using common industry rules.  
Designed to demonstrate cybersecurity principles, Python scripting skills, and professional documentation standards.

---

## 🚀 Features

- ✔ Evaluates password length  
- ✔ Checks for uppercase & lowercase mix  
- ✔ Detects numbers  
- ✔ Detects symbols  
- ✔ Flags commonly used weak passwords  
- ✔ Provides actionable recommendations  
- ✔ Simple command-line interface  
- ✔ No external dependencies  

---

## 📂 Project Structure

password-strength-checker/
│
├── password_checker.py # Main password evaluation logic
└── README.md # Full documentation


---

## 🧪 How It Works

This script evaluates a password against five major security criteria:

| Factor | Description | Security Benefit |
|--------|-------------|-------------------|
| Length | 12+ characters recommended | Harder to brute-force |
| Upper & Lowercase | Both must be present | Prevents predictable patterns |
| Numbers | At least one digit | Adds variation & entropy |
| Symbols | Special characters required | Expands search space exponentially |
| Common Password Check | Compares against known weak passwords | Prevents dictionary attacks |

After analysis, the script outputs:

- **A strength score (0–5)**  
- **A label (Very Weak → Very Strong)**  
- **Personalized recommendations**

---

## 📸 Example Usage

=== Password Strength Checker ===
This tool does NOT save your password. It only checks it locally.

Enter a password to check: Linda2025!

Result: Strong (score: 4/5)
Nice! Your password looks strong based on these basic rules.


---

## 🛠️ Requirements

- Python 3.8 or higher  
- Windows, macOS, or Linux  
- No external libraries needed  

---

## ▶️ How to Run

1. Clone the repository:
   ```bash
   git clone https://github.com/YOURUSERNAME/password-strength-checker.git

