"""
Culture Chatbot - Main Application
A simple, clean chatbot focused on cultural topics and discussions.
Perfect for teaching FastAPI basics!
"""
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import uvicorn

from chatbot.culture_bot import CultureBot
from chatbot.models import ChatRequest, ChatResponse

# Initialize FastAPI app with nice docs
app = FastAPI(
    title="Culture Chatbot API",
    description="A simple chatbot that discusses culture, traditions, and customs from around the world",
    version="1.0.0",
    docs_url="/docs",  # Swagger UI
    redoc_url="/redoc"  # Alternative docs
)

# Enable CORS for frontend integration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize our culture bot
culture_bot = CultureBot()

@app.get("/")
async def root():
    """Welcome endpoint - shows basic info about our chatbot"""
    return {
        "message": "Welcome to Culture Chatbot!",
        "description": "Ask me about cultures, traditions, festivals, food, and customs from around the world!",
        "endpoints": {
            "chat": "/chat - Send a message to the bot",
            "topics": "/topics - Get available culture topics",
            "docs": "/docs - Interactive API documentation"
        }
    }

@app.post("/chat", response_model=ChatResponse)
async def chat_with_bot(request: ChatRequest):
    """
    Chat with the culture bot!
    Send a message and get a response about cultural topics.
    """
    try:
        response = culture_bot.get_response(request.message, request.context)
        return ChatResponse(
            response=response,
            bot_name="CultureBot",
            timestamp=None  # Will be set automatically by the model
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Bot error: {str(e)}")

@app.get("/topics")
async def get_culture_topics():
    """Get list of culture topics the bot can discuss"""
    return culture_bot.get_available_topics()

@app.get("/health")
async def health_check():
    """Simple health check endpoint"""
    return {"status": "healthy", "bot_ready": culture_bot.is_ready()}

if __name__ == "__main__":
    print("🌍 Starting Culture Chatbot...")
    print("📚 Visit http://localhost:8000/docs for interactive API docs!")
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)
