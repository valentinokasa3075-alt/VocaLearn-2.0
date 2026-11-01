from email.mime import text
import tkinter as tk
from tkinter import messagebox, ttk
from datenbank import lade_vokabeln, speichere_vokabeln


# Funktion für noch nicht entwickelte Funktionen
def funktion_kommt():
    messagebox.showinfo(
        "VocaLearn 2.0",
        "Diese Funktion wird als Nächstes entwickelt."
    )

def vokabel_hinzufuegen():
    # Neues Fenster erstellen
    fenster = tk.Toplevel()
    fenster.title("Vokabel hinzufügen")
    fenster.geometry("450x550")
    fenster.configure(bg="#1e1e2e")

    # Überschrift
    titel = tk.Label(
        fenster,
        text="➕ Neue Vokabel hinzufügen",
        font=("Arial", 16, "bold"),
        fg="white",
        bg="#1e1e2e"
    )
    titel.pack(pady=20)

    # Eingabefeld für die Vokabel
    vokabel_label = tk.Label(
        fenster,
        text="Neue Vokabel:",
        font=("Arial", 12),
        fg="white",
        bg="#1e1e2e"
    )
    vokabel_label.pack(pady=(10, 5))

    vokabel_eingabe = tk.Entry(
        fenster,
        font=("Arial", 12),
        width=30
    )
    vokabel_eingabe.pack(pady=5)

    #Eingabefeld für die Übersetzung
    uebersetzung_label = tk.Label(
        fenster,
        text="Übersetzung:",
        font=("Arial", 12),
        fg="white",
        bg="#1e1e2e"
    )
    uebersetzung_label.pack(pady=(10, 5))

    uebersetzung_eingabe = tk.Entry(
    fenster,
        font=("Arial", 12),
        width=30
    )
    uebersetzung_eingabe.pack(pady=5)

        # Kategorie auswählen
    kategorie_label = tk.Label(
        fenster,
        text="Kategorie:",
        font=("Arial", 12),
        fg="white",
        bg="#1e1e2e"
    )
    kategorie_label.pack(pady=(10, 5))

    # Variable für die ausgewählte Kategorie
    kategorie_auswahl = tk.StringVar(value="Englisch")

    # Dropdown-Menü erstellen
    kategorie_dropdown = tk.OptionMenu(
        fenster,
        kategorie_auswahl,
        "Englisch",
        "Französisch"
    )
    kategorie_dropdown.config(
        font=("Arial", 12),
        width=25,
        bg="#45475a",
        fg="white",
        activebackground="#585b70",
        activeforeground="white",
        highlightthickness=0
    )
    kategorie_dropdown.pack(pady=5)

        # Niveau auswählen
    niveau_label = tk.Label(
        fenster,
        text="Niveau:",
        font=("Arial", 12),
        fg="white",
        bg="#1e1e2e"
    )
    niveau_label.pack(pady=(10, 5))

    # Variable für das ausgewählte Niveau
    niveau_auswahl = tk.StringVar(value="B1")

    # Dropdown-Menü erstellen
    niveau_dropdown = tk.OptionMenu(
        fenster,
        niveau_auswahl,
        "B1",
        "B2"
    )
    niveau_dropdown.config(
        font=("Arial", 12),
        width=25,
        bg="#45475a",
        fg="white",
        activebackground="#585b70",
        activeforeground="white",
        highlightthickness=0
    )
    niveau_dropdown.pack(pady=5)

    # Neue Vokabel speichern
    def neue_vokabel_speichern():

        # Eingaben auslesen
        vokabel = vokabel_eingabe.get().strip()
        uebersetzung = uebersetzung_eingabe.get().strip()
        kategorie = kategorie_auswahl.get()
        niveau = niveau_auswahl.get()

        # Prüfen, ob beide Felder ausgefüllt sind
        if not vokabel or not uebersetzung:
            messagebox.showwarning(
                "Fehlende Eingabe",
                "Bitte Vokabel und Übersetzung eingeben."
            )
            return

        # Bestehende Vokabeln laden
        vokabeln = lade_vokabeln()

        # Neue Vokabel erstellen
        neue_vokabel = {
            "frage": vokabel,
            "antwort": uebersetzung,
            "kategorie": kategorie,
            "niveau": niveau
        }

        # Zur Liste hinzufügen
        vokabeln.append(neue_vokabel)

        # In der JSON-Datei speichern
        speichere_vokabeln(vokabeln)

        # Erfolgsmeldung
        messagebox.showinfo(
            "Erfolgreich",
            "Die Vokabel wurde gespeichert!"
        )

        # Eingabefelder leeren
        vokabel_eingabe.delete(0, tk.END)
        uebersetzung_eingabe.delete(0, tk.END)

    # Button zum Speichern der Vokabel
    speichern_button = tk.Button(
        fenster,
        text="💾 Vokabel speichern",
        font=("Arial", 12),
        width=25,
        height=2,
        bg="#45475a",
        fg="white",
        cursor="hand2",
        command=neue_vokabel_speichern
    )
    speichern_button.pack(pady=20)

