"""
Culture Chatbot - Knowledge Base
This is the heart of our chatbot's knowledge!
Simple, clear, and focused on cultural topics for easy teaching.

Add new topics here following the same structure:
- Topic Name (e.g., "Japanese Tea Ceremony")
- Description (for API docs)
- Keywords (words that trigger this topic)
- Responses (what the bot will say)
- Examples (for API docs)
"""

# Basic greetings our bot can respond to
GREETINGS = [
    "Hello! I'm CultureBot. Ask me about traditions, festivals, or customs from around the world!",
    "Greetings! I'm here to share knowledge about global cultures. What are you curious about today?",
    "Welcome! I can discuss cultural topics like food, music, art, and traditions. How can I help?"
]

# Default responses when the bot doesn't understand
DEFAULT_RESPONSES = [
    "That's a very interesting question! My knowledge is focused on cultural topics like traditions, festivals, and customs. Could you ask me about something in that area?",
    "I'm not sure about that, but I can tell you about many cultural practices. For example, you could ask about Day of the Dead in Mexico or the Holi festival in India.",
    "My expertise is in human cultures. Ask me about a specific tradition, festival, or a cultural aspect like food or art from any part of the world!",
    "I can only answer questions about culture, traditions, and customs from around the world. Please ask me about one of those topics!"
]

# Our main knowledge base of cultural topics
CULTURE_TOPICS = {
    "Japanese Tea Ceremony": {
        "description": "The art and tradition of preparing and serving matcha tea in Japan.",
        "keywords": ["japanese tea", "tea ceremony", "matcha", "chanoyu", "sadō"],
        "responses": [
            "The Japanese Tea Ceremony, or 'Sadō', is a beautiful and spiritual tradition where every movement is meaningful. It emphasizes harmony, respect, purity, and tranquility.",
            "In a traditional Japanese Tea Ceremony, powdered green tea (matcha) is whisked and served with great care. It's not just about drinking tea, but about appreciating the moment and the artistry involved.",
            "The Japanese Tea Ceremony is a highly respected cultural practice that reflects principles of Zen Buddhism. It is a quiet, meditative experience."
        ],
        "examples": [
            "Tell me about the Japanese Tea Ceremony.",
            "What is special about a tea ceremony in Japan?"
        ]
    },
    "Mexican Day of the Dead": {
        "description": "A vibrant festival in Mexico celebrating the lives of deceased loved ones.",
        "keywords": ["day of the dead", "día de los muertos", "mexican festival", "ofrenda", "cempasúchil"],
        "responses": [
            "Día de los Muertos, or Day of the Dead, is a joyful Mexican celebration where families honor their deceased relatives. It's a time of remembrance, not sadness.",
            "During Día de los Muertos, families create 'ofrendas' (altars) with photos, favorite foods, and marigold flowers to welcome the spirits of their loved ones back home.",
            "Day of the Dead is a beautiful blend of indigenous Aztec traditions and Catholicism. It’s a powerful statement about life, death, and family."
        ],
        "examples": [
            "What is the Day of the Dead?",
            "Tell me about Día de los Muertos traditions."
        ]
    },
    "Indian Holi Festival": {
        "description": "The Hindu festival of colors, celebrating spring, love, and new life.",
        "keywords": ["holi", "festival of colors", "indian festival", "hindu festival"],
        "responses": [
            "Holi is a vibrant Hindu festival from India known as the 'Festival of Colors.' People joyfully throw colored powders and water at each other to celebrate the arrival of spring and the triumph of good over evil.",
            "Holi is a time for fun, forgiveness, and new beginnings. It breaks down social barriers as people from all walks of life come together to celebrate.",
            "The colors of Holi have symbolic meanings—red for love and fertility, blue for Krishna, yellow for turmeric (a symbol of purity), and green for spring."
        ],
        "examples": [
            "What is Holi?",
            "Tell me about the festival of colors."
        ]
    },
    "Brazilian Carnival": {
        "description": "The world-famous festival in Brazil known for its samba parades and vibrant costumes.",
        "keywords": ["brazilian carnival", "carnival in rio", "samba parade", "sambódromo"],
        "responses": [
            "The Brazilian Carnival is an electrifying celebration held before Lent, famous for its elaborate parades, samba music, and dazzling costumes. The Rio de Janeiro Carnival is the biggest in the world.",
            "At the heart of the Brazilian Carnival are the samba schools, which compete in huge parades at the Sambódromo. Each school presents a unique theme, with thousands of performers.",
            "Carnival in Brazil is a powerful expression of Afro-Brazilian culture, especially through its music and dance. It's a celebration of life, freedom, and cultural pride."
        ],
        "examples": [
            "What is the Brazilian Carnival?",
            "Tell me about the samba parades in Rio."
        ]
    },
    "Chinese New Year": {
        "description": "The most important festival in China, celebrating the start of the new lunar calendar.",
        "keywords": ["chinese new year", "lunar new year", "spring festival", "zodiac animal"],
        "responses": [
            "Chinese New Year, also known as the Spring Festival, marks the beginning of the lunar calendar. It is a time for family reunions, feasting, and honoring ancestors and deities.",
            "Traditions during Chinese New Year include giving red envelopes (hongbao) with money for good luck, enjoying lion and dragon dances, and setting off firecrackers to ward off evil spirits.",
            "Each Chinese New Year is associated with one of the 12 zodiac animals. The festival is a rich cultural experience that lasts for 15 days, ending with the Lantern Festival."
        ],
        "examples": [
            "What are Chinese New Year traditions?",
            "Tell me about the Lunar New Year celebration."
        ]
    }
}

