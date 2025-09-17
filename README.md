📝 Text Analysis: Leverages the Google Gemini model to perform fact-checking on news articles, text snippets, or content scraped from URLs.

🎙️ Audio Deepfake Detection: Analyzes audio files to detect signs of AI-generated or synthetic voices using a specialized Hugging Face model.

🎥 Video Deepfake Detection: A two-step verification process that inspects both the visual and auditory components of a video:

Face Analysis: Scans video frames to identify manipulated or deepfaked faces.

Audio Analysis: Verifies the authenticity of the audio track.

🌐 Multi-Source Input: Accepts direct file uploads, text input, and YouTube video URLs for analysis.

📊 Dynamic Dashboard: A clean user interface to upload content and view analysis results, including a decision, confidence score, and a brief explanation.

📈 Live Stats & History: The homepage displays live statistics on total analyses and accuracy, and a history page logs all past results.
Of course. Here is a complete README.md text for your project. You can create a new file named README.md in your main veritas_project folder and paste this content into it.

Project Veritas
An AI-powered multi-modal platform for detecting misinformation. Veritas analyzes text, audio, and video content to identify fake news, deepfake audio, and manipulated videos, providing a comprehensive truth verification toolkit.

✨ Features
📝 Text Analysis: Leverages the Google Gemini model to perform fact-checking on news articles, text snippets, or content scraped from URLs.

🎙️ Audio Deepfake Detection: Analyzes audio files to detect signs of AI-generated or synthetic voices using a specialized Hugging Face model.

🎥 Video Deepfake Detection: A two-step verification process that inspects both the visual and auditory components of a video:

Face Analysis: Scans video frames to identify manipulated or deepfaked faces.

Audio Analysis: Verifies the authenticity of the audio track.

🌐 Multi-Source Input: Accepts direct file uploads, text input, and YouTube video URLs for analysis.

📊 Dynamic Dashboard: A clean user interface to upload content and view analysis results, including a decision, confidence score, and a brief explanation.

📈 Live Stats & History: The homepage displays live statistics on total analyses and accuracy, and a history page logs all past results.

🛠️ Tech Stack
Backend: Python, Flask, SQLAlchemy

AI Models: Google Gemini 1.5 Flash, Hugging Face Transformers

Frontend: HTML5, CSS3, Vanilla JavaScript (with Chart.js)

Database: SQLite

Folder Structure:
Ensure your files are organized correctly in a main veritas_project folder.

Backend Setup:

Open a terminal and navigate to the backend directory:

Bash

cd path/to/your/veritas_project/backend
Create and activate a Python virtual environment:

Bash

# Create the environment
python -m venv venv

# Activate on Windows
venv\Scripts\activate

# Activate on macOS/Linux
source venv/bin/activate
Install all required Python libraries:

Bash

pip install -r requirements.txt
Initialize the Database: This is a one-time setup step.

Bash

# Open the Flask shell
flask shell

# Inside the shell (>>> prompt), run these commands
from app import db
db.create_all()
exit()
Set Your API Key:

In the backend folder, create a new file named exactly .env.

Open the .env file and add your Gemini API key like this (do not use quotes):

GEMINI_API_KEY=YOUR_API_KEY_HERE
🏃‍♂️ Running the Application
Start the Backend Server:

Make sure you are in the backend directory with your virtual environment active.

Run the Flask server:

Bash

flask run
The server will be running at http://127.0.0.1:5000. Keep this terminal window open.

Launch the Frontend:

In your computer's file explorer, navigate to the frontend folder.

Double-click the index.html file to open it in your web browser.

You can now use the application.

📂 Project Structure
veritas_project/
├── backend/
│   ├── .env              # Stores your secret API key
│   ├── app.py            # Main Flask application
│   ├── requirements.txt  # Python dependencies
│   ├── text_analyzer.py  # Gemini text analysis logic
│   ├── audio_analyzer.py # Hugging Face audio analysis logic
│   └── ...
├── frontend/
│   ├── index.html        # Main landing page
│   ├── dashboard.html    # Page for uploading content
│   ├── css/
│   └── js/
└── README.md             # This file
