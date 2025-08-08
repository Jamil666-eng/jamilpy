import google.generativeai as genai
import tkinter as tk
from tkinter import scrolledtext

# 🔑 Paste your Gemini API key here
genai.configure(api_key="AIzaSyCMLCDFeXrI3gGRodqA6woWutCoTKm7Jf0")
model = genai.GenerativeModel('gemini-2.0-flash')

# Function to get Gemini response
def get_gemini_reply(prompt):
    try:
        response = model.generate_content(prompt)
        return response.text.strip()
    except Exception as e:
        return f"Error: {str(e)}"

# Function to send and display messages
def send_message():
    user_msg = entry_box.get()
    if not user_msg.strip():
        return
    chat_display.config(state=tk.NORMAL)
    chat_display.insert(tk.END, f"\n🧠 You: {user_msg}", "user")
    entry_box.delete(0, tk.END)
    chat_display.yview(tk.END)

    bot_reply = get_gemini_reply(user_msg)
    chat_display.insert(tk.END, f"\n🤖 Gemini: {bot_reply}\n", "bot")
    chat_display.config(state=tk.DISABLED)
    chat_display.yview(tk.END)

# Setup GUI window
root = tk.Tk()
root.title("Agent Lalo - Gemini Chatbot")
root.geometry("600x600")
root.configure(bg="#2ADF12")

# Chat display
chat_display = scrolledtext.ScrolledText(root, wrap=tk.WORD, font=("Segoe UI", 12), bg="white", fg="#2ADF12")
chat_display.tag_config("user", foreground="#482494", font=("Segoe UI", 12, "bold"))
chat_display.tag_config("bot", foreground="#1695a3", font=("Segoe UI", 12))
chat_display.config(state=tk.DISABLED)
chat_display.place(x=20, y=20, width=560, height=480)

# Entry and send button
entry_box = tk.Entry(root, font=("Segoe UI", 12), bd=1, relief=tk.FLAT)
entry_box.place(x=20, y=520, width=440, height=40)
send_btn = tk.Button(root, text="Send", font=("Segoe UI", 12, "bold"), bg="#004aad", fg="white", command=send_message)
send_btn.place(x=480, y=520, width=100, height=40)

root.mainloop()

