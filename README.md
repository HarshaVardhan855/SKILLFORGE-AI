# SkillForge AI — Setup & Run Guide

## 1. Install dependencies
```
pip install -r requirements.txt
```

## 2. Set your Gemini API Key (optional — app works in demo mode without it)
Open `.env` and replace `your_gemini_api_key_here` with your real key:
```
GEMINI_API_KEY=AIza...
```
Get a free key at: https://aistudio.google.com/app/apikey

## 3. Run the app
```
streamlit run app.py
```

The app will open at http://localhost:8501