# Fenster zum Anzeigen der Vokabeln
def vokabeln_anzeigen():

    # Neues Fenster erstellen
    fenster = tk.Toplevel()
    fenster.title("Vokabeln anzeigen")
    fenster.geometry("600x500")
    fenster.configure(bg="#1e1e2e")

    # Überschrift
    titel = tk.Label(
        fenster,
        text="📋 Gespeicherte Vokabeln",
        font=("Arial", 20, "bold"),
        fg="white",
        bg="#1e1e2e"
    )
    titel.pack(pady=25)

    # Gespeicherte Vokabeln aus der JSON-Datei laden
    vokabeln = lade_vokabeln()

    # Anzahl der gespeicherten Vokabeln anzeigen
    anzahl_label = tk.Label(
        fenster,
        text=f"Gespeicherte Vokabeln: {len(vokabeln)}",
        font=("Arial", 12),
        fg="white",
        bg="#1e1e2e"
    )
    anzahl_label.pack(pady=10)

    # Tabelle für gespeicherte Vokabeln erstellen
    tabelle = ttk.Treeview(
        fenster,
        columns=("Nr.", "Vokabel", "Übersetzung", "Kategorie", "Niveau"),
        show="headings"
    )

    #Spaltenüberschriften festlegen
    tabelle.heading("Nr.", text="Nr.")
    tabelle.heading("Vokabel", text="Vokabel")
    tabelle.heading("Übersetzung", text="Übersetzung")
    tabelle.heading("Kategorie", text="Kategorie")
    tabelle.heading("Niveau", text="Niveau")

    # Spaltenbreiten 
    tabelle.column("Nr.", width=40, anchor="center", stretch=False)
    tabelle.column("Vokabel", width=140)
    tabelle.column("Übersetzung", width=140)
    tabelle.column("Kategorie", width=120)
    tabelle.column("Niveau", width=80)

    # Scrollbar für die Tabelle erstellen
    scrollbar = ttk.Scrollbar(
        fenster,
        orient="vertical",
        command=tabelle.yview
    )

    # Scrollbar mit der Tabelle verbinden
    tabelle.configure(yscrollcommand=scrollbar.set)

    # Tabelle und Scrollbar anzeigen
    scrollbar.pack(side="right", fill="y", pady=10)

    tabelle.pack(
        side="left",
        padx=(20, 0),
        pady=10,
        fill="both",
        expand=True
    )
    

    # Gespeicherte Vokabeln in die Tabelle einfügen
    for nummer, vokabel in enumerate(vokabeln, start=1):
        tabelle.insert(
            "",
            tk.END,
            values=(
                nummer,
                vokabel["frage"],
                vokabel["antwort"],
                vokabel["kategorie"],
                vokabel["niveau"]
            )
        )

# Fenster zum Löschen von Vokabeln
def vokabel_loeschen():

    # Neues Fenster erstellen
    fenster = tk.Toplevel()
    fenster.title("Vokabel löschen")
    fenster.geometry("600x500")
    fenster.configure(bg="#1e1e2e")

    # Überschrift
    titel = tk.Label(
        fenster,
        text="🗑️ Vokabel löschen",
        font=("Arial", 20, "bold"),
        fg="white",
        bg="#1e1e2e"
    )
    titel.pack(pady=25)

    # Gespeicherte Vokabeln laden
    vokabeln = lade_vokabeln()

    # Anzahl der Vokabeln anzeigen
    anzahl_label = tk.Label(
        fenster,
        text=f"Gespeicherte Vokabeln: {len(vokabeln)}",
        font=("Arial", 12),
        fg="white",
        bg="#1e1e2e"
    )
    anzahl_label.pack(pady=10)

        # Bereich für den Löschbutton
    button_bereich = tk.Frame(
        fenster,
        bg="#1e1e2e"
    )
    button_bereich.pack(side="bottom", fill="x", pady=10)

        # Sicherheitsabfrage vor dem Löschen
    def ausgewaehlte_vokabel_loeschen():

        # Prüfen, ob eine Vokabel ausgewählt wurde
        auswahl = tabelle.selection()

        if not auswahl:
            messagebox.showwarning(
                "Keine Auswahl",
                "Bitte wähle zuerst eine Vokabel aus."
            )
            return

        # Informationen der ausgewählten Vokabel auslesen
        werte = tabelle.item(auswahl[0], "values")

        nummer = int(werte[0])
        vokabel = werte[1]
        uebersetzung = werte[2]

        # Sicherheitsabfrage anzeigen
        bestaetigung = messagebox.askyesno(
            "Vokabel löschen",
            f"Möchtest du die Vokabel Nr. {nummer}\n"
            f"{vokabel} → {uebersetzung}\n"
            "wirklich löschen?"
        )

        if bestaetigung:

            # Ausgewählte Vokabel aus der Liste entfernen
            del vokabeln[nummer - 1]

            # Aktualisierte Liste speichern
            speichere_vokabeln(vokabeln)

            # Ausgewählte Zeile aus der Tabelle entfernen
            tabelle.delete(auswahl[0])

            # Nummerierung aktualisieren
            for nummer, eintrag in enumerate(tabelle.get_children(), start=1):
                tabelle.set(eintrag, "Nr.", nummer)

            # Anzahl der Vokabeln aktualisieren
            anzahl_label.config(
                text=f"Gespeicherte Vokabeln: {len(vokabeln)}"
            )

            # Erfolgsmeldung anzeigen
            messagebox.showinfo(
                "Erfolgreich",
                "Die Vokabel wurde gelöscht!"
            )

    # Löschbutton erstellen
    loeschen_button = tk.Button(
        button_bereich,
        text="🗑️ Ausgewählte Vokabel löschen",
        font=("Arial", 12),
        width=28,
        height=2,
        bg="#45475a",
        fg="white",
        cursor="hand2",
        command=ausgewaehlte_vokabel_loeschen
    )
    loeschen_button.pack()

    # Tabelle zum Auswählen einer Vokabel
    tabelle = ttk.Treeview(
        fenster,
        columns=("Nr.", "Vokabel", "Übersetzung", "Kategorie", "Niveau"),
        show="headings",
        selectmode="browse"
    )

    # Spaltenüberschriften
    tabelle.heading("Nr.", text="Nr.")
    tabelle.heading("Vokabel", text="Vokabel")
    tabelle.heading("Übersetzung", text="Übersetzung")
    tabelle.heading("Kategorie", text="Kategorie")
    tabelle.heading("Niveau", text="Niveau")

    # Spaltenbreiten
    tabelle.column("Nr.", width=40, anchor="center", stretch=False)
    tabelle.column("Vokabel", width=140)
    tabelle.column("Übersetzung", width=140)
    tabelle.column("Kategorie", width=120)
    tabelle.column("Niveau", width=80)

    # Scrollbar für die Tabelle erstellen
    scrollbar = ttk.Scrollbar(
        fenster,
        orient="vertical",
        command=tabelle.yview
    )

    # Scrollbar mit der Tabelle verbinden
    tabelle.configure(yscrollcommand=scrollbar.set)

    # Tabelle und Scrollbar anzeigen
    scrollbar.pack(side="right", fill="y", pady=10)

    tabelle.pack(
        side="left",
        padx=(20, 0),
        pady=10,
        fill="both",
        expand=True
    )

    # Gespeicherte Vokabeln in die Tabelle einfügen
    for nummer, vokabel in enumerate(vokabeln, start=1):
        tabelle.insert(
            "",
            tk.END,
            values=(
                nummer,
                vokabel["frage"],
                vokabel["antwort"],
                vokabel["kategorie"],
                vokabel["niveau"]
            )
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

        if text == "➕ Vokabel hinzufügen":
            befehl = vokabel_hinzufuegen

        elif text == "📋 Vokabeln anzeigen":
            befehl = vokabeln_anzeigen

        elif text == "🗑️ Vokabel löschen":
            befehl = vokabel_loeschen

        else:
            befehl = funktion_kommt

        button = tk.Button(
            fenster,
            text=text,
            font=("Arial", 12),
            width=25,
            height=2,
            bg="#45475a",
            fg="#ffffff",
            cursor="hand2",
            command=befehl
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