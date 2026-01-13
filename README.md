# Simple Summarizer (Safe Classroom Version)

A tiny, student-friendly summarizer app:

- Students paste text into a webpage (`index.html`)
- The webpage calls a **local** Flask server (`server.py`)
- The server calls the OpenAI API
- ✅ **No API key in the browser** (safer for classroom use)

## Quickstart

### 1) Install dependencies

```bash
pip install -r requirements.txt
```

### 2) Set your OpenAI API key

**Mac / Linux**
```bash
export OPENAI_API_KEY="sk-...your_key..."
```

**Windows PowerShell**
```powershell
setx OPENAI_API_KEY "sk-...your_key..."
```
Then open a **new** terminal window.

### 3) Start the server

```bash
python server.py
```

Check:
- `http://127.0.0.1:5050/health`

### 4) Open the app

Open `index.html` in your browser. Paste text → choose style/length → **Summarize**.

## Change port (if needed)

```bash
export PORT=5051
python server.py
```

Then update `SERVER_URL` in `index.html` to `http://127.0.0.1:5051`.

## Notes
- Default model: `gpt-4.1-mini` (override with `OPENAI_MODEL`)
- Designed for non-technical students; minimal UI and workflow.

## License
MIT
