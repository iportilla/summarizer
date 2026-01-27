# Simple Summarizer (Safe Classroom Version)

A tiny, student-friendly summarizer app:

- Students paste text into a webpage (`index.html`)
- The webpage calls a **local** Flask server (`server.py`)
- The server calls the OpenAI API
- ✅ **No API key in the browser** (safer for classroom use)

## Architecture

```mermaid
graph TD
    A[index.html] -- "POST /summarize (text, style, length)" --> B[server.py]
    B -- "OpenAI API Call" --> C[OpenAI GPT-4o-mini]
    C -- "JSON Response" --> B
    B -- "JSON Response (summary)" --> A
```

## Quickstart (Modern - Docker)

The easiest way to run this is using Docker.

### 1) Set your OpenAI API key
Copy `env.sample` to `.env` and add your key:
```bash
cp env.sample .env
```
Then edit `.env` and set your `OPENAI_API_KEY`:
```text
OPENAI_API_KEY="sk-...your_key..."
```

### 2) Run with Makefile
```bash
make build   # Build the image
make up      # Start the app
```

### 3) Open the app
Visit `http://localhost:5050` in your browser. (The page is served by the container).

---

## Quickstart (Legacy - Local Python)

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
Open `index.html` in your browser or visit `http://localhost:5050`.

## Features

- **Summary Styles**:
  - Bullet points
  - Key points (max 5 bullets)
  - One paragraph
  - Study notes (key terms + takeaways)
- **Adjustable Length**: Short, Medium, Long.

## Change port (if needed)
The application uses the `PORT` environment variable (default: `5050`).

To run on a different port (e.g., 5051):
- **Docker**: Update `PORT` in `Makefile` or `docker-compose.yml`.
- **Local**: `export PORT=5051` then run `python server.py`.

*Note: Since the app uses relative paths, you do NOT need to update any URLs in `index.html`.*

## Notes
- Default model: `gpt-4o-mini` (override with `OPENAI_MODEL`)
- Designed for non-technical students; minimal UI and workflow.

## License
MIT
