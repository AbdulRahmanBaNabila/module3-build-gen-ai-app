# app.py
# -----------------------------------------------------------------------------
# Flask entrypoint for Module 3: Build a generative AI Application with LangChain
# Routes:
#   GET  /          -> render index.html
#   POST /generate  -> call selected LLM via LangChain and return JSON
# -----------------------------------------------------------------------------

from flask import Flask, request, jsonify, render_template
from model import llama3_response, granite_response, mixtral_response
import time

app = Flask(__name__)

@app.route('/', methods=['GET'])
def index():
    """Render the landing page (templates/index.html)."""
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate():
    """
    Accept JSON payload:
      {
        "message": "<user prompt>",
        "model": "llama|granite|mixtral"
      }
    Returns JSON with model output and duration.
    """
    data = request.get_json(silent=True) or {}
    user_prompt = data.get('message')
    model = data.get('model')

    if not user_prompt or not model:
        return jsonify({"error": "Missing message or model selection"}), 400

    system_prompt = """
        You are an AI assistant helping with customer inquiries.
        Provide a helpful and concise response.
    """
    

    start_time = time.time()
    try:
        if "llama" in model.lower():
            result = llama3_response(system_prompt, user_prompt)
        elif "granite" in model.lower():
            result = granite_response(system_prompt, user_prompt)
        elif "mixtral" in model.lower():
            result = mixtral_response(system_prompt, user_prompt)
        else:
            return jsonify({"error": "Invalid model selection"}), 400

        result["duration"] = time.time() - start_time
        return jsonify(result)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    # Debug only applies when running: python app.py
    app.run(debug=True)
