
# Culture Chatbot

A simple, clean, and modular chatbot focused on cultural topics. Built with FastAPI for easy teaching and integration.

This project is designed for beginners who want to learn how to build a practical chatbot without unnecessary complexity. It's easy to understand, modify, and expand.

## Features

- **Simple & Focused**: Answers questions about culture, traditions, festivals, and customs.
- **Modular Code**: Clean separation between the API (main.py), chatbot logic (culture_bot.py), and data (culture_data.py).
- **FastAPI Powered**: Modern, fast web framework for building APIs.
- **Swagger UI**: Interactive API documentation right out of the box.
- **Beginner-Friendly**: Perfect for a 2-hour teaching session on chatbots and APIs.

## How to Get Started

### Prerequisites

- Python 3.8+
- Pip (Python package installer)

### 1. Set Up a Virtual Environment

It's best practice to create a virtual environment to keep project dependencies isolated.

```bash
# Create a virtual environment
python -m venv venv

# Activate it
source venv/bin/activate
```

### 2. Install Dependencies

Install the required Python packages from the `requirements.txt` file.

```bash
pip install -r requirements.txt
```

### 3. Run the Chatbot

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

### 4. Talk to Your Bot!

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
      -d '{ "message": "Tell me about the festival of colors" }'
    ```

## How to Teach With This Project

This chatbot is designed to be taught in under 2 hours. Here is a potential lesson plan:

1.  **Introduction (15 mins)**
    - What is a chatbot? What is an API?
    - Introduce the goal: a simple, culture-themed bot.
    - Explain the project structure (main, chatbot, data).

2.  **The API Layer (30 mins)**
    - Go through `main.py`.
    - Explain FastAPI, routes (`@app.post`), and request/response models.
    - Show the automatic docs at `/docs`.

3.  **The Chatbot Brain (45 mins)**
    - Explain `culture_bot.py` (the core logic).
    - Show how it finds keywords in `culture_data.py`.
    - Modify `culture_data.py` to add a new topic live!

4.  **Putting It All Together (30 mins)**
    - Run the server and test the new topic.
    - Discuss how to expand it (more topics, better logic, etc.).
    - Q&A session.

## Next Steps

Want to make the chatbot even better? Here are some ideas:

- **Add More Topics**: Expand the `CULTURE_TOPICS` dictionary in `culture_data.py` with more cultural knowledge.
- **Improve the Logic**: Make the bot smarter. You could use NLP libraries like spaCy or NLTK to understand user intent better.
- **Connect a Frontend**: Build a simple web interface with HTML, CSS, and JavaScript that talks to this API.
- **Add Conversation History**: Modify the bot to remember the last few messages for better context.

