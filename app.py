import os
import json
import re
import requests

from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS

ROOT = os.path.dirname(os.path.abspath(__file__))

app = Flask(__name__)
CORS(app)

# IBM watsonx.ai configuration
IBM_API_KEY = os.getenv("IBM_API_KEY", "")
IBM_PROJECT_ID = os.getenv("IBM_PROJECT_ID", "")
IBM_URL = os.getenv(
    "IBM_URL",
    "https://eu-de.ml.cloud.ibm.com"
).rstrip("/")

MODEL_ID = os.getenv(
    "IBM_MODEL_ID",
    "ibm/granite-3-8b-instruct"
)

API_VERSION = "2025-02-11"


@app.route("/", methods=["GET"])
def home():
    if os.path.isfile(os.path.join(ROOT, "index.html")):
        return send_from_directory(ROOT, "index.html")

    return jsonify({"error": "index.html not found"}), 404


@app.route("/api/health", methods=["GET"])
def health():
    configured = bool(IBM_API_KEY and IBM_PROJECT_ID and IBM_URL)

    return jsonify({
        "status": "ok",
        "mode": "live" if configured else "setup_required",
        "provider": "IBM watsonx.ai",
        "model": MODEL_ID
    })


@app.route("/api/check-files", methods=["GET"])
def check_files():
    return jsonify({
        "root": ROOT,
        "files": os.listdir(ROOT),
        "index_exists": os.path.isfile(
            os.path.join(ROOT, "index.html")
        )
    })


def granite(prompt, max_new_tokens=900):

    if not all([IBM_API_KEY, IBM_PROJECT_ID, IBM_URL]):
        raise RuntimeError(
            "IBM setup incomplete. Check Render environment variables."
        )

    # Get IBM IAM access token
    token_response = requests.post(
        "https://iam.cloud.ibm.com/identity/token",
        data={
            "grant_type": "urn:ibm:params:oauth:grant-type:apikey",
            "apikey": IBM_API_KEY
        },
        headers={
            "Content-Type": "application/x-www-form-urlencoded"
        },
        timeout=30
    )

    if not token_response.ok:
        raise RuntimeError(
            f"IBM IAM Error {token_response.status_code}: "
            f"{token_response.text[:2000]}"
        )

    token = token_response.json().get("access_token")

    if not token:
        raise RuntimeError("IBM IAM did not return an access token.")

    # IBM Text Generation API
    url = (
        f"{IBM_URL}/ml/v1/text/generation"
        f"?version={API_VERSION}"
    )

    response = requests.post(
        url,
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "Accept": "application/json"
        },
        json={
            "model_id": MODEL_ID,
            "project_id": IBM_PROJECT_ID,
            "input": prompt,
            "parameters": {
                "decoding_method": "greedy",
                "max_new_tokens": max_new_tokens,
                "min_new_tokens": 30
            }
        },
        timeout=120
    )

    if not response.ok:
        raise RuntimeError(
            f"IBM API Error {response.status_code}: "
            f"{response.text[:3000]}"
        )

    result = response.json()

    generated = result.get("results", [])

    if not generated or not generated[0].get("generated_text"):
        raise RuntimeError(
            f"IBM returned an unexpected response: {str(result)[:2000]}"
        )

    return generated[0]["generated_text"].strip()


def parse_json(text):
    text = re.sub(
        r"^```(?:json)?|```$",
        "",
        text.strip(),
        flags=re.I | re.M
    ).strip()

    match = re.search(r"\{.*\}", text, re.S)

    if not match:
        raise ValueError("IBM returned an unexpected response.")

    return json.loads(match.group(0))


@app.route("/api/adapt", methods=["POST"])
def adapt():
    data = request.get_json(force=True)

    content = data.get("content", "").strip()
    level = data.get("proficiency", "beginner")
    subject = data.get("subject", "")

    if not content:
        return jsonify(error="Please provide lesson content."), 400

    prompt = f"""
You are EduAdapt, an educational tutor.
Adapt this lesson for a {level} learner.
Subject: {subject}.

Return ONLY valid JSON with:
adapted_explanation (string),
key_concepts (array),
analogies (array),
follow_up_questions (array).

Keep facts accurate.

Lesson:
{content}
"""

    try:
        return jsonify(parse_json(granite(prompt)))

    except Exception as error:
        app.logger.exception("Adaptation failed")
        return jsonify(error=str(error)), 502


@app.route("/api/pipeline", methods=["POST"])
def pipeline():
    data = request.get_json(force=True)

    content = data.get("content", "").strip()
    subject = data.get("subject", "")
    description = data.get("user_description", "")

    if not content:
        return jsonify(error="Please provide lesson content."), 400

    prompt = f"""
Assess the learner and adapt this lesson.
Learner description: {description}.
Subject: {subject}.

Return ONLY valid JSON with:
proficiency_detected (beginner, intermediate, advanced, expert),
proficiency_confidence (low, medium, high),
adapted_explanation,
key_concepts,
analogies,
follow_up_questions.

Lesson:
{content}
"""

    try:
        return jsonify(parse_json(granite(prompt)))

    except Exception as error:
        app.logger.exception("Pipeline failed")
        return jsonify(error=str(error)), 502


@app.route("/api/quiz", methods=["POST"])
def quiz():
    data = request.get_json(force=True)

    content = data.get("content", "").strip()
    level = data.get("proficiency", "beginner")

    if not content:
        return jsonify(error="Please provide lesson content."), 400

    prompt = f"""
Create exactly 4 multiple-choice questions
for a {level} learner based only on this lesson.

Return ONLY valid JSON:
{{
  "quiz": [
    {{
      "question": "...",
      "options": ["A...", "B...", "C...", "D..."],
      "correct": 0,
      "explanation": "..."
    }}
  ]
}}

The correct answer must be an option index from 0 to 3.

Lesson:
{content}
"""

    try:
        return jsonify(parse_json(granite(prompt)))

    except Exception as error:
        app.logger.exception("Quiz generation failed")
        return jsonify(error=str(error)), 502


if __name__ == "__main__":
    port = int(os.getenv("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
