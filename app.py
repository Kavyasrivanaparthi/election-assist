import os
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Try to import Gemini, but don't fail if it's missing (e.g. on older Python versions)
has_ai = False
try:
    import google.generativeai as genai
    genai.configure(api_key=os.environ.get("GEMINI_API_KEY", ""))
    has_ai = True
except ImportError:
    print("Warning: google.generativeai module not found. AI features will be mocked.")

SYSTEM_PROMPT = "You are an assistant that explains elections in a simple, clear, and beginner-friendly way. Always answer in steps if possible."

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/ask', methods=['POST'])
def ask_question():
    user_question = request.json.get('question')
    if not user_question:
        return jsonify({"error": "No question provided"}), 400

    if not has_ai:
        return jsonify({"answer": "I am a mock assistant because the AI module (`google-generativeai`) requires Python 3.9+, but you are running Python 3.7. The full AI will work when deployed to Cloud Run via Docker!\n\nHere is a mock answer to: **" + user_question + "**"}), 200

    if not os.environ.get("GEMINI_API_KEY"):
        return jsonify({"error": "Gemini API key not configured. Please set the GEMINI_API_KEY environment variable."}), 500

    try:
        model = genai.GenerativeModel('gemini-1.5-flash')
        prompt = f"{SYSTEM_PROMPT}\n\nUser Question: {user_question}"
        response = model.generate_content(prompt)
        return jsonify({"answer": response.text})
    except Exception as e:
        error_msg = str(e)
        print(f"Error generating content: {error_msg}")
        return jsonify({"error": f"Error from Google AI: {error_msg}"}), 500

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 8080))
    app.run(host='0.0.0.0', port=port, debug=True)
