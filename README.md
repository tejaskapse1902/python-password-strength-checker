# 🔐 Password Strength Checker (Python CLI)

A simple and interactive **Python Command-Line Application** that analyzes the **strength of a user-entered password** based on different security criteria including:
- Length
- Digits
- Uppercase & Lowercase letters
- Special characters

The program provides **strength classification** and **suggestions for improvement**, making it useful for learning password validation logic and basic security practices.

---

## 🚀 Features
- Evaluates password strength based on industry-standard rules
- Detects use of:
  - Numbers
  - Uppercase & lowercase letters
  - Special characters
  - Minimum length (8+ characters)
- Displays improvement suggestions
- Handles empty input validation
- Clean CLI user interface

---

## 🧠 Concepts Used
| Concept | Description |
|---------|-------------|
Functions | Modular code structure |
Conditional checks | Validations & scoring rules |
`any()` built-in | Character searching |
String handling | `.islower()` `.isupper()` `.isdigit()` |
`string.punctuation` | Special character detection |
Match-Case | Result selection (Python 3.10+) |
Input validation | Prevents empty password entry |

---

## 📂 Project Structure
```bash
📁 password-strength-checker
├── main.py
└── README.md
```

---

## ▶ How to Run
#### **Using Python**
```bash
python main.py
```

---

## Example Input / Output
```bash
==== Password Strength Checker ====

Enter password here : Test@123

=== Necessary Suggestions ===
- Your password has all Necessary Suggestions!

=== Password Strength ===
'Test@123' is very strong password!
```

---

## 🌱 Future Enhancements
- Password generator tool
- Password visibility toggle
- GUI version using Tkinter
- Strength meter visual bar
- Save password logs (encrypted)

---

## 🤝 Contributing
- Contributions, issues, and feature requests are welcome.
- Feel free to fork the repository and raise a pull request.

---

## 📧 Contact
- Tejas Kapse
- 🔗 GitHub: https://github.com/tejaskapse1902
- 📩 Email: tejaskapse19@gmail.com

---