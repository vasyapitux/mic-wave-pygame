from customtkinter import *
from PIL import Image
import socket
import threading
import winsound
from queue import Queue

set_appearance_mode("dark")

client = socket.socket()
messages = Queue()
name = ""

win = CTk()
win.geometry("300x250")
win.title("Авторизація")

def receive():
    try:
        for message in client.makefile("rb"):
            messages.put(message.decode().strip())
    except OSError:
        pass
    photo = Image.open(path) 
    photo = photo.convert(RGB)
    photo.thumbnail((800,800))

    buffer = io.BytesID()
    photo.save(buffer,format='JPEG')

    data = base64.b64encode(bufrer.getvalue()).decode
def send():
    text = message_entry.get()

    if text.strip():
        message = name + ": " + text
        client.sendall((message + "\n").encode())
        message_entry.delete(0, END)


def update_chat():
    while not messages.empty():
        text = messages.get()

        if text.startswith(name + ": "):
            color = "#2563a5"
            side = "e"
        else:
            color = "#404040"
            side = "w"
            winsound.MessageBeep()

        label = CTkLabel(chat_field,text=text,fg_color=color,corner_radius=10,padx=10,pady=5,wraplength=300)

        label.pack(anchor=side, pady=5, padx=5)

    win.after(100, update_chat)


def login():
    global name, chat_field, message_entry

    name = name_entry.get().strip()

    if not name:
        error_label.configure(text="Введіть ім'я!")
        return

    try:
        client.connect(("192.168.1.109", 5555))
    except OSError:
        error_label.configure(text="Сервер недоступний!")
        return

    login_frame.destroy()

    win.geometry("500x400")
    win.title("School Chat")

    title = CTkLabel(win,text="Вітаємо, " + name + "!",font=("Arial", 20))
    title.pack(pady=10)

    chat_field = CTkScrollableFrame(win)
    chat_field.pack(fill="both",expand=True,padx=10,pady=5)

    bottom = CTkFrame(win)
    bottom.pack(fill="x", padx=10, pady=10)

    message_entry = CTkEntry(bottom,placeholder_text="Введіть повідомлення...")
    message_entry.pack(side="left",fill="x",expand=True,padx=5,pady=5)

    send_button = CTkButton(bottom,text="➤",width=45,command=send)
    send_button.pack(side="right", padx=5)

    message_entry.bind("<Return>",lambda event: send())

    threading.Thread(
        target=receive,
        daemon=True
    ).start()

    update_chat()


login_frame = CTkFrame(win)
login_frame.pack(fill="both", expand=True, padx=10, pady=10)

title = CTkLabel(login_frame,text="Авторизація",font=("Arial", 25))
title.pack(pady=20)

name_entry = CTkEntry(login_frame,placeholder_text="Введіть своє ім'я")
name_entry.pack(pady=5)

login_button = CTkButton(login_frame,text="Увійти",command=login)
login_button.pack(pady=10)

error_label = CTkLabel(login_frame,text="",text_color="red")
error_label.pack()

win.mainloop()
