import tkinter as tk

# Farben für Professor Voci
HINTERGRUND = "#1e1e2e"
SPRECHBLASE = "#313244"


def professor_anzeigen(elternfenster, nachricht):

    # Bereich für Professor und Sprechblase
    bereich = tk.Frame(
        elternfenster,
        bg=HINTERGRUND
    )

    # Zeichenfläche für den Professor
    canvas = tk.Canvas(
        bereich,
        width=110,
        height=110,
        bg=HINTERGRUND,
        highlightthickness=0
    )

    canvas.pack(side="left", padx=10)

    # Körper
    canvas.create_polygon(
        25, 110, 35, 91, 75, 91, 85, 110,
        fill="#89b4fa"
    )

    # Kopf
    canvas.create_polygon(
        27, 38,
        40, 22,
        73, 22,
        86, 39,
        81, 77,
        66, 92,
        44, 92,
        29, 76,
        fill="#f5c99b",
        outline="#d6a574",
        width=2
    )

    # Haare
    canvas.create_polygon(
        26, 42,
        28, 24,
        42, 13,
        72, 15,
        87, 29,
        85, 44,
        75, 29,
        35, 31,
        fill="#292929"
    )

    # Brille
    canvas.create_rectangle(
        33, 47, 52, 62,
        outline="#45475a",
        width=3
    )

    canvas.create_rectangle(
        59, 47, 78, 62,
        outline="#45475a",
        width=3
    )

    canvas.create_line(
        52, 52, 59, 52,
        fill="#45475a",
        width=3
    )

    # Augen
    canvas.create_oval(
        41, 52, 45, 56,
        fill="black"
    )

    canvas.create_oval(
        66, 52, 70, 56,
        fill="black"
    )

    # Mund
    canvas.create_arc(
        46, 64, 68, 82,
        start=200,
        extent=140,
        style="arc",
        outline="#934b40",
        width=2
    )

    # Sprechblase
    sprechblase = tk.Label(
        bereich,
        text=nachricht,
        font=("Arial", 12),
        bg=SPRECHBLASE,
        fg="white",
        wraplength=260,
        padx=15,
        pady=12
    )

    sprechblase.pack(
        side="left",
        padx=10
    )

    return bereich