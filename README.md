# 🗳 Election Process Assistant

An interactive, beginner-friendly web application designed to help users understand the election process, timelines, and voting steps in a simple way.

## ✨ Features

1. **Election Process**: An interactive, step-by-step guide explaining the core phases of an election (Registration, Campaigning, Voting, Counting, Results).
2. **Election Timeline**: A clean, structured view of the election phases from start to finish.
3. **How to Vote**: A simple guide explaining what to do at the polling booth on election day.
4. **Ask a Question**: An AI-powered assistant that can answer specific questions about the election process in simple terms.

## 🛠️ Tech Stack

- **Backend**: Python, Flask, Gunicorn
- **Frontend**: HTML5, Vanilla CSS3, JavaScript
- **AI Integration**: Google Gemini API
- **Containerization**: Docker
- **Deployment**: Google Cloud Run (or compatible service)

## 🚀 Live Demo

[Link to Live Demo](#) (Update this with actual link after deployment)

## 💻 Running Locally

### Prerequisites
- Python 3.10+
- Google Gemini API Key

### Steps
1. Clone the repository
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Set your Gemini API key as an environment variable:
   - Windows (Command Prompt): `set GEMINI_API_KEY=your_api_key_here`
   - Windows (PowerShell): `$env:GEMINI_API_KEY="your_api_key_here"`
   - Linux/Mac: `export GEMINI_API_KEY=your_api_key_here`
4. Run the app:
   ```bash
   python app.py
   ```
5. Open your browser and navigate to `http://localhost:8080`

## 🐳 Running with Docker

1. Build the image:
   ```bash
   docker build -t election-process-assistant .
   ```
2. Run the container:
   ```bash
   docker run -p 8080:8080 -e GEMINI_API_KEY=your_api_key_here election-process-assistant
   ```
