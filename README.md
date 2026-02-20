# 🔐 Phishing URL Detection Tool

A web-based phishing URL detection application built using Flask.(IN LOCAL SERVER)

This tool analyzes URLs using rule-based security checks to identify potentially suspicious or malicious links.

---

## 🚀 Features

- Detects suspicious URLs
- Checks for:
  - IP address usage instead of domain
  - Presence of "@" symbol
  - URL length
  - HTTPS protocol
- Simple and clean web interface

---

## 🛠 Tech Stack

- Python
- Flask
- HTML
- CSS
- Gunicorn (for deployment)

---

## 📂 Project Structure

phishing-url-detector/
│
├── app.py
├── requirements.txt
├── templates/
│   └── index.html

---

## ⚙️ How to Run Locally

1. Install dependencies:
   pip install -r requirements.txt

2. Run the app:
   python app.py

3. Open browser:
   http://127.0.0.1:5000

---

## ⚠ Disclaimer

This project is created for educational and portfolio purposes.
It uses basic rule-based detection and does not guarantee 100% accuracy.

---

## 👨‍💻 Author

Sudhansu Kumar Sahoo
