import tkinter as tk
from tkinter import messagebox

# Hauptfenster erstellen
fenster = tk.Tk()
fenster.title("VocaLearn 2.0")
fenster.geometry("600x450")
fenster.configure(bg="#1e1e2e")

# Titel
titel = tk.Label(
    fenster,
    text="📚 VocaLearn 2.0",
    font=("Arial", 26, "bold"),
    bg="#1e1e2e",
    fg="white"
)
titel.pack(pady=30)

# Begrüssung
begruessung = tk.Label(
    fenster,
    text="Willkommen bei VocaLearn!",
    font=("Arial", 15),
    bg="#1e1e2e",
    fg="white"
)
begruessung.pack(pady=10)

# Funktion für Buttons
def funktion_kommt():
    messagebox.showinfo(
        "VocaLearn",
        "Diese Funktion wird als Nächstes entwickelt."
    )

# Buttons erstellen
buttons = [
    "📖 Vokabeln verwalten",
    "🎯 Lernen starten",
    "📊 Lernstatistiken",
    "❌ Beenden"
]

for text in buttons:

    if text == "❌ Beenden":
        befehl = fenster.destroy
    else:
        befehl = funktion_kommt

    button = tk.Button(
        fenster,
        text=text,
        font=("Arial", 13),
        width=25,
        height=2,
        bg="#45475a",
        fg="white",
        command=befehl
    )

    button.pack(pady=8)

# Programm starten
fenster.mainloop()