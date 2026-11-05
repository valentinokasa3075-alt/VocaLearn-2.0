import tkinter as tk
from tkinter import ttk
import csv
import json
import os
import random
from datenbank import lade_vokabeln, speichere_vokabeln
from vokabel import Vokabel
from professor import professor_anzeigen


# Für die ersten 100 XP gibt es Level 2; danach alle 100 XP ein weiteres Level.
XP_PRO_RICHTIGER_ANTWORT = 10
XP_PRO_LEVEL = 100
PROFIL_DATEI = os.path.join(os.path.dirname(os.path.abspath(__file__)), "profil.json")


def profil_laden():
    """Lokales Profil laden; beim ersten Start mit Level 1 beginnen."""
    standard = {"name": "Gast", "xp": 0, "lernrunden": 0, "richtige_antworten": 0}
    try:
        with open(PROFIL_DATEI, "r", encoding="utf-8") as datei:
            daten = json.load(datei)
        if not isinstance(daten, dict):
            return standard
        name = daten.get("name", standard["name"])
        if isinstance(name, str) and name.strip():
            standard["name"] = name.strip()[:20]
        for schluessel in ("xp", "lernrunden", "richtige_antworten"):
            wert = daten.get(schluessel)
            if type(wert) is int and wert >= 0:
                standard[schluessel] = wert
    except (FileNotFoundError, ValueError, OSError, TypeError):
        pass
    return standard


def profil_speichern(profil):
    """Profil auf diesem Computer dauerhaft speichern."""
    with open(PROFIL_DATEI, "w", encoding="utf-8") as datei:
        json.dump(profil, datei, ensure_ascii=False, indent=4)


