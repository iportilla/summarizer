# Lessons Learned: Dockerizing the Summarizer

During the process of containerizing this Flask application and preparing it for GitHub, several key technical insights were gained.

## 1. Environment Variable Sanitization
**Problem**: When using Docker's `--env-file` or `docker-compose`, values in the `.env` file like `KEY="value"` resulted in the literal quotes being passed to the application.
**Lesson**: Don't trust the environment parser. Always sanitize sensitive inputs in the application code.
```python
# Strip quotes and whitespace to handle inconsistent .env parsing
API_KEY = (os.getenv("KEY") or "").strip().strip('"').strip("'")
```

## 2. Docker Network Binding
**Problem**: The application was initially bound to `127.0.0.1`, making it unreachable from the Docker host even with port mapping.
**Lesson**: Inside a container, the service must bind to `0.0.0.0` (all interfaces) for the port mapping to work correctly.

## 3. Unified Service Architecture
**Problem**: The original setup required opening `index.html` as a file and running `server.py` separately.
**Lesson**: Serving the frontend directly from Flask (`static_folder="."`) simplifies the architecture for Docker. It allows for a single container image to serve the entire application, reducing complexity for the end-user.

## 4. API Specification Accuracy
**Problem**: A typo in the model name (`gpt-4.1-mini`) caused 404 errors from the OpenAI API.
**Lesson**: Always verify model IDs and API endpoints against the latest provider documentation. Small versioning typos are common and hard to spot.

## 5. Security by Default
**Problem**: Risk of accidental exposure of API keys.
**Lesson**: Implementing defensive configurations (`.gitignore` and `env.sample`) *before* the first push to a public repository is essential. Never rely on manual deletion after a commit has been made.

## 6. Relative Paths in Containerized Web Apps
**Problem**: The frontend failed to fetch from the backend with a "Failed to fetch" error because it was hardcoded to `127.0.0.1:5050`, which only works if the browser and server share the same precise loopback address (often failing in Docker or when accessed via different IP addresses).
**Lesson**: Using relative paths (e.g., `/summarize`) ensures the frontend always reaches the backend regardless of how the user accesses the container (localhost, server IP, or custom port).

## 7. API Endpoint & Payload Compatibility
**Problem**: Using the wrong OpenAI endpoint (`v1/responses`) for a Chat Completion model (`gpt-4o-mini`) resulted in `invalid_api_key` errors, even with a valid key.
**Lesson**: Authentication errors aren't always about the key itself—they can be a side effect of sending an incorrectly structured payload to the wrong API endpoint. Always match the model to its specific API specification (e.g., `v1/chat/completions` for Chat models).
