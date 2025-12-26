import nltk
import re
from nltk.corpus import stopwords

# Download required NLTK data
nltk.download('stopwords')

stop_words = set(stopwords.words('english'))

# Simple responses
responses = {
    "greeting": ["hello", "hi", "hey"],
    "services": ["service", "offer", "provide"],
    "contact": ["contact", "support", "help"],
    "hours": ["time", "hours", "working"],
    "bye": ["bye", "exit", "quit"]
}

def get_response(user_input):
    user_input = user_input.lower()
    user_input = re.sub(r'[^a-zA-Z ]', '', user_input)
    words = user_input.split()
    words = [w for w in words if w not in stop_words]

    for key, keywords in responses.items():
        for word in words:
            if word in keywords:
                if key == "greeting":
                    return "Hello! How can I help you today?"
                elif key == "services":
                    return "We provide AI, ML, and software development services."
                elif key == "contact":
                    return "You can contact support at support@example.com."
                elif key == "hours":
                    return "Our working hours are Monday to Friday, 9 AM to 6 PM."
                elif key == "bye":
                    return "Thank you! Have a great day 😊"

    return "Sorry, I didn't understand that. Can you please rephrase?"

print("🤖 Customer Service Chatbot")
print("Type 'bye' to exit.\n")

while True:
    user = input("You: ")
    reply = get_response(user)
    print("Bot:", reply)
    if "great day" in reply:
        break
