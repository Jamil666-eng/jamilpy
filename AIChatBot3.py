import tkinter as tk

# Predefined responses
faq = {
    "hello": "Hello! How can I help you today?",
    "price": "Our chatbot service starts at ₹499/month.",
    "features": "We offer auto-reply, lead capture, and analytics.",
    "demo": "You can request a demo at agentlalo.com!",
    "contact": "You can contact us at support@agentlalo.com.",
    "bye": "Goodbye! Have a great day!"
}

# Chatbot reply logic
def get_reply(user_input):
    return faq.get(user_input.lower(), "Sorry, I didn't understand that. Try 'price', 'demo', or 'features'.")

# Send button function
def send():
    user_msg = entry.get()
    if user_msg:
        chat_window.config(state=tk.NORMAL)
        chat_window.insert(tk.END, "You: " + user_msg + "\n", "user")
        bot_reply = get_reply(user_msg)
        chat_window.insert(tk.END, "Bot: " + bot_reply + "\n\n", "bot")
        chat_window.config(state=tk.DISABLED)
        entry.delete(0, tk.END)

# GUI Window
root = tk.Tk()
root.title("Agent Lalo - AI Chatbot")
root.geometry("400x500")
root.resizable(False, False)

# Chat display
chat_window = tk.Text(root, bg="#84b993", fg="black", font=("Arial", 12))
chat_window.tag_config("user", foreground="red")
chat_window.tag_config("bot", foreground="green")
chat_window.config(state=tk.DISABLED)
chat_window.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

# Entry + Send
entry_frame = tk.Frame(root)
entry_frame.pack(pady=5)
entry = tk.Entry(entry_frame, font=("Arial", 12), width=25)
entry.pack(side=tk.LEFT, padx=5)
send_button = tk.Button(entry_frame, text="Send", font=("Arial", 12), command=send)
send_button.pack(side=tk.RIGHT)

# Run the GUI
root.mainloop()
