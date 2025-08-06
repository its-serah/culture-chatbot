"""
Data Models for Simple Chatbot
Simple Pydantic models for clean API validation
"""
from pydantic import BaseModel, Field
from typing import Optional, List, Dict
from datetime import datetime

class ChatRequest(BaseModel):
    """Request model for chat endpoint"""
    message: str = Field(
        ..., 
        min_length=1,
        max_length=1000,
        description="Your question or message - ask about anything!",
        example="What's the weather like today?"
    )
    context: Optional[str] = Field(
        None,
        description="Optional context for the conversation",
        example="We were talking about programming"
    )

class ChatResponse(BaseModel):
    """Response model from the chatbot"""
    response: str = Field(
        ...,
        description="The bot's AI-powered response"
    )
    bot_name: str = Field(
        default="SimpleBot",
        description="Name of the bot responding"
    )
    timestamp: Optional[datetime] = Field(
        default_factory=datetime.now,
        description="When this response was generated"
    )
    
class CultureTopic(BaseModel):
    """Model for culture topics the bot can discuss"""
    name: str = Field(..., description="Topic name")
    description: str = Field(..., description="Brief description of the topic")
    examples: List[str] = Field(default=[], description="Example questions for this topic")

class BotStatus(BaseModel):
    """Model for bot health status"""
    status: str = Field(..., description="Bot status (healthy/error)")
    bot_ready: bool = Field(..., description="Whether bot is ready to chat")
    topics_loaded: int = Field(default=0, description="Number of culture topics loaded")
