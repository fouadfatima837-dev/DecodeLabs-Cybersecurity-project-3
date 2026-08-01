# 🛡️ Phishing Awareness Analyzer

## 📖 Overview

Phishing Awareness Analyzer is a Python-based cybersecurity tool that helps identify phishing attempts in emails and text messages. It analyzes the provided message for common phishing indicators such as suspicious keywords, malicious URLs, public email domains, excessive capitalization, and other social engineering techniques.

The application generates a detailed analysis report containing a phishing risk score, detected red flags, and security recommendations to help users recognize and avoid phishing attacks.

---

## 🎯 Objectives

- Analyze emails and text messages for phishing indicators.
- Detect suspicious keywords commonly used in phishing attacks.
- Identify malicious or suspicious URLs.
- Generate a phishing risk score.
- Display detailed red flags found in the message.
- Educate users about phishing threats and safe online practices.

---

## ✨ Features

- 🔍 Suspicious keyword detection
- 🌐 URL detection and analysis
- 📧 Public email domain identification
- 🔠 Excessive uppercase text detection
- ❗ Multiple exclamation mark detection
- 📊 Risk score calculation
- ⚠️ Phishing risk classification
- 📝 Detailed analysis report
- 🛡️ Security recommendations

---

## 🛠 Technologies Used

- Python 3.x
- Regular Expressions (`re` module)
- Object-Oriented Programming (OOP)

---

## 📂 Project Structure

```
Phishing-Awareness-Analyzer/
│
├── phishing_analyzer.py
├── README.md
└── sample_messages.txt (Optional)
```

---

## 🚀 Installation

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/phishing-awareness-analyzer.git
```

### 2. Navigate to the Project Folder

```bash
cd phishing-awareness-analyzer
```

### 3. Run the Program

```bash
python phishing_analyzer.py
```

---

## ▶️ How It Works

1. Launch the application.
2. Paste or type an email/message.
3. The analyzer scans the message for phishing indicators.
4. A risk score is calculated.
5. The application displays:
   - Risk Score
   - Security Verdict
   - Red Flags
   - Security Recommendations

---

## 📷 Sample Input

```text
URGENT!!

Your bank account has been suspended.

Click here:
https://secure-login-update.com

Verify your password immediately!!
```

---

## 📊 Sample Output

```text
=================================================
            ANALYSIS REPORT
=================================================

Risk Score : 8

Verdict : HIGH RISK PHISHING

Red Flags Found

1. Suspicious keyword detected: urgent
2. Suspicious keyword detected: verify
3. Suspicious keyword detected: password
4. Contains clickable URL
5. Excessive exclamation marks

Security Advice

• Do NOT click suspicious links.
• Never share passwords or OTPs.
• Verify the sender before responding.
• Report phishing emails.
```

---

## 📈 Risk Classification

| Risk Score | Classification |
|------------|----------------|
| 0 – 3 | 🟢 Likely Safe |
| 4 – 6 | 🟡 Suspicious |
| 7+ | 🔴 High Risk Phishing |

---

## 🔍 Detection Techniques

The application checks for:

- Suspicious keywords
- Urgent or threatening language
- Fake login requests
- Public email domains
- Hyperlinks
- Long URLs
- URLs containing '@'
- Multiple hyphens in URLs
- Excessive uppercase words
- Excessive punctuation

---

## 🎓 Learning Outcomes

This project helps learners understand:

- Phishing attack techniques
- Social engineering attacks
- Email security fundamentals
- Regular Expressions in Python
- Object-Oriented Programming
- Secure coding practices
- Basic threat analysis

---

## 🚀 Future Enhancements

- Graphical User Interface (Tkinter)
- Machine Learning phishing detection
- VirusTotal API integration
- Email attachment scanning
- Domain reputation checking
- PDF report generation
- CSV report export
- Flask/Django web application
- Real-time email scanning

---

## 👩‍💻 Author

**Fatima Fouad**

Cyber Security Student

---

## 📜 License

This project is developed for educational purposes only.

You are free to use, modify, and improve this project for learning and research purposes.

---

## ⭐ Acknowledgement

This project was developed as part of a Cyber Security learning program to improve phishing awareness and strengthen practical cybersecurity skills through hands-on implementation.
