# Sentinel URL Scanner

Sentinel URL Scanner is a FastAPI web app that performs a quick phishing-oriented URL inspection using:

- A lightweight machine learning model
- Basic HTTP security header checks
- A simple dashboard-style UI

The app accepts a URL, predicts phishing risk based on URL structure, and reports selected security header signals.

## Project Overview

Core files:

- `main.py`: FastAPI app and routes
- `logic.py`: URL analysis logic, model loading, and header checks
- `train_ai.py`: Model training and export script
- `templates/index.html`: Frontend template
- `url_model.pkl`: Trained model used at runtime

## Features

- Fast URL scan via browser form
- ML-based risk scoring from URL features:
  - URL length
  - Presence of @
  - IP-like pattern in URL
- Security header checks:
  - Strict-Transport-Security (HSTS)
  - X-Frame-Options
- Risk report rendered directly in UI

## How It Works

1. User submits URL on the home page.
2. The app sends the URL to the scan endpoint.
3. The scanner normalizes URL input (adds `https://` if needed).
4. ML model predicts phishing likelihood and returns a risk score.
5. App performs a short HTTP request to inspect key headers.
6. Results are displayed in the web interface.

## Tech Stack

- Python 3.9+
- FastAPI
- Uvicorn
- Jinja2 templates
- Requests
- Scikit-learn
- Pandas
- Joblib

## Installation

1. Open terminal in the project folder:

   ```bash
   cd d:/Python/damn1
   ```

2. Create and activate a virtual environment (recommended):

   ```bash
   python -m venv .venv
   ```

   Windows PowerShell:

   ```powershell
   .venv\Scripts\Activate.ps1
   ```

   Windows CMD:

   ```cmd
   .venv\Scripts\activate.bat
   ```

3. Install dependencies:

   ```bash
   pip install fastapi uvicorn jinja2 requests scikit-learn pandas joblib python-multipart
   ```

## Run the Project

1. Train or refresh the model:

   ```bash
   python train_ai.py
   ```

2. Start the FastAPI app:

   ```bash
   uvicorn main:app --reload
   ```

3. Open in browser:

   ```
   http://127.0.0.1:8000
   ```

## API Endpoints

- `GET /`  
  Renders the scanner page.

- `POST /scan`  
  Accepts form field `url` and returns scan results on the same page.

## Model Details

Training script `train_ai.py` creates a `RandomForestClassifier` using small demo data and exports `url_model.pkl`.

Current feature set used by scanner:

- `length`: character count of URL
- `has_at`: `1` if `@` exists, else `0`
- `is_ip`: `1` if URL appears to contain numeric IP pattern, else `0`

Prediction mapping:

- phishing-like prediction -> score `85` and high-risk message
- safe-like prediction -> score `10` and low-risk message

## Security Header Checks

During scan, the app requests the URL with a short timeout and checks:

- `Strict-Transport-Security` -> SAFE or MISSING
- `X-Frame-Options` -> SAFE or MISSING

If request fails, status becomes `Site Unreachable`.

## Known Limitations

- The ML dataset is intentionally tiny and illustrative, not production-grade.
- Only a few URL-based features are used; sophisticated phishing can bypass this.
- Header checks are minimal and do not represent a full security audit.
- Network-dependent behavior can vary based on target site response/latency.

## Troubleshooting

- Model file missing error:
  - Run training first with `python train_ai.py`.
  - Ensure `url_model.pkl` exists in project root.
- Form handling errors:
  - Verify `python-multipart` is installed.
- `Site Unreachable` results:
  - Confirm target URL is valid and accessible.
  - Check local network/firewall.
- Template rendering issue:
  - The template currently includes commented markup around Jinja blocks that may break rendering in some setups.

## Suggested Improvements

- Expand dataset and retrain with real labeled URLs.
- Add more features:
  - domain age
  - WHOIS metadata
  - entropy
  - suspicious keywords
  - TLD risk
- Expose JSON API response option for integrations.
- Add unit and integration tests.
- Add logging and structured error handling.
- Containerize with Docker for easier deployment.

## Disclaimer

This tool is for educational and preliminary screening use only.
It should not be used as a sole decision system for security-critical workflows.
