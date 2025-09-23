import re
import nltk
import datetime
import webbrowser as wb
import tkinter as tk
from tkinter import messagebox, Canvas, Frame, Scrollbar
from PIL import Image, ImageTk

nltk.download('punkt')
from nltk.tokenize import word_tokenize

def preprocess_input(user_input):
    user_input = user_input.lower()
    tokens = word_tokenize(user_input)
    return tokens, user_input

def generate_response(user_input):
    tokens, raw_text = preprocess_input(user_input)

    if re.search(r"\b(hii|hiii|hiiii|hello|hey|namaste)\b", raw_text):
        return "Hello! How can I assist you today?"

    elif re.search(r"\b(time|what's the time|current time)\b", raw_text):
        return f"The current time is {datetime.datetime.now().strftime('%H:%M')}."

    elif re.search(r"\b(date|today's date|what day)\b", raw_text):
        return f"Today's date is {datetime.datetime.now().strftime('%d-%m-%Y')}."

    elif re.search(r"\b(who are you|your name|what is your name)\b", raw_text):
        return "I'm a  chatbot assistant!"

    elif any(word in tokens for word in ["weather", "temperature", "rain", "sunny"]):
        return "I'm not connected to weather APIs yet, but it looks like a great day!"

    elif any(word in tokens for word in ["thanks", "thank", "thankyou","thanku"]):
        return "You're welcome!"

    elif any(word in tokens for word in ["bye", "goodbye", "see you", "time to sleep"]):
        return "Goodbye! Talk to you later."

    elif "open youtube" in raw_text:
        wb.open("https://www.youtube.com")
        return "Opening YouTube..."

    else:
        return "I'm sorry, I didn't understand that...."

def load_history():
    try:
        with open("chat_history.txt", "r", encoding="utf-8") as file:
            return file.readlines()
    except FileNotFoundError:
        return []

def save_message(message, sender):
    timestamp = datetime.datetime.now().strftime('%H:%M')
    with open("chat_history.txt", "a", encoding="utf-8") as file:
        file.write(f"{sender}|{timestamp}|{message}\n")

def clear_chat():
    confirm = messagebox.askyesno("Clear Chat", "can i clear the chat history?")
    if confirm:
        for widget in chat_frame.winfo_children():
            widget.destroy()
        open("chat_history.txt", "w").close()
        bot_greeting()

def add_message(msg, sender, timestamp=None):
    if not timestamp:
        timestamp = datetime.datetime.now().strftime('%H:%M')

    bg_color = "#2a2d31" if sender == "bot" else "#3a3f44"
    fg_color = "#e0e0e0"
    avatar_img = b_avatar if sender == "bot" else u_avatar

    outer = tk.Frame(chat_frame, bg=chat_frame["bg"])
    outer.pack(fill="x", padx=10, pady=5)

    if sender == "bot":
        bubble_frame = tk.Frame(outer, bg=chat_frame["bg"])
        bubble_frame.grid(column=0, row=0, sticky="w")

        avatar = tk.Label(bubble_frame, image=avatar_img, bg=chat_frame["bg"])
        avatar.grid(row=0, column=0, sticky="w")

        text_label = tk.Label(
            bubble_frame,
            text=f"{msg}\n🕒 {timestamp}",
            font=("Calibri", 12),
            bg=bg_color,
            fg=fg_color,
            wraplength=450,
            justify="left",
            padx=10,
            pady=6
        )
        text_label.grid(row=0, column=1, padx=5, sticky="w")

    else:
        bubble_frame = tk.Frame(outer, bg=chat_frame["bg"])
        bubble_frame.grid(column=1, row=0, sticky="e")

        text_label = tk.Label(
            bubble_frame,
            text=f"{msg}\n🕒 {timestamp}",
            font=("Calibri", 12),
            bg=bg_color,
            fg=fg_color,
            wraplength=450,
            justify="left",
            padx=10,
            pady=6
        )
        text_label.grid(row=0, column=0, padx=5, sticky="e")

        avatar = tk.Label(bubble_frame, image=avatar_img, bg=chat_frame["bg"])
        avatar.grid(row=0, column=1, sticky="e")

    canvas.update_idletasks()
    canvas.yview_moveto(1)

def bot_greeting():
    hour = datetime.datetime.now().hour
    if 4 <= hour < 12:
        greet = "Good Morning Sir!"
    elif 12 <= hour < 16:
        greet = "Good Afternoon Sir!"
    elif 16 <= hour < 24:
        greet = "Good Evening Sir!"
    else:
        greet = "Hello Sir!"
    add_message(greet + "\nHow may I help you? (Type 'bye' to exit)", "bot")
    save_message(greet + "\nHow may I help you? (Type 'bye' to exit)", "bot")

def send_message(event=None):
    user_msg = user_entry.get().strip()
    if user_msg == "":
        return
    timestamp = datetime.datetime.now().strftime('%H:%M')
    add_message(user_msg, "user", timestamp)
    save_message(user_msg, "user")
    user_entry.delete(0, tk.END)

    bot_msg = generate_response(user_msg)
    add_message(bot_msg, "bot")
    save_message(bot_msg, "bot")

root = tk.Tk()
root.title("💬 Alpha ChatBot")
root.geometry("500x500")
root.resizable(False, False)

bg_color = "#1c1c1c"
chat_bg = "#1e1e1e"
entry_bg = "#2a2a2a"
text_fg = "white"
btn_fg = "white"
root.configure(bg=bg_color)
user_img = Image.open("user.png").resize((40, 40))
bot_img = Image.open("bot.png").resize((40, 40))
u_avatar = ImageTk.PhotoImage(user_img)
b_avatar = ImageTk.PhotoImage(bot_img)
canvas = Canvas(root, bg=chat_bg, highlightthickness=0)
chat_scrollbar = Scrollbar(root, orient="vertical", command=canvas.yview)
chat_frame = Frame(canvas, bg=chat_bg)

chat_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
canvas.create_window((0, 0), window=chat_frame, anchor="nw")
canvas.configure(yscrollcommand=chat_scrollbar.set)

canvas.pack(side="top", fill="both", expand=True, padx=(10, 0), pady=(10, 0))
chat_scrollbar.pack(side="right", fill="y")

input_frame = tk.Frame(root, bg=bg_color)
input_frame.pack(padx=10, pady=10, fill=tk.X)

user_entry = tk.Entry(input_frame, font=("Calibri", 13), bg=entry_bg, fg=text_fg, insertbackground="white")
user_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 10), ipady=6)
user_entry.bind("<Return>", send_message)

send_button = tk.Button(input_frame, text="Send", command=send_message, bg="#4CAF50", fg=btn_fg, font=("Calibri", 12, "bold"))
send_button.pack(side=tk.LEFT)

clear_button = tk.Button(input_frame, text="Clear", command=clear_chat, bg="#E53935", fg=btn_fg, font=("Calibri", 12, "bold"))
clear_button.pack(side=tk.LEFT, padx=(10, 0))

for line in load_history():
    if "|" in line:
        parts = line.strip().split("|")
        if len(parts) == 3:
            sender, timestamp, message = parts
            if sender in ["user", "bot"]:
                add_message(message.strip(), sender, timestamp)

if not load_history():
    bot_greeting()

user_entry.focus()
root.mainloop()
