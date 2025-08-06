
# Simple Chatbot

A clean, straightforward chatbot using Mistral AI. Built with FastAPI for easy teaching and integration.

This project is designed for beginners who want to learn how to integrate LLMs into web applications without unnecessary complexity. It's easy to understand, modify, and expand.

## Features

- **LLM Powered**: Uses Mistral AI for intelligent responses on any topic.
- **Clean Code**: Simple, readable structure perfect for learning.
- **FastAPI**: Modern, fast web framework with automatic API docs.
- **Swagger UI**: Interactive API documentation right out of the box.
- **Beginner-Friendly**: Perfect for a 2-hour teaching session on chatbots and LLM APIs.

## How to Get Started

### Prerequisites

- Python 3.8+
- Pip (Python package installer)
- Mistral API key (get one free at https://console.mistral.ai/)

### 1. Set Up a Virtual Environment

It's best practice to create a virtual environment to keep project dependencies isolated.

```bash
# Create a virtual environment
python -m venv venv

# Activate it
source venv/bin/activate
```

### 2. Set Your API Key

Set your Mistral API key as an environment variable:

```bash
export MISTRAL_API_KEY="your-api-key-here"
```

### 3. Install Dependencies

Install the required Python packages from the `requirements.txt` file.

```bash
pip install -r requirements.txt
```

### 4. Run the Chatbot

That's it! Now you can start the chatbot server.

```bash
python main.py
```

You will see a message indicating the server is running:

```
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
INFO:     Started reloader process [12345] using statreload
INFO:     Started server process [12347]
INFO:     Waiting for application startup.
INFO:     Application startup complete.
```

### 5. Talk to Your Bot!

Your chatbot is now live and ready to chat. You can interact with it in two ways:

1.  **Interactive Docs (Swagger UI)**:
    Open your web browser and go to [http://localhost:8000/docs](http://localhost:8000/docs). You can test all the API endpoints here.

2.  **Command Line (cURL)**:
    You can also send a request from your terminal.

    ```bash
    curl -X 'POST' \
      'http://localhost:8000/chat' \
      -H 'accept: application/json' \
      -H 'Content-Type: application/json' \
      -d '{ "message": "What is machine learning?" }'
    ```

## How to Teach With This Project

This chatbot is designed to be taught in under 2 hours. Here is a potential lesson plan:

1.  **Introduction (20 mins)**
    - What is a chatbot? What is an API? What is an LLM?
    - Introduce the goal: a simple AI-powered chatbot.
    - Explain the project structure (main.py, bot logic, models).

2.  **The API Layer (30 mins)**
    - Go through `main.py`.
    - Explain FastAPI, routes (`@app.post`), and request/response models.
    - Show the automatic docs at `/docs`.

3.  **The LLM Integration (40 mins)**
    - Explain `culture_bot.py` (the Mistral AI integration).
    - Show how API keys work and environment variables.
    - Modify the system prompt to change the bot's personality!

4.  **Testing & Deployment (30 mins)**
    - Test the chatbot with different prompts.
    - Discuss API costs, rate limiting, and best practices.
    - Q&A session.

## Next Steps

Want to make the chatbot even better? Here are some ideas:

- **Better System Prompts**: Experiment with different system prompts to change the bot's personality and expertise.
- **Conversation Memory**: Add a database to store conversation history for better context.
- **Connect a Frontend**: Build a simple web interface with HTML, CSS, and JavaScript that talks to this API.
- **Try Different Models**: Experiment with other Mistral models like `mistral-large-latest` for more capable responses.
- **Add Rate Limiting**: Implement rate limiting to control API usage and costs.

