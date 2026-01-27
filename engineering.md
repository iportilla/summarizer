# Engineering Documentation: Dockerization & Improvements

This document outlines the technical changes made to the "Simple Summarizer" application to modernize its deployment and improve developer experience.

## Overview

The application was transformed from a local-only script to a containerized service. This involved making the Flask server Docker-aware, implementing a static file serving mechanism, and adding robust container orchestration.

## Architecture

The following diagram illustrates the high-level architecture of the system:

```mermaid
graph TD
    User([User Browser]) -- "HTTP GET /" --> Flask[Flask Web Server]
    Flask -- "Serves" --> UI[index.html]
    User -- "HTTP POST /summarize" --> Flask
    Flask -- "API Request (with API Key)" --> OpenAI((OpenAI API))
    OpenAI -- "Response" --> Flask
    Flask -- "JSON Summary" --> User
```

## Request Flow

This sequence diagram shows the step-by-step interaction when a student summarizes text:

```mermaid
sequenceDiagram
    participant U as User Browser
    participant F as Flask Server (Docker)
    participant O as OpenAI API

    U->>F: POST /summarize {text, style, length}
    F->>F: Build prompt template
    F->>O: POST /v1/responses (Bearer Token)
    O-->>F: JSON Completion
    F->>F: Extract text from output
    F-->>U: {summary: "..."}
```

## Technical Changes

### 1. Flask Server Modernization (`server.py`)
- **Container Compatibility**: Changed the bind address from `127.0.0.1` to `0.0.0.0` to allow traffic from the Docker host.
- **Unified Service**: Configured Flask to serve the frontend (`index.html`) using the `static_folder` and `static_url_path` parameters. This eliminates the need for a separate web server or opening a file directly in the browser.
- **Root Route**: Added a `/` route that serves `index.html`.

### 2. Containerization
- **Dockerfile**: Created a lightweight image based on `python:3.11-slim`. It uses a standard pattern: install dependencies first to leverage Docker layer caching, then copy the application code.
- **Docker Compose**: Added `docker-compose.yml` to manage environment variables (`OPENAI_API_KEY`) and port mapping consistently.
- **Exclusion Policy**: Implemented `.dockerignore` to keep the image slim by excluding unnecessary files like `__pycache__`, local virtual environments, and documentation.

### 3. Developer Experience (DX)
- **Makefile**: Created a comprehensive `Makefile` to automate common tasks.
- **Environment Management**: Standardized the use of a `.env` file for API keys.
- **Sample Config**: Provided `env.sample` as a template for new installations.

## Security

Security is a core consideration in this containerized setup:
- **Secrets Protection**: A `.gitignore` file is strictly enforced to prevent `.env` and other sensitive files from being committed to version control.
- **Safe Templates**: `env.sample` provides necessary configuration keys without exposing real secrets.
- **Server-Side Keys**: The OpenAI API key remains exclusively on the server (inside the Docker container), never reaching the client's browser.

## Future Considerations
- **Non-root user**: For better security, the Dockerfile should eventually be updated to run as a non-privileged user.
- **Health Checks**: Implement a native Docker `HEALTHCHECK` using the `/health` endpoint.
