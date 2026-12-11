#  AI Interview Coach

An AI-powered mock interview app with a virtual interviewer who speaks, asks questions, and gives instant feedback with scores.

 **Live Demo:** https://ai-interview-coach-a2j2sugkqbzvxhttdxwykz.streamlit.app/

## Features
- Virtual interviewer (Priya / Arjun) with animated avatar and voice
- 30+ job roles: Software, Core Engineering, Textile, Business, Teaching, or custom role
- Technical and HR rounds, 3 difficulty levels
- Instant feedback: score out of 10, strengths, improvements, better answer
- Progress tracking with average score and history

## Tech Stack
Python, Streamlit, Google Gemini API, Web Speech API, HTML/CSS/JS

## Run Locally
1. Install: `pip install -r requirements.txt`
2. Create a `.env` file: `GEMINI_API_KEY=your_key`
3. Run: `streamlit run app.py`

## Future Scope
Speech-to-text answers, resume-based questions, user login, performance dashboard.
