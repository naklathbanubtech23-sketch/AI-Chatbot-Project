import tkinter as tk
from tkinter import scrolledtext
from datetime import datetime

def get_reply(msg):
    msg = msg.lower()

    if "hello" in msg or "hi" in msg:
        return "👋 Hello! Welcome to Smart AI Chatbot."

    elif "how are you" in msg:
        return "😊 I am doing great. Thanks for asking!"

    elif "your name" in msg:
        return "🤖 My name is Smart AI Chatbot."

    elif "time" in msg:
        return "⏰ Current Time: " + datetime.now().strftime("%H:%M:%S")

    elif "date" in msg:
        return "📅 Today's Date: " + datetime.now().strftime("%d-%m-%Y")

    elif "college" in msg:
        return "🎓 I am an AI Assistant created using Python."

    elif "course" in msg:
        return "💻 This project is developed using Python and Tkinter."

    elif "joke" in msg:
        return "😂 Why do programmers hate nature? Because it has too many bugs!"

    elif "thank you" in msg:
        return "😊 You're welcome!"

    elif "help" in msg:
        return """
Available Commands:

• Hello
• How are you
• Your name
• Time
• Date
• College
• Course
• Joke
• Thank you
• Bye
"""

    elif "bye" in msg:
        return "👋 Goodbye! Have a wonderful day."

    else:
        return "❌ Sorry, I didn't understand that. Type 'Help'."

def send_message():
    user_message = entry.get()

    if user_message.strip() == "":
        return

    chat_area.insert(tk.END, f"You: {user_message}\n")

    bot_reply = get_reply(user_message)

    chat_area.insert(tk.END, f"Bot: {bot_reply}\n\n")

    entry.delete(0, tk.END)

    chat_area.see(tk.END)

def clear_chat():
    chat_area.delete("1.0", tk.END)

root = tk.Tk()
root.title("Smart AI Chatbot")
root.geometry("850x650")
root.configure(bg="#2C3E50")

title = tk.Label(
    root,
    text="🤖 SMART AI CHATBOT",
    font=("Arial", 20, "bold"),
    bg="#2C3E50",
    fg="white"
)
title.pack(pady=10)

chat_area = scrolledtext.ScrolledText(
    root,
    wrap=tk.WORD,
    width=90,
    height=25,
    font=("Arial", 11)
)
chat_area.pack(padx=10, pady=10)

chat_area.insert(
    tk.END,
    "🤖 Welcome to Smart AI Chatbot!\n"
    "Type 'Help' to see available commands.\n\n"
)

entry = tk.Entry(
    root,
    font=("Arial", 12),
    width=60
)
entry.pack(pady=10)

entry.focus()

button_frame = tk.Frame(root, bg="#2C3E50")
button_frame.pack()

send_btn = tk.Button(
    button_frame,
    text="Send",
    font=("Arial", 12, "bold"),
    width=12,
    command=send_message
)
send_btn.grid(row=0, column=0, padx=10)

clear_btn = tk.Button(
    button_frame,
    text="Clear Chat",
    font=("Arial", 12, "bold"),
    width=12,
    command=clear_chat
)
clear_btn.grid(row=0, column=1, padx=10)

entry.bind("<Return>", lambda event: send_message())

root.mainloop()