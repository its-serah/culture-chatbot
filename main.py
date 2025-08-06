"""
Simple Chatbot - Main Application
A clean chatbot using Mistral AI.
Perfect for teaching FastAPI + LLM integration!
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
    title="Simple Chatbot API",
    description="A clean chatbot using Mistral AI - perfect for learning!",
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

# Initialize our chatbot
bot = CultureBot()

@app.get("/")
async def root():
    """Welcome endpoint - shows basic info about our chatbot"""
    return {
        "message": "Welcome to Simple Chatbot!",
        "description": "Ask me about anything - I'm powered by Mistral AI!",
        "endpoints": {
            "chat": "/chat - Send a message to the bot",
            "topics": "/topics - Get example topics",
            "docs": "/docs - Interactive API documentation"
        }
    }

@app.post("/chat", response_model=ChatResponse)
async def chat_with_bot(request: ChatRequest):
    """
    Chat with the AI bot!
    Send any message and get an AI-powered response.
    """
    try:
        response = bot.get_response(request.message, request.context)
        return ChatResponse(
            response=response,
            bot_name="SimpleBot",
            timestamp=None  # Will be set automatically by the model
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Bot error: {str(e)}")

@app.get("/topics")
async def get_topics():
    """Get example topics and usage info"""
    return bot.get_available_topics()

@app.get("/health")
async def health_check():
    """Simple health check endpoint"""
    return {"status": "healthy", "bot_ready": bot.is_ready()}

if __name__ == "__main__":
    print("🤖 Starting Simple Chatbot...")
    print("📚 Visit http://localhost:8000/docs for interactive API docs!")
    print("⚠️  Make sure to set MISTRAL_API_KEY environment variable!")
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)
