# AI-Based Smart Job Finder & Apply Assistant

## Features
- PDF/DOCX resume upload and text extraction
- Basic skill detection
- Public job-feed search (Arbeitnow and RemoteOK)
- TF-IDF/cosine-similarity matching
- SQLite application tracker
- Opens employer application pages for user-reviewed completion

## Requirements
- Python 3.11 or 3.12
- Internet connection
- Windows/macOS/Linux

## Windows setup (VS Code Terminal)
1. Extract the ZIP.
2. Open the extracted `ai_job_finder` folder in VS Code.
3. Open Terminal > New Terminal.
4. Create a virtual environment:
   `py -3.11 -m venv .venv`
5. Activate it:
   PowerShell: `.venv\\Scripts\\Activate.ps1`
   If blocked, run: `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`
   then activate again.
6. Install packages:
   `python -m pip install --upgrade pip`
   `pip install -r requirements.txt`
7. Start:
   `streamlit run app.py`
8. Browser opens at `http://localhost:8501`.

## macOS/Linux
`python3 -m venv .venv`
`source .venv/bin/activate`
`pip install -r requirements.txt`
`streamlit run app.py`

## Important limitations
- This starter does not scrape LinkedIn or Indeed. Their access and automation rules change and may restrict bots.
- Job-feed coverage depends on the public providers and may not include every India-based vacancy.
- Job match scores are similarity estimates, not a probability of getting hired.
- It does not bypass CAPTCHA/OTP or auto-submit applications. Review all fields and submit on the employer site yourself.
- Never give the app your job-portal password, OTP, banking details, or government ID numbers.
