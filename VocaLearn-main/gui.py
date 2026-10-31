import tkinter as tk
from tkinter import messagebox


# Funktion für noch nicht entwickelte Funktionen
def funktion_kommt():
    messagebox.showinfo(
        "VocaLearn 2.0",
        "Diese Funktion wird als Nächstes entwickelt."
    )


# Grafische Benutzeroberfläche starten
def starte_gui():

    # Hauptfenster erstellen
    fenster = tk.Tk()
    fenster.title("VocaLearn 2.0")
    fenster.geometry("600x450")
    fenster.configure(bg="#1e1e2e")
    fenster.resizable(False, False)

    # Titel
    titel = tk.Label(
        fenster,
        text="📚 VocaLearn 2.0",
        font=("Arial", 26, "bold"),
        bg="#1e1e2e",
        fg="#ffffff"
    )
    titel.pack(pady=30)

    # Begrüssung
    begruessung = tk.Label(
        fenster,
        text="Willkommen bei VocaLearn!",
        font=("Arial", 15),
        bg="#1e1e2e",
        fg="#ffffff"
    )
    begruessung.pack(pady=10)

    # Buttons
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

        button = tk.Label(
            fenster,
            text=text,
            font=("Arial", 13),
            width=25,
            height=2,
            bg="#45475a",
            fg="#ffffff",
            cursor="hand2"
        )

        # Beim Anklicken die zugehörige Funktion ausführen
        button.bind("<Button-1>", lambda event, funktion=befehl: funktion())

        button.pack(pady=8)

    # Fenster anzeigen
    fenster.mainloop()


# Automatischer Start beim Ausführen der Datei
if __name__ == "__main__":
    starte_gui()