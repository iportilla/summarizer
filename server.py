"""Simple Summarizer (Safe Classroom Version)

- Students use a local webpage (index.html).
- The webpage calls this local Flask server.
- The server calls the OpenAI API (API key stays on the server side).

Run:
  pip install -r requirements.txt
  export OPENAI_API_KEY="sk-..."   # mac/linux
  # or on Windows PowerShell:
  #   setx OPENAI_API_KEY "sk-..."
  python server.py

Then open index.html in your browser.
"""

import os
from flask import Flask, request, jsonify
from flask_cors import CORS
import requests

app = Flask(__name__, static_folder=".", static_url_path="")
CORS(app)

def get_clean_env(name: str, default: str = "") -> str:
    val = (os.getenv(name) or default).strip()
    # Remove one or more layers of quotes and extra whitespace
    while len(val) > 1 and ((val[0] == val[-1] and val[0] in ('"', "'")) or val[0].isspace() or val[-1].isspace()):
        val = val.strip().strip('"').strip("'").strip()
    return val

OPENAI_API_KEY = get_clean_env("OPENAI_API_KEY")
OPENAI_MODEL = get_clean_env("OPENAI_MODEL", "gpt-4o-mini")
OPENAI_URL = "https://api.openai.com/v1/chat/completions"

print(f"DEBUG: Using model={OPENAI_MODEL}")
if OPENAI_API_KEY:
    print(f"DEBUG: OPENAI_API_KEY detected (length={len(OPENAI_API_KEY)}, prefix={OPENAI_API_KEY[:10]}..., suffix=...{OPENAI_API_KEY[-4:]})")
else:
    print("DEBUG: OPENAI_API_KEY is MISSING or EMPTY")

@app.get("/")
def index():
    return app.send_static_file("index.html")

def build_prompt(text: str, style: str, length: str) -> str:
    length_guide = {
        "short": "Keep it very short (3–5 bullets or ~3–4 sentences).",
        "medium": "Keep it moderate length (6–10 bullets or ~6–8 sentences).",
        "long": "Keep it detailed (10–14 bullets or 2–3 short paragraphs).",
    }.get(length, "Keep it moderate length.")

    style_guide = {
        "bullets": "Return bullet points only. No intro.",
        "keypoints": "Return between 1 and 5 key bullet points summarizing the text. No intro or outro.",
        "paragraph": "Return a single clear paragraph. No bullet points.",
        "study": "Return: (1) Key terms (3–6), (2) Main ideas (bullets), (3) One takeaway question.",
    }.get(style, "Return bullet points only. No intro.")

    return f"""You are a helpful tutor for non-technical students.
Summarize the following text in plain language.
{length_guide}
{style_guide}

TEXT:
{text}
"""

def extract_output_text(resp_json: dict) -> str:
    """Extracts text from the OpenAI Chat Completions response format."""
    try:
        return resp_json["choices"][0]["message"]["content"].strip()
    except (KeyError, IndexError, TypeError):
        return ""

@app.get("/debug-key")
def debug_key():
    """Diagnostic endpoint to check the state of the API key without exposing it."""
    if not OPENAI_API_KEY:
        return {"error": "Key is missing or empty"}
    
    return {
        "length": len(OPENAI_API_KEY),
        "prefix": OPENAI_API_KEY[:8],
        "suffix": OPENAI_API_KEY[-4:],
        "has_quotes": '"' in OPENAI_API_KEY or "'" in OPENAI_API_KEY,
        "has_whitespace": any(c.isspace() for c in OPENAI_API_KEY),
        "model": OPENAI_MODEL,
        "raw_repr": repr(OPENAI_API_KEY) # To see hidden chars like \r
    }

@app.get("/health")
def health():
    return {"ok": True, "model": OPENAI_MODEL}

@app.post("/summarize")
def summarize():
    if not OPENAI_API_KEY:
        return jsonify({"error": "Missing OPENAI_API_KEY environment variable."}), 500

    data = request.get_json(force=True)
    text = (data.get("text") or "").strip()
    style = (data.get("style") or "bullets").strip()
    length = (data.get("length") or "medium").strip()

    if not text:
        return jsonify({"error": "No text provided."}), 400

    prompt = build_prompt(text, style, length)

    try:
        r = requests.post(
            OPENAI_URL,
            headers={
                "Authorization": f"Bearer {OPENAI_API_KEY}",
                "Content-Type": "application/json",
            },
            json={
                "model": OPENAI_MODEL,
                "messages": [
                    {"role": "system", "content": "You are a helpful tutor for non-technical students."},
                    {"role": "user", "content": prompt}
                ],
                "temperature": 0.7,
            },
            timeout=60,
        )
        if r.status_code != 200:
            try:
                # Try to return the actual JSON error from OpenAI
                err_json = r.json()
                return jsonify(err_json), r.status_code
            except Exception:
                return jsonify({"error": r.text}), r.status_code

        out = r.json()
        summary = extract_output_text(out) or "No output received."
        return jsonify({"summary": summary})

    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "5050")), debug=True)
