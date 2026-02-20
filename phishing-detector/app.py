from flask import Flask, render_template, request
import re

app = Flask(__name__)

def check_phishing(url):
    score = 0
    
    if len(url) > 75:
        score += 1
        
    if "@" in url:
        score += 1
        
    if not url.startswith("https"):
        score += 1
        
    ip_pattern = r"(\d{1,3}\.){3}\d{1,3}"
    if re.search(ip_pattern, url):
        score += 1

    if score >= 2:
        return "⚠️ Suspicious URL Detected"
    else:
        return "✅ URL Looks Safe"

@app.route("/", methods=["GET", "POST"])
def home():
    result = ""
    if request.method == "POST":
        url = request.form["url"]
        result = check_phishing(url)
    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run()