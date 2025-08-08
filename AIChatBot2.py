import datetime

print("🤖 Welcome to Agent Lalo's Smart Chatbot!")
print("Type 'exit' to end the chat.\n")

# Predefined FAQs
faq = {
    "hello": "Hello! How can I help you today?",
    "price": "Our chatbot service starts at ₹499/month.",
    "features": "We offer auto-reply, lead capture, and analytics.",
    "demo": "You can request a demo at agentlalo.com!",
    "contact": "You can contact us at support@agentlalo.com.",
    "bye": "Goodbye! Have a great day!"
}

def save_chat(user, bot):
    with open("chat_history.txt", "a") as file:
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        file.write(f"[{timestamp}] You: {user}\n")
        file.write(f"[{timestamp}] Bot: {bot}\n")


while True:
    user_input = input("You: ").lower()
    
    if user_input == "exit":
        bot_reply = "Thank you! Chat again soon."
        print("🤖 Agent Lalo Bot:", bot_reply)
        save_chat(user_input, bot_reply)
        break

    # If user input is known
    if user_input in faq:
        bot_reply = faq[user_input]
    else:
        print("🤖 I don't know the answer. Would you like to teach me?")
        teach = input("Type 'yes' to teach or 'no' to skip: ").lower()

        if teach == "yes":
            new_answer = input("Please type the answer I should remember: ")
            faq[user_input] = new_answer
            bot_reply = "Thanks! I’ve learned something new!"
        else:
            bot_reply = "Okay! Feel free to ask something else."

    print("🤖 Agent Lalo Bot:", bot_reply)
    save_chat(user_input, bot_reply)
with open("chat_history.txt", "a") as file:
    file.write("Testing if this file creates correctly.\n")