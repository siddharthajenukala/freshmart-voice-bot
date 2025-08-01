# 🧠 FreshMart AI Voice Assistant

A full-stack AI-powered voice call assistant for businesses, built with real APIs and AI.

## Features

- Voice-to-text transcription using Whisper
- Intent detection and structured order extraction via GPT-3.5
- Order confirmation flow with voice
- File-based order storage
- Live dashboard to view orders (Streamlit)
- Optional SMS confirmation via Twilio

## Setup

1. Install requirements:
```
pip install -r requirements.txt
```

2. Set credentials in `app.py`:
- Twilio SID
- Twilio Auth
- OpenAI Key
- Twilio SMS Number (optional)

3. Run the voice app:
```
python app.py
```

4. Run the order dashboard:
```
streamlit run dashboard.py
```