# Eine einzige Anwendung mit mehreren Ansichten statt mehreren Fenstern.
class VocaLearnGUI:
    def __init__(self):
        self.fenster = tk.Tk()
        self.fenster.title("VocaLearn 2.0")
        self.fenster.geometry("820x700")
        self.fenster.minsize(700, 620)
        self.fenster.configure(bg="#1e1e2e")

        # Profil bleibt nach dem Schliessen und Neustarten erhalten.
        self.profil = profil_laden()
        self.xp_ausbezahlt = False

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

    def profil_level(self):
        """Das Level wird automatisch aus den gesammelten XP berechnet."""
        return 1 + self.profil["xp"] // XP_PRO_LEVEL

    def profil_anzeigen(self):
        # Profilseite verwendet dasselbe Fenster wie alle anderen Seiten.
        self.neue_seite("👤 Mein Profil", self.hauptmenue)
        tk.Label(
            self.inhalt, text="👤", font=("Arial", 40),
            bg="#1e1e2e", fg="white"
        ).pack(pady=(0, 5))

        tk.Label(
            self.inhalt, text="Dein Benutzername:", font=("Arial", 12),
            bg="#1e1e2e", fg="white"
        ).pack(pady=(4, 3))
        namensfeld = tk.Entry(self.inhalt, font=("Arial", 13), width=25, justify="center")
        namensfeld.insert(0, self.profil["name"])
        namensfeld.pack(pady=(0, 8))

        def namen_speichern():
            name = namensfeld.get().strip()
            if not name:
                self.meldung("Bitte einen Namen eingeben.", fehler=True)
                return
            if len(name) > 20:
                self.meldung("Der Name darf höchstens 20 Zeichen lang sein.", fehler=True)
                return
            self.profil["name"] = name
            profil_speichern(self.profil)
            self.meldung("Profilname gespeichert!")

        self.button("💾 Namen speichern", namen_speichern, breite=20).pack(pady=(0, 10))

        level = self.profil_level()
        fortschritt = self.profil["xp"] % XP_PRO_LEVEL
        tk.Label(
            self.inhalt, text=f"🏆 Level {level}  |  ⭐ {self.profil['xp']} XP insgesamt",
            font=("Arial", 15, "bold"), bg="#1e1e2e", fg="white"
        ).pack(pady=(8, 6))
        balken = ttk.Progressbar(
            self.inhalt, orient="horizontal", length=360, mode="determinate",
            maximum=XP_PRO_LEVEL, value=fortschritt
        )
        balken.pack(pady=5)
        tk.Label(
            self.inhalt,
            text=f"Noch {XP_PRO_LEVEL - fortschritt} XP bis Level {level + 1}",
            font=("Arial", 11), bg="#1e1e2e", fg="#bac2de"
        ).pack(pady=(3, 12))
        tk.Label(
            self.inhalt,
            text=(f"🎯 Abgeschlossene Lernrunden: {self.profil['lernrunden']}"
                  f"\n✅ Richtige Antworten: {self.profil['richtige_antworten']}"),
            font=("Arial", 12), bg="#1e1e2e", fg="white", justify="center"
        ).pack(pady=5)

    def hauptmenue(self):
        self.neue_seite("📚 VocaLearn 2.0")
        tk.Label(
            self.inhalt, text=f"Willkommen, {self.profil['name']}!",
            font=("Arial", 14), bg="#1e1e2e", fg="white"
        ).pack(pady=(0, 8))
        tk.Label(
            self.inhalt,
            text=f"🏆 Level {self.profil_level()}  |  ⭐ {self.profil['xp']} XP",
            font=("Arial", 12), bg="#1e1e2e", fg="#bac2de"
        ).pack(pady=(0, 14))

        # Professor Voci ist direkt im Hauptmenü sichtbar und blinzelt.
        professor_anzeigen(
            self.inhalt,
            f"Hallo {self.profil['name']}! Bereit für dein nächstes Training?",
            "neutral"
        ).pack(pady=(0, 4))

        self.button("👤 Mein Profil", self.profil_anzeigen).pack(pady=6)
        self.button("📖 Vokabeln verwalten", self.vokabelverwaltung).pack(pady=6)
        self.button("🎯 Lernen starten", self.lernen_info).pack(pady=6)
        self.button("📊 Lernstatistiken", self.statistik_info).pack(pady=6)
        self.button("❌ Beenden", self.fenster.destroy).pack(pady=6)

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

    # --- NEU: Lernmodus direkt innerhalb des Hauptfensters ---
    def lernen_info(self):
        self.neue_seite("🎯 Lernen starten", self.hauptmenue)

        # Dropdowns für die Einstellungen einer Lernrunde
        def auswahlfeld(beschriftung, werte, standard):
            tk.Label(
                self.inhalt, text=beschriftung, font=("Arial", 12),
                bg="#1e1e2e", fg="white"
            ).pack(pady=(7, 3))
            feld = ttk.Combobox(
                self.inhalt, values=werte, state="readonly", width=28
            )
            feld.set(standard)
            feld.pack()
            return feld

        sprache = auswahlfeld("Sprache:", ["Englisch", "Französisch", "Alle"], "Englisch")
        niveau = auswahlfeld("Niveau:", ["B1", "B2", "Alle"], "B1")
        anzahl = auswahlfeld("Anzahl Fragen:", ["5", "10", "Alle"], "5")
        modus = auswahlfeld("Lernmodus:", ["Normal", "Multiple Choice"], "Multiple Choice")

        self.button(
            "▶ Lernen beginnen",
            lambda: self.lernrunde_starten(
                sprache.get(), niveau.get(), anzahl.get(), modus.get()
            )
        ).pack(pady=22)

    def lernrunde_starten(self, sprache, niveau, anzahl, modus):
        # Dieselben Vokabeln wie im ursprünglichen Hauptprogramm verwenden
        alle_vokabeln = lade_vokabeln()
        passend = [
            v for v in alle_vokabeln
            if (sprache == "Alle" or v["kategorie"] == sprache)
            and (niveau == "Alle" or v["niveau"] == niveau)
        ]
        if not passend:
            self.meldung("Für diese Auswahl sind keine Vokabeln vorhanden.", fehler=True)
            return

        wie_viele = len(passend) if anzahl == "Alle" else min(int(anzahl), len(passend))
        self.lern_vokabeln = random.sample(passend, wie_viele)
        self.lernmodus = modus
        self.frage_nummer = 0
        self.richtige = 0
        self.falsche = 0
        self.falsche_vokabeln = []
        self.ist_wiederholung = False
        self.xp_ausbezahlt = False
        self.letzte_xp = 0
        self.level_aufstieg = False
        self.frage_anzeigen()

    def frage_anzeigen(self):
        if self.frage_nummer >= len(self.lern_vokabeln):
            self.ergebnis_anzeigen()
            return

        vokabel = self.lern_vokabeln[self.frage_nummer]
        self.neue_seite(
            f"🎯 Frage {self.frage_nummer + 1} von {len(self.lern_vokabeln)}",
            self.lernen_info
        )
        tk.Label(
            self.inhalt,
            text=f"{vokabel['kategorie']} | {vokabel['niveau']}",
            font=("Arial", 11), bg="#1e1e2e", fg="#bac2de"
        ).pack(pady=(0, 10))
        tk.Label(
            self.inhalt, text=vokabel["frage"],
            font=("Arial", 21, "bold"), bg="#1e1e2e", fg="white"
        ).pack(pady=(0, 20))

        # Professor Voci begleitet auch die Fragen innerhalb desselben Fensters.
        professor_anzeigen(
            self.inhalt, "Du schaffst das! Wähle die richtige Antwort.", "neutral"
        ).pack(pady=(0, 3))

        if self.lernmodus == "Multiple Choice":
            # Nur unterschiedliche Antworttexte als Ablenkung verwenden
            moegliche_antworten = list({
                eintrag["antwort"]
                for eintrag in lade_vokabeln()
                if eintrag["antwort"] != vokabel["antwort"]
                and eintrag["kategorie"] == vokabel["kategorie"]
            })
            falsche = random.sample(moegliche_antworten, min(3, len(moegliche_antworten)))
            optionen = falsche + [vokabel["antwort"]]
            random.shuffle(optionen)
            for option in optionen:
                self.button(
                    option, lambda auswahl=option: self.antwort_pruefen(auswahl), breite=35
                ).pack(pady=4)
        else:
            eingabe = tk.Entry(self.inhalt, font=("Arial", 14), width=30)
            eingabe.pack(pady=8)
            eingabe.focus_set()
            self.button(
                "✓ Antwort prüfen", lambda: self.antwort_pruefen(eingabe.get())
            ).pack(pady=12)
            eingabe.bind("<Return>", lambda event: self.antwort_pruefen(eingabe.get()))

    def antwort_pruefen(self, antwort):
        vokabel = self.lern_vokabeln[self.frage_nummer]
        # Bestehende Antwortprüfung aus vokabel.py wiederverwenden
        objekt = Vokabel(
            vokabel["frage"], vokabel["antwort"],
            vokabel["kategorie"], vokabel["niveau"]
        )
        richtig = objekt.pruefe_antwort(antwort.strip())
        if richtig:
            self.richtige += 1
        else:
            self.falsche += 1
            self.falsche_vokabeln.append(vokabel)

        self.frage_nummer += 1
        self.neue_seite("✅ Richtig!" if richtig else "❌ Leider falsch", self.lernen_info)
        # Wichtig: Nach einem Seitenwechsel muss Voci NEU auf der Seite erscheinen.
        professor_anzeigen(
            self.inhalt,
            "Super! Weiter so!" if richtig else "Kopf hoch! Das lernen wir noch.",
            "gluecklich" if richtig else "nachdenklich"
        ).pack(pady=(3, 4))
        tk.Label(
            self.inhalt,
            text=("Gut gemacht!" if richtig else f"Richtige Antwort: {vokabel['antwort']}"),
            font=("Arial", 17), bg="#1e1e2e", fg="white",
            wraplength=650
        ).pack(pady=30)
        self.button("➡ Weiter", self.frage_anzeigen).pack(pady=8)

    def ergebnis_anzeigen(self):
        self.neue_seite("🏁 Lernergebnis", self.hauptmenue)
        gesamt = self.richtige + self.falsche
        quote = (self.richtige / gesamt * 100) if gesamt else 0
        tk.Label(
            self.inhalt,
            text=f"Richtig: {self.richtige}  |  Falsch: {self.falsche}\nTrefferquote: {quote:.1f}%",
            font=("Arial", 17), bg="#1e1e2e", fg="white",
            justify="center"
        ).pack(pady=(14, 8))

        # Pro richtig beantworteter Frage gibt es 10 XP.
        # Bei Wiederholungsfragen gibt es keine zusätzlichen XP.
        # Ein abgeschlossenes Ergebnis wird nur ein einziges Mal belohnt.
        if not self.ist_wiederholung and not self.xp_ausbezahlt and gesamt:
            vorheriges_level = self.profil_level()
            self.letzte_xp = self.richtige * XP_PRO_RICHTIGER_ANTWORT
            self.profil["xp"] += self.letzte_xp
            self.profil["lernrunden"] += 1
            self.profil["richtige_antworten"] += self.richtige
            profil_speichern(self.profil)
            self.xp_ausbezahlt = True
            self.level_aufstieg = self.profil_level() > vorheriges_level

        if self.ist_wiederholung:
            xp_text = "Wiederholung: keine zusätzlichen XP"
        else:
            xp_text = f"⭐ +{self.letzte_xp} XP verdient!"
            if self.level_aufstieg:
                xp_text += f"\n🎉 Levelaufstieg! Jetzt Level {self.profil_level()}"

        tk.Label(
            self.inhalt, text=xp_text, font=("Arial", 14, "bold"),
            bg="#1e1e2e", fg="#a6e3a1", justify="center"
        ).pack(pady=(0, 10))

        # Wie im Terminalprogramm: Ergebnis in derselben CSV speichern.
        # Wiederholungsfragen zählen nicht zur ursprünglichen Statistik.
        if not self.ist_wiederholung and gesamt:
            statistik_pfad = os.path.join(
                os.path.dirname(os.path.abspath(__file__)), "lernstatistik.csv"
            )
            neu = not os.path.exists(statistik_pfad) or os.path.getsize(statistik_pfad) == 0
            with open(statistik_pfad, "a", newline="", encoding="utf-8") as datei:
                schreiber = csv.writer(datei)
                if neu:
                    schreiber.writerow(["Richtig", "Falsch", "Trefferquote"])
                schreiber.writerow([self.richtige, self.falsche, f"{quote:.1f}%"])

        if self.falsche_vokabeln:
            self.button("🔁 Falsche Vokabeln wiederholen", self.fehler_wiederholen).pack(pady=7)
        self.button("🎯 Neue Lernrunde", self.lernen_info).pack(pady=7)
        self.button("📊 Lernstatistiken", self.statistik_info).pack(pady=7)

    def fehler_wiederholen(self):
        # Gleiche Vokabeln nochmals lernen, ohne eine zweite Statistik zu speichern
        self.lern_vokabeln = self.falsche_vokabeln.copy()
        random.shuffle(self.lern_vokabeln)
        self.frage_nummer = 0
        self.richtige = 0
        self.falsche = 0
        self.falsche_vokabeln = []
        self.ist_wiederholung = True
        self.frage_anzeigen()

    # --- NEU: CSV-Lernstatistik im selben Fenster anzeigen ---
    def statistik_info(self):
        self.neue_seite("📊 Lernstatistiken", self.hauptmenue)
        statistik_pfad = os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "lernstatistik.csv"
        )
        if not os.path.exists(statistik_pfad):
            self.meldung("Du hast noch keine Lernrunde abgeschlossen.")
            return

        with open(statistik_pfad, "r", newline="", encoding="utf-8-sig") as datei:
            daten = list(csv.DictReader(datei))

        ergebnisse = []
        for zeile in daten:
            try:
                ergebnisse.append((
                    int(zeile["Richtig"]),
                    int(zeile["Falsch"]),
                    zeile["Trefferquote"]
                ))
            except (KeyError, ValueError, TypeError):
                continue

        if not ergebnisse:
            self.meldung("Noch keine auswertbaren Lernergebnisse vorhanden.")
            return

        summe_richtig = sum(e[0] for e in ergebnisse)
        summe_falsch = sum(e[1] for e in ergebnisse)
        gesamt = summe_richtig + summe_falsch
        quote = summe_richtig / gesamt * 100 if gesamt else 0
        tk.Label(
            self.inhalt,
            text=(f"Lernrunden: {len(ergebnisse)}   |   Richtig: {summe_richtig}"
                  f"   |   Falsch: {summe_falsch}\nGesamte Trefferquote: {quote:.1f}%"),
            bg="#1e1e2e", fg="white", font=("Arial", 13)
        ).pack(pady=(0, 15))

        spalten = ("Runde", "Richtig", "Falsch", "Trefferquote")
        tabelle = ttk.Treeview(self.inhalt, columns=spalten, show="headings", height=10)
        for spalte in spalten:
            tabelle.heading(spalte, text=spalte)
            tabelle.column(spalte, width=130, anchor="center")
        for nummer, (richtig, falsch, prozent) in enumerate(ergebnisse, start=1):
            tabelle.insert("", tk.END, values=(nummer, richtig, falsch, prozent))
        tabelle.pack(pady=5, fill="both", expand=True)

    def starten(self):
        self.fenster.mainloop()


if __name__ == "__main__":
    app = VocaLearnGUI()
    app.starten()