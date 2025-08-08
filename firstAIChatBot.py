print("🤖 Welcome to Agent Lalo's Chatbot!")
print("Type 'exit' to end the chat.\n")

# Dictionary of questions and answers
faq = {
    "hi":  "Hello! How can I help you today?",
    "hello": "Hello! How can I help you today?",
    "price": "Our chatbot service starts at ₹499/month.",
    "features": "We offer auto-reply, lead capture, and analytics.",
    "demo": "You can request a demo at agentlalo.com!",
    "contact": "You can contact us at support@agentlalo.com.",
    "bye": "Goodbye! Have a great day!",
    "hi" :"Not hi say 'Assalamu Alikum 🥰🥰🥰'"
}

while True:
    user_input = input("You: ").lower()
    
    if user_input == "exit":
        print("🤖 Agent Lalo Bot: Thank you! Chat again soon.")
        break

    # Respond based on dictionary
    response = faq.get(user_input, "Sorry, I didn't understand that. Try asking about 'price', 'features', or 'demo'.")
    
    print("🤖 Agent Lalo Bot:", response)
