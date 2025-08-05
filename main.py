import customtkinter as ctk
from tkinter import Menu
import threading
import yt_dlp
import re

# Setup
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("YT Video Downloader")
app.geometry("600x250")
app.minsize(600, 250)
app.maxsize(600, 250)

ytlink = ""

#cleaning url 
def clean_youtube_url(link: str) -> str:
    link = link.strip().split('?')[0]
    if "youtube.com/shorts/" in link:
        vid_id = link.split("shorts/")[1]
        return f"https://www.youtube.com/watch?v={vid_id}"
    elif "youtu.be/" in link:
        vid_id = link.split("youtu.be/")[1]
        return f"https://www.youtube.com/watch?v={vid_id}"
    return link

#right click maneu for copy and past
def show_context_menu(event):
    context_menu = Menu(app, tearoff=0)
    context_menu.add_command(label="Copy", command=lambda: app.clipboard_append(link_entry.get()))
    context_menu.add_command(label="Paste", command=lambda: link_entry.insert("insert", app.clipboard_get()))
    context_menu.post(event.x_root, event.y_root)

# download progresss-
def download_video(link):
    def progress_hook(d):
        if d['status'] == 'downloading':
            percent = d['_percent_str'].strip()
            status_label.configure(text=f"Downloading... {percent}", text_color="orange")
        elif d['status'] == 'finished':
            status_label.configure(text=" Video downloaded", text_color="green")

    try:
        ydl_opts = {
            'progress_hooks': [progress_hook],
            'outtmpl': '%(title)s.%(ext)s',
            'quiet': True,
            'no_warnings': True,
        }
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([link])
    except Exception as e:
        print("Error:", e)
        status_label.configure(text=" Download failed", text_color="red")

# Download triggrer
def on_search(event=None):
    global ytlink
    raw_input = link_entry.get().strip()
    ytlink = clean_youtube_url(raw_input)
    status_label.configure(text="Starting download...", text_color="yellow")
    threading.Thread(target=download_video, args=(ytlink,), daemon=True).start()

# GUI layout 
title_label = ctk.CTkLabel(
    app, text="YT Video Downloader",
    font=("Segoe UI", 24, "bold"), text_color="#00BFFF"
)
title_label.pack(pady=20)

input_frame = ctk.CTkFrame(app, fg_color="transparent")
input_frame.pack(pady=5, padx=20, fill="x")

search_button = ctk.CTkButton(
    input_frame, text="🔍", # use any of emojy for search button or download button
    width=40, height=40,
    font=("Segoe UI", 16),
    command=on_search
)
search_button.pack(side="left", padx=(0, 10))

link_entry = ctk.CTkEntry(
    input_frame,
    width=500, height=40,
    placeholder_text="Enter the YouTube video link",
    font=("Segoe UI", 14)
)
link_entry.pack(side="left", fill="x", expand=True)
link_entry.bind("<Return>", on_search)
link_entry.bind("<Button-3>", show_context_menu)  # Right-click menu

status_label = ctk.CTkLabel(app, text="", font=("Segoe UI", 14))
status_label.pack(pady=10)

footer_label = ctk.CTkLabel(
    app,
    text="Made by Saim",
    font=("Segoe UI", 12),
    text_color="#888888",
    anchor="w"
)
footer_label.place(x=10, rely=1.0, anchor="sw")

app.mainloop()


