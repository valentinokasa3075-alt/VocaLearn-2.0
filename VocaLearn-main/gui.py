import tkinter as tk
from tkinter import ttk
from datenbank import lade_vokabeln, speichere_vokabeln


# Eine einzige Anwendung mit mehreren Ansichten statt mehreren Fenstern.
class VocaLearnGUI:
    def __init__(self):
        self.fenster = tk.Tk()
        self.fenster.title("VocaLearn 2.0")
        self.fenster.geometry("820x570")
        self.fenster.minsize(700, 500)
        self.fenster.configure(bg="#1e1e2e")

        # In diesem Bereich werden die Seiten ausgetauscht.
        self.inhalt = tk.Frame(self.fenster, bg="#1e1e2e")
        self.inhalt.pack(fill="both", expand=True, padx=25, pady=20)

        self.hauptmenue()

    def neue_seite(self, ueberschrift, zurueck=None):
        # Vorherige Ansicht entfernen: Das Hauptfenster bleibt bestehen.
        for widget in self.inhalt.winfo_children():
            widget.destroy()

        tk.Label(
            self.inhalt, text=ueberschrift, font=("Arial", 23, "bold"),
            bg="#1e1e2e", fg="white"
        ).pack(pady=(12, 22))

        # Jede Seite hat eine eigene Zeile für Hinweise und Fehlermeldungen.
        self.hinweis = tk.Label(
            self.inhalt, text="", font=("Arial", 11),
            bg="#1e1e2e", fg="#a6e3a1", wraplength=700
        )
        self.hinweis.pack(side="bottom", pady=(10, 0))

        if zurueck is not None:
            self.button("← Zurück", zurueck, breite=13).pack(
                side="bottom", pady=(15, 0)
            )

    def meldung(self, text, fehler=False):
        self.hinweis.config(text=text, fg="#f38ba8" if fehler else "#a6e3a1")

    def button(self, text, befehl, breite=27):
        return tk.Button(
            self.inhalt, text=text, command=befehl,
            font=("Arial", 12), width=breite, height=2,
            bg="#45475a", fg="white", activebackground="#585b70"
        )

    def hauptmenue(self):
        self.neue_seite("📚 VocaLearn 2.0")
        tk.Label(
            self.inhalt, text="Willkommen bei VocaLearn!",
            font=("Arial", 14), bg="#1e1e2e", fg="white"
        ).pack(pady=(0, 20))

        self.button("📖 Vokabeln verwalten", self.vokabelverwaltung).pack(pady=8)
        self.button("🎯 Lernen starten", self.lernen_info).pack(pady=8)
        self.button("📊 Lernstatistiken", self.statistik_info).pack(pady=8)
        self.button("❌ Beenden", self.fenster.destroy).pack(pady=8)

    def vokabelverwaltung(self):
        self.neue_seite("📖 Vokabelverwaltung", self.hauptmenue)
        self.button("➕ Vokabel hinzufügen", self.vokabel_hinzufuegen).pack(pady=9)
        self.button("📋 Vokabeln anzeigen", self.vokabeln_anzeigen).pack(pady=9)
        self.button("🗑️ Vokabel löschen", self.vokabel_loeschen).pack(pady=9)

    def vokabel_hinzufuegen(self):
        self.neue_seite("➕ Vokabel hinzufügen", self.vokabelverwaltung)

        def beschriftung(text):
            tk.Label(
                self.inhalt, text=text, font=("Arial", 12),
                bg="#1e1e2e", fg="white"
            ).pack(pady=(8, 3))

        beschriftung("Vokabel / Frage:")
        frage_eingabe = tk.Entry(self.inhalt, font=("Arial", 12), width=34)
        frage_eingabe.pack()

        beschriftung("Übersetzung / Antwort:")
        antwort_eingabe = tk.Entry(self.inhalt, font=("Arial", 12), width=34)
        antwort_eingabe.pack()

        beschriftung("Sprache:")
        kategorie = ttk.Combobox(
            self.inhalt, values=["Englisch", "Französisch"], state="readonly", width=31
        )
        kategorie.set("Englisch")
        kategorie.pack()

        beschriftung("Niveau:")
        niveau = ttk.Combobox(
            self.inhalt, values=["B1", "B2"], state="readonly", width=31
        )
        niveau.set("B1")
        niveau.pack()

        def speichern():
            frage = frage_eingabe.get().strip()
            antwort = antwort_eingabe.get().strip()
            if not frage or not antwort:
                self.meldung("Bitte beide Eingabefelder ausfüllen.", fehler=True)
                return

            vokabeln = lade_vokabeln()
            # Wie im Hauptprogramm: gleiche Vokabel nicht doppelt speichern.
            for eintrag in vokabeln:
                if (eintrag["frage"].casefold() == frage.casefold()
                        and eintrag["antwort"].casefold() == antwort.casefold()
                        and eintrag["kategorie"] == kategorie.get()
                        and eintrag["niveau"] == niveau.get()):
                    self.meldung("Diese Vokabel ist bereits vorhanden.", fehler=True)
                    return

            vokabeln.append({
                "frage": frage,
                "antwort": antwort,
                "kategorie": kategorie.get(),
                "niveau": niveau.get()
            })
            speichere_vokabeln(vokabeln)
            frage_eingabe.delete(0, tk.END)
            antwort_eingabe.delete(0, tk.END)
            self.meldung("Vokabel erfolgreich gespeichert!")
            frage_eingabe.focus_set()

        self.button("💾 Vokabel speichern", speichern).pack(pady=16)
        frage_eingabe.focus_set()

    def tabelle_erstellen(self, vokabeln):
        # Gemeinsame Tabelle für Anzeigen und Löschen.
        bereich = tk.Frame(self.inhalt)
        bereich.pack(fill="both", expand=True, pady=5)

        spalten = ("Nr.", "Vokabel", "Übersetzung", "Kategorie", "Niveau")
        tabelle = ttk.Treeview(bereich, columns=spalten, show="headings", selectmode="browse")
        for spalte in spalten:
            tabelle.heading(spalte, text=spalte)
            tabelle.column(spalte, width=100, anchor="center")
        tabelle.column("Nr.", width=45, stretch=False)
        tabelle.column("Vokabel", width=160)
        tabelle.column("Übersetzung", width=160)

        scrollbar = ttk.Scrollbar(bereich, orient="vertical", command=tabelle.yview)
        tabelle.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right", fill="y")
        tabelle.pack(side="left", fill="both", expand=True)

        for nr, eintrag in enumerate(vokabeln, start=1):
            tabelle.insert("", tk.END, values=(
                nr, eintrag["frage"], eintrag["antwort"],
                eintrag["kategorie"], eintrag["niveau"]
            ))
        return tabelle

    def vokabeln_anzeigen(self):
        self.neue_seite("📋 Gespeicherte Vokabeln", self.vokabelverwaltung)
        vokabeln = lade_vokabeln()
        tk.Label(
            self.inhalt, text=f"Gespeicherte Vokabeln: {len(vokabeln)}",
            bg="#1e1e2e", fg="white", font=("Arial", 12)
        ).pack(pady=(0, 10))
        self.tabelle_erstellen(vokabeln)

    def vokabel_loeschen(self):
        self.neue_seite("🗑️ Vokabel löschen", self.vokabelverwaltung)
        vokabeln = lade_vokabeln()
        anzahl = tk.Label(
            self.inhalt, text=f"Gespeicherte Vokabeln: {len(vokabeln)}",
            bg="#1e1e2e", fg="white", font=("Arial", 12)
        )
        anzahl.pack(pady=(0, 10))
        tabelle = self.tabelle_erstellen(vokabeln)

        # Sicherheitsabfrage direkt auf dieser Seite, ohne Popup-Fenster.
        bestaetigen = tk.Frame(self.inhalt, bg="#1e1e2e")
        bestaetigen.pack(pady=8)

        def entfernen():
            auswahl = tabelle.selection()
            if not auswahl:
                self.meldung("Bitte zuerst eine Vokabel auswählen.", fehler=True)
                return
            nummer = int(tabelle.item(auswahl[0], "values")[0]) - 1
            if nummer >= len(vokabeln):
                self.meldung("Auswahl nicht mehr gültig.", fehler=True)
                return
            self.meldung(f"Wirklich '{vokabeln[nummer]['frage']}' löschen?")
            for widget in bestaetigen.winfo_children():
                widget.destroy()

            def ja_loeschen():
                del vokabeln[nummer]
                speichere_vokabeln(vokabeln)
                # Tabelle nach erfolgreichem Löschen vollständig neu aufbauen.
                self.vokabel_loeschen()
                self.meldung("Vokabel wurde gelöscht.")

            tk.Button(bestaetigen, text="Ja, löschen", command=ja_loeschen).pack(
                side="left", padx=8
            )
            tk.Button(bestaetigen, text="Abbrechen", command=lambda: self.vokabel_loeschen()).pack(
                side="left", padx=8
            )

        self.button("🗑️ Ausgewählte Vokabel löschen", entfernen).pack(pady=3)

    def lernen_info(self):
        self.neue_seite("🎯 Lernen starten", self.hauptmenue)
        self.meldung("Den Lernmodus verbinden wir im nächsten Schritt mit der GUI.")

    def statistik_info(self):
        self.neue_seite("📊 Lernstatistiken", self.hauptmenue)
        self.meldung("Die Statistikansicht bauen wir nach dem Lernmodus ein.")

    def starten(self):
        self.fenster.mainloop()


if __name__ == "__main__":
    app = VocaLearnGUI()
    app.starten()