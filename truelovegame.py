import tkinter as tk
from tkinter import ttk, messagebox
import json
from datetime import datetime

class DatingApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Dating App")
        self.root.geometry("600x400")
        
        # Create tabs
        self.tab_control = ttk.Notebook(root)
        self.profile_tab = ttk.Frame(self.tab_control)
        self.match_tab = ttk.Frame(self.tab_control)
        self.messages_tab = ttk.Frame(self.tab_control)
        
        self.tab_control.add(self.profile_tab, text='Profile')
        self.tab_control.add(self.match_tab, text='Match')
        self.tab_control.add(self.messages_tab, text='Messages')
        self.tab_control.pack(expand=1, fill="both")
        
        self.setup_profile_tab()
        self.setup_match_tab()
        self.setup_messages_tab()

    def setup_profile_tab(self):
        # Profile creation form
        ttk.Label(self.profile_tab, text="Create Your Profile", font=("Arial", 16)).pack(pady=10)
        
        form_frame = ttk.Frame(self.profile_tab)
        form_frame.pack(pady=10)
        
        labels = ["Name:", "Age:", "Interests:", "About Me:"]
        self.profile_entries = {}
        
        for label in labels:
            ttk.Label(form_frame, text=label).pack()
            entry = ttk.Entry(form_frame, width=40)
            entry.pack(pady=5)
            self.profile_entries[label] = entry
            
        ttk.Button(form_frame, text="Save Profile", 
                   command=self.save_profile).pack(pady=10)

    def setup_match_tab(self):
        ttk.Label(self.match_tab, text="Find Matches", 
                 font=("Arial", 16)).pack(pady=10)
        
        # Sample matches (in a real app, this would come from a database)
        matches = [
            "Sarah, 25 - Loves art and hiking",
            "Emma, 28 - Tech enthusiast",
            "Lisa, 24 - Travel lover"
        ]
        
        for match in matches:
            frame = ttk.Frame(self.match_tab)
            frame.pack(fill="x", padx=10, pady=5)
            ttk.Label(frame, text=match).pack(side="left")
            ttk.Button(frame, text="Like", 
                      command=lambda m=match: self.like_profile(m)).pack(side="right")

    def setup_messages_tab(self):
        ttk.Label(self.messages_tab, text="Messages", 
                 font=("Arial", 16)).pack(pady=10)
        
        self.message_area = tk.Text(self.messages_tab, height=10, width=50)
        self.message_area.pack(pady=10)
        self.message_area.config(state='disabled')
        
        message_frame = ttk.Frame(self.messages_tab)
        message_frame.pack(fill="x", padx=10)
        
        self.message_entry = ttk.Entry(message_frame, width=40)
        self.message_entry.pack(side="left", padx=5)
        
        ttk.Button(message_frame, text="Send", 
                  command=self.send_message).pack(side="left")

    def save_profile(self):
        profile_data = {key: entry.get() for key, entry in self.profile_entries.items()}
        messagebox.showinfo("Success", "Profile saved successfully!")

    def like_profile(self, match):
        messagebox.showinfo("Match!", f"You liked {match.split(',')[0]}!")

    def send_message(self):
        message = self.message_entry.get()
        if message:
            self.message_area.config(state='normal')
            self.message_area.insert('end', f"You: {message}\n")
            self.message_area.config(state='disabled')
            self.message_entry.delete(0, 'end')

if __name__ == "__main__":
    root = tk.Tk()
    app = DatingApp(root)
    root.mainloop()





