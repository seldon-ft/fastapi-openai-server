# fastapi-openai-server

A minimal FastAPI web server that forwards prompts to OpenAI's GPT-4o model and returns the response as JSON.

## Requirements

- Python 3.14+
- [uv](https://docs.astral.sh/uv/)
- An OpenAI API key

## Setup

Install dependencies:

```bash
uv sync
```

Create a `.env` file in the project root with your OpenAI API key:

```env
GPT_KEY=sk-...
```

`.env` is listed in `.gitignore`, so the key is not committed.

## Running the server

Development mode, with auto-reload:

```bash
uv run fastapi dev main.py
```

Production mode:

```bash
uv run fastapi run main.py
```

The server listens on `http://127.0.0.1:8000` by default. Interactive API docs are served at `/docs` (Swagger UI) and `/redoc`.

## API

### `GET /`

Health check.

```bash
curl http://127.0.0.1:8000/
```

### `GET /chat`

Sends `prompt` to GPT-4o, with a generic "helpful assistant" system message, and returns the model's reply.

| Query parameter | Type   | Default        | Description                  |
|-----------------|--------|----------------|------------------------------|
| `prompt`        | string | `Inspire Me`   | The user message sent to the model. |

```bash
curl "http://127.0.0.1:8000/chat?prompt=Tell%20me%20a%20joke"
```

Response:

```json
{
  "statement": "Why don't scientists trust atoms? Because they make up everything!"
}
```

## Configuration

| Variable  | Required | Description          |
|-----------|----------|----------------------|
| `GPT_KEY` | Yes      | Your OpenAI API key. |

The model (`gpt-4o`) and system prompt are set in [main.py](main.py).

## Project structure

```
.
├── main.py                         # FastAPI app and routes
├── src/fastapi_openai_server/      # Package stub (console script entry point)
├── pyproject.toml                  # Project metadata and dependencies
└── uv.lock                         # Locked dependency versions
```
