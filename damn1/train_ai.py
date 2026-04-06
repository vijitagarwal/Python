import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import joblib # This saves the "brain" to a file

# 1. THE DATA: In a real project, this would be a CSV with 10,000 rows.
# 0 = Safe, 1 = Phishing
data = {
    'length': [15, 20, 80, 100, 12, 95],
    'has_at': [0, 0, 1, 1, 0, 1],
    'is_ip':  [0, 0, 0, 1, 0, 1],
    'label':  [0, 0, 1, 1, 0, 1] 
}

df = pd.DataFrame(data)

# 2. THE TRAINING
X = df[['length', 'has_at', 'is_ip']] # Features
y = df['label'] # Answers

model = RandomForestClassifier()
model.fit(X, y)

# 3. THE EXPORT: Save the trained model so the web app can use it
joblib.dump(model, 'url_model.pkl')
print("AI Model trained and saved as url_model.pkl!")