from email.mime import text
import tkinter as tk
from tkinter import messagebox


# Funktion für noch nicht entwickelte Funktionen
def funktion_kommt():
    messagebox.showinfo(
        "VocaLearn 2.0",
        "Diese Funktion wird als Nächstes entwickelt."
    )

# Fenster für die Vokabelverwaltung öffnen
def vokabelverwaltung_oeffnen():
    fenster = tk.Toplevel()
    fenster.title("Vokabeln verwalten")
    fenster.geometry("500x400")
    fenster.configure(bg="#1e1e2e")

    # Überschrift für die Vokabelverwaltung
    titel = tk.Label(
        fenster,
        text="📖 Vokabelverwaltung",
        font=("Arial", 20, "bold"),
        bg="#1e1e2e",
        fg="#ffffff"
    )
    titel.pack(pady=25)

    # Buttons für die Vokabelverwaltung
    buttons = [
        "➕ Vokabel hinzufügen",
        "📋 Vokabeln anzeigen",
        "🗑️ Vokabel löschen"
    ]

    for text in buttons:
        button = tk.Button(
            fenster,
            text=text,
            font=("Arial", 12),
            width=25,
            height=2,
            bg="#45475a",
            fg="#ffffff",
            cursor="hand2",
            command=funktion_kommt
        )

        button.pack(pady=10)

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

        elif text == "📖 Vokabeln verwalten":
            befehl = vokabelverwaltung_oeffnen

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