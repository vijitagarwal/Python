import requests
import re
import joblib
import os

# 1. LOAD THE BRAIN
# We find the file path so it works on both Windows and Ubuntu
current_dir = os.path.dirname(os.path.abspath(__file__))
model_path = os.path.join(current_dir, 'url_model.pkl')
model = joblib.load(model_path)

def calculate_ai_risk(url):
    # Prepare the "Features" for the AI
    length = len(url)
    has_at = 1 if "@" in url else 0
    is_ip = 1 if re.search(r'\d{1,3}\.', url) else 0
    
    # 2. ASK THE AI
    # We pass the data in the same order we trained it: [length, has_at, is_ip]
    prediction = model.predict([[length, has_at, is_ip]])[0]
    
    if prediction == 1:
        return 85, "AI Analysis: High probability of phishing pattern detected."
    else:
        return 10, "AI Analysis: URL structure appears consistent with safe sites."

def inspect_url(url):
    # Ensure it's a full URL
    if not url.startswith("http"):
        url = "https://" + url

    # Get AI Result
    score, ai_msg = calculate_ai_risk(url)
    
    # Technical Header Check (Cybersec)
    hsts = "Scanning..."
    xframe = "Scanning..."
    try:
        response = requests.get(url, timeout=3)
        hsts = "SAFE (Encrypted Only)" if "Strict-Transport-Security" in response.headers else "MISSING (Vulnerable)"
        xframe = "SAFE (Anti-Clickjacking)" if "X-Frame-Options" in response.headers else "MISSING (Vulnerable)"
    except:
        hsts = "Site Unreachable"
        xframe = "Site Unreachable"

    return {
        "score": score,
        "reasons": [ai_msg],
        "hsts": hsts,
        "xframe": xframe
    }