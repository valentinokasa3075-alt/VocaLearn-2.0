import tkinter as tk

# Farben passend zu VocaLearn 2.0
HINTERGRUND = "#1e1e2e"
SPRECHBLASE = "#313244"


def professor_anzeigen(elternfenster, nachricht, stimmung="neutral"):
    """Professor Voci mit Gesichtsausdruck und Blinzel-Animation anzeigen."""
    bereich = tk.Frame(elternfenster, bg=HINTERGRUND)

    canvas = tk.Canvas(
        bereich, width=120, height=120,
        bg=HINTERGRUND, highlightthickness=0
    )
    canvas.pack(side="left", padx=10)

    # Schultern und Kopf
    canvas.create_polygon(
        18, 120, 31, 94, 89, 94, 102, 120,
        fill="#89b4fa", outline="#74a5e7"
    )
    canvas.create_polygon(
        29, 38, 41, 22, 78, 22, 91, 39,
        86, 75, 70, 96, 49, 96, 33, 75,
        fill="#f5c99b", outline="#d6a574", width=2
    )
    canvas.create_polygon(
        28, 43, 29, 24, 43, 13, 77, 14,
        91, 29, 89, 44, 79, 29, 39, 31,
        fill="#292929"
    )

    # Brille und Nase
    canvas.create_rectangle(35, 47, 54, 64, outline="#45475a", width=3)
    canvas.create_rectangle(65, 47, 84, 64, outline="#45475a", width=3)
    canvas.create_line(54, 54, 65, 54, fill="#45475a", width=3)
    canvas.create_line(59, 59, 56, 70, 62, 70, fill="#c68d6c", width=2)

    # Augen zum Blinzeln: offene Augen und geschlossene Augen wechseln sich ab
    linkes_auge = canvas.create_oval(41, 51, 50, 61, fill="#242424", tags="auge_links")
    rechtes_auge = canvas.create_oval(70, 51, 79, 61, fill="#242424", tags="auge_rechts")
    linkes_lid = canvas.create_line(40, 56, 51, 56, fill="#242424", width=3, state="hidden", tags="lid_links")
    rechtes_lid = canvas.create_line(69, 56, 80, 56, fill="#242424", width=3, state="hidden", tags="lid_rechts")

    # Stimmung = anderer Mund und andere Augenbrauen
    if stimmung == "gluecklich":
        canvas.create_line(39, 42, 51, 39, fill="#60432e", width=2)
        canvas.create_line(69, 39, 81, 42, fill="#60432e", width=2)
        canvas.create_arc(46, 65, 76, 90, start=200, extent=140,
                          style=tk.ARC, outline="#934b40", width=3)
    elif stimmung == "nachdenklich":
        canvas.create_line(40, 40, 51, 44, fill="#60432e", width=2)
        canvas.create_line(69, 44, 80, 40, fill="#60432e", width=2)
        canvas.create_line(49, 82, 60, 74, 73, 82,
                           fill="#934b40", width=3, smooth=True)
    else:
        canvas.create_line(40, 41, 51, 41, fill="#60432e", width=2)
        canvas.create_line(69, 41, 80, 41, fill="#60432e", width=2)
        canvas.create_line(50, 79, 72, 79, fill="#934b40", width=3)

    # Laufende Animation beim Seitenwechsel sauber abbrechen
    zeitplan = {"job": None}

    def planen(ms, funktion):
        zeitplan["job"] = canvas.after(ms, funktion)

    def aufraeumen(event):
        if event.widget == canvas and zeitplan["job"] is not None:
            try:
                canvas.after_cancel(zeitplan["job"])
            except tk.TclError:
                pass
            zeitplan["job"] = None

    canvas.bind("<Destroy>", aufraeumen)

    def augen_oeffnen():
        zeitplan["job"] = None
        canvas.itemconfigure(linkes_auge, state="normal")
        canvas.itemconfigure(rechtes_auge, state="normal")
        canvas.itemconfigure(linkes_lid, state="hidden")
        canvas.itemconfigure(rechtes_lid, state="hidden")
        planen(2400, blinzeln)

    def blinzeln():
        zeitplan["job"] = None
        canvas.itemconfigure(linkes_auge, state="hidden")
        canvas.itemconfigure(rechtes_auge, state="hidden")
        canvas.itemconfigure(linkes_lid, state="normal")
        canvas.itemconfigure(rechtes_lid, state="normal")
        planen(360, augen_oeffnen)

    planen(1300, blinzeln)

    # Voci spricht in derselben Ansicht, ohne neues Fenster
    tk.Label(
        bereich,
        text=nachricht,
        font=("Arial", 12),
        bg=SPRECHBLASE,
        fg="white",
        wraplength=300,
        justify="left",
        padx=15,
        pady=12
    ).pack(side="left", padx=10)

    return bereich
