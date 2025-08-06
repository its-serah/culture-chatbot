"""
Culture Chatbot Core Logic
Simple, focused chatbot that discusses cultural topics
No complicated AI - just good responses about culture!
"""
import random
from typing import Dict, List, Optional
from .culture_data import CULTURE_TOPICS, GREETINGS, DEFAULT_RESPONSES

class CultureBot:
    """
    A simple culture-focused chatbot that provides information about
    traditions, customs, festivals, and cultural practices worldwide.
    """
    
    def __init__(self):
        """Initialize the culture bot with knowledge base"""
        self.name = "CultureBot"
        self.topics = CULTURE_TOPICS
        self.greetings = GREETINGS
        self.default_responses = DEFAULT_RESPONSES
        self._ready = True
        
    def get_response(self, message: str, context: Optional[str] = None) -> str:
        """
        Generate a response about cultural topics based on user message
        
        Args:
            message: User's question or message
            context: Optional conversation context
            
        Returns:
            Bot's response about cultural topics
        """
        message_lower = message.lower().strip()
        
        # Handle greetings
        if self._is_greeting(message_lower):
            return random.choice(self.greetings)
        
        # Find matching culture topic
        topic_response = self._find_topic_response(message_lower, context)
        if topic_response:
            return topic_response
            
        # Check for specific cultural keywords
        keyword_response = self._check_cultural_keywords(message_lower)
        if keyword_response:
            return keyword_response
            
        # Default response encouraging cultural discussion
        return random.choice(self.default_responses)
    
    def _is_greeting(self, message: str) -> bool:
        """Check if message is a greeting"""
        greeting_words = ["hello", "hi", "hey", "greetings", "good morning", 
                         "good afternoon", "good evening", "howdy"]
        return any(greeting in message for greeting in greeting_words)
    
    def _find_topic_response(self, message: str, context: Optional[str] = None) -> Optional[str]:
        """Find response from culture topics"""
        for topic_name, topic_data in self.topics.items():
            # Check if message mentions this topic
            keywords = topic_data.get("keywords", [])
            if any(keyword in message for keyword in keywords):
                responses = topic_data.get("responses", [])
                if responses:
                    response = random.choice(responses)
                    # Add context if provided
                    if context:
                        response += f"\n\nGiven your interest in {context}, you might also find it interesting that many cultures share similar values but express them differently!"
                    return response
        return None
    
    def _check_cultural_keywords(self, message: str) -> Optional[str]:
        """Check for general cultural keywords and provide helpful responses"""
        cultural_keywords = {
            "tradition": "Traditions are fascinating! They connect us to our ancestors and help preserve cultural identity. What specific tradition interests you?",
            "festival": "Festivals are wonderful celebrations of culture! They often mark important seasons, harvests, or historical events. Which festival would you like to know about?",
            "food": "Food is such an important part of culture! Every cuisine tells a story about geography, history, and values. What cultural food traditions interest you?",
            "religion": "Religious practices deeply influence culture and daily life around the world. Each faith contributes unique perspectives and traditions.",
            "language": "Language shapes how we think and express culture! There are over 7,000 languages worldwide, each carrying unique cultural wisdom.",
            "art": "Art reflects the soul of a culture! From ancient cave paintings to modern expressions, art tells the story of human creativity and values.",
            "music": "Music is universal yet uniquely cultural! Every society has developed its own musical traditions that express their joys, sorrows, and celebrations."
        }
        
        for keyword, response in cultural_keywords.items():
            if keyword in message:
                return response
        
        return None
    
    def get_available_topics(self) -> Dict[str, List[str]]:
        """Get all available culture topics the bot can discuss"""
        topics = {}
        for topic_name, topic_data in self.topics.items():
            topics[topic_name] = {
                "description": topic_data.get("description", "Cultural topic"),
                "keywords": topic_data.get("keywords", []),
                "example_questions": topic_data.get("examples", [])
            }
        return topics
    
    def is_ready(self) -> bool:
        """Check if bot is ready to respond"""
        return self._ready and len(self.topics) > 0
