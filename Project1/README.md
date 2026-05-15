# MindBuddy - Student Mental Health Chatbot

MindBuddy is a friendly AI-powered chatbot designed to support student mental health. Built with Streamlit and Google's Gemini AI, it provides a safe, supportive space for students to talk about their feelings.

## Features

- **Friendly Persona**: Acts as a supportive senior student, not a clinical therapist
- **Custom UI**: Zen-inspired design with soft blue/white colors and chat bubbles
- **Safety First**: Automatic crisis detection with emergency resources
- **Mood Tracker**: Simple mood logging in the sidebar
- **Quick Calm**: 1-minute breathing exercise timer
- **Session-Based**: Chat history maintained during your session (no persistent storage)

## Setup

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Get Google Gemini API Key**:
   - Visit [Google AI Studio](https://makersuite.google.com/app/apikey)
   - Create a new API key
   - Put it in a `.env` file in the project root (see example below)

3. **Run the App**:
   ```bash
   streamlit run app.py
   ```

## Configuration

Create a file named `.env` in your project root with the following content:

```env
GEMINI_API_KEY=your_api_key_here
```

The application uses `python-dotenv` to load environment variables. Do **not** commit this file to source control.

## Safety & Privacy

- **No Data Storage**: All conversations are session-based only
- **Crisis Detection**: Automatically detects crisis keywords and shows emergency resources
- **Disclaimer**: Removed from the UI to keep interface clean; the code still contains a note that the bot is not a doctor.

## Emergency Resources

If you're in crisis, please contact:
- National Suicide Prevention Lifeline: 988
- Crisis Text Line: Text HOME to 741741
- Local emergency services: 911

## Technologies Used

- Streamlit
- Google Generative AI (Gemini 1.5 Flash)
- Python

## License

This project is for educational and supportive purposes. Always consult qualified mental health professionals for serious concerns.