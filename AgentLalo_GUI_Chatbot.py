import tkinter as tk
from tkinter import scrolledtext

# Chatbot response logic
faq = {
    "hello": "Hello! How can I help you today?",
    "price": "Our chatbot service starts at ₹499/month.",
    "features": "We offer auto-reply, lead capture, and analytics.",
    "demo": "You can request a demo at agentlalo.com!",
    "contact": "You can contact us at support@agentlalo.com.",
    "bye": "Goodbye! Have a great day!",
    "jamil": "yeah he is a student",
     "wasim" : "student"
}

def get_response(user_input):
    return faq.get(user_input.lower(), "Sorry, I didn't understand that.")

# Function to send message and get bot reply
def send_message():
    user_msg = entry_box.get()
    if user_msg.strip() == "":
        return
    chat_area.config(state=tk.NORMAL)
    chat_area.insert(tk.END, "🧠 You: " + user_msg + "\n", "user")
    bot_reply = get_response(user_msg)
    chat_area.insert(tk.END, "🤖 Agent Lalo: " + bot_reply + "\n\n", "bot")
    chat_area.config(state=tk.DISABLED)
    chat_area.yview(tk.END)
    entry_box.delete(0, tk.END)

# Create main window
root = tk.Tk()
root.title("Agent Lalo - AI Chatbot")
root.geometry("500x600")
root.resizable(False, False)
root.configure(bg="#d79f9f")

# Chat display area with scrollbar
chat_area = scrolledtext.ScrolledText(root, wrap=tk.WORD, font=("Segoe UI", 11), bg="white", fg="#222")
chat_area.tag_config("user", foreground="#004aad", font=("Segoe UI", 11, "bold"))
chat_area.tag_config("bot", foreground="#16a34a", font=("Segoe UI", 11))
chat_area.config(state=tk.DISABLED)
chat_area.place(x=20, y=20, width=460, height=460)

# Entry box and send button
entry_box = tk.Entry(root, font=("Segoe UI", 12), width=32, bd=1, relief=tk.FLAT)
entry_box.place(x=20, y=500, height=35)
send_button = tk.Button(root, text="Send", font=("Segoe UI", 11, "bold"), bg="#004aad", fg="white", command=send_message)
send_button.place(x=370, y=500, width=110, height=35)

root.mainloop()
