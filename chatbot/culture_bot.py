"""
Simple Chatbot using Mistral AI
Clean, straightforward LLM API call - perfect for teaching!
"""
import os
from typing import Optional
from mistralai import Mistral

class CultureBot:
    """
    A simple chatbot that uses Mistral AI for responses.
    Clean and easy to understand!
    """
    
    def __init__(self):
        """Initialize the bot with Mistral client"""
        self.name = "CultureBot"
        
        # Get API key from environment
        api_key = os.getenv("MISTRAL_API_KEY")
        if not api_key:
            raise ValueError("MISTRAL_API_KEY environment variable is required!")
            
        self.client = Mistral(api_key=api_key)
        self.model = "mistral-small-latest"  # Fast and cost-effective model
        self._ready = True
        
        # System prompt to guide the AI's behavior
        self.system_prompt = """
You are a helpful and friendly chatbot. You can discuss any topic the user is interested in.
Keep your responses conversational, informative, and engaging.
If you don't know something, just say so honestly.
"""
        
    def get_response(self, message: str, context: Optional[str] = None) -> str:
        """
        Get response from Mistral AI
        
        Args:
            message: User's message
            context: Optional conversation context
            
        Returns:
            AI-generated response
        """
        try:
            # Build the conversation messages
            messages = [
                {"role": "system", "content": self.system_prompt}
            ]
            
            # Add context if provided
            if context:
                messages.append({
                    "role": "user", 
                    "content": f"Context: {context}\n\nUser message: {message}"
                })
            else:
                messages.append({
                    "role": "user", 
                    "content": message
                })
            
            # Call Mistral API
            response = self.client.chat.complete(
                model=self.model,
                messages=messages,
                max_tokens=500,  # Keep responses reasonably short
                temperature=0.7  # Nice balance of creativity and consistency
            )
            
            return response.choices[0].message.content
            
        except Exception as e:
            return f"Sorry, I'm having trouble right now. Error: {str(e)}"
    
    def get_available_topics(self) -> dict:
        """Since we use an LLM, we can discuss any topic!"""
        return {
            "message": "I can discuss any topic you're interested in!",
            "examples": [
                "Tell me about Japanese culture",
                "What's the weather like?", 
                "Explain quantum physics",
                "Help me write some code",
                "What are some good books to read?"
            ]
        }
    
    def is_ready(self) -> bool:
        """Check if bot is ready to respond"""
        return self._ready and self.client is not None
