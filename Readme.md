# AI Ticket Summarizer

An AI-powered backend application that summarizes customer support tickets using Large Language Models (LLMs).

## Features

- Accepts customer support tickets through a REST API.
- Generates concise ticket summaries using an LLM.
- Integrates with OpenRouter API.
- Built with asynchronous request handling.
- Includes input validation and error handling.

## Tech Stack

- Python
- FastAPI
- OpenRouter API
- OpenAI Python SDK
- Uvicorn

## Installation and Setup

1. Clone the repository:

   ```bash
   git clone YOUR_REPOSITORY_URL
   ```

2. Navigate to the project directory:

   ```bash
   cd AI-Chatbot
   ```

3. Create and activate a virtual environment:

   ```bash
   python -m venv venv
   ```

4. Install dependencies:

   ```bash
   pip install fastapi uvicorn openai python-dotenv typing_extensions
   ```

5. Create a `.env` file in the root directory:

   ```env
   OPENROUTER_API_KEY=your_api_key
   OPENROUTER_MODEL=your_model_name
   ```

6. Start the server:

   ```bash
   uvicorn app.main:app --reload
   ```

## API Endpoint

**POST** `/api/summarize`

Accepts customer support ticket text and returns an AI-generated summary.

Example request:

```bash
curl -X POST http://127.0.0.1:8000/api/summarize \
-H "Content-Type: text/plain" \
-d "My laptop is not charging despite changing the adapter."
```

## Security

API keys are stored in environment variables and should never be committed to GitHub.