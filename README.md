# Hello World Static Server

A minimal Python HTTP server that serves a single static HTML page displaying "Hello World".

## Quick Start

### Local Development

Python 3.7+ is required (no external dependencies).

```bash
python server.py
```

Then open http://localhost:8000 in your browser.

### Docker

Build and run with Docker:

```bash
docker build -t hello-world-server .
docker run -p 8000:8000 hello-world-server
```

## Project Structure

- `server.py` – HTTP server entry point
- `index.html` – Static HTML page
- `Dockerfile` – Container build instructions
- `requirements.txt` – (empty, no dependencies)
- `.gitignore` – Ignores Python cache

## Architecture

As per ADR-001, this service uses Python's built-in `http.server` module for simplicity and zero dependencies. The browser loads the static HTML file directly from the server.