#!/usr/bin/env python3
"""Notdienst-Anzeige für Apotheken (Salzburg und Umgebung).

Vollbild-Anzeige, die den aktuellen Apotheken-Bereitschaftsdienst
rotierend darstellt. Der Dienst wechselt täglich um 08:00 Uhr.

Ursprung: Nd-Anzeige23-d.py
"""

from __future__ import annotations

import locale
import tkinter as tk
from datetime import datetime, timedelta
from enum import Enum
from tkinter import Canvas, Label

# Deutsche Wochentags- und Monatsnamen in der Kopfzeile
for _locale in ("de_AT.UTF-8", "de_AT", "de_DE.UTF-8", "de_DE", "de.UTF-8"):
    try:
        locale.setlocale(locale.LC_TIME, _locale)
        break
    except locale.Error:
        continue

WECHSEL_STUNDE = 8
SAMSTAG_BEREITSCHAFT_AB = 18
FOLIEN_INTERVALL_MS = 4000
AKTUALISIERUNG_MS = 60_000

# 1. Jänner 2025 = Gruppe M, danach täglich um 08:00 weiter
START_DATUM = datetime(2025, 1, 1)
GRUPPEN_ROTATION = ["M", "A", "B", "C", "D", "E", "F", "G", "H", "I", "K", "L"]


class Wochentag(Enum):
    MONTAG = 0
    DIENSTAG = 1
    MITTWOCH = 2
    DONNERSTAG = 3
    FREITAG = 4
    SAMSTAG = 5
    SONNTAG = 6


APOTHEKEN_GRUPPEN = {
    "A": [
        {"name": "Apotheke zum Lebensbaum", "adresse": "Berchtesgadner Straße 35B", "telefon": "828182"},
        {"name": "Paracelsus-Apotheke", "adresse": "Münchner Bdstr. 17", "telefon": "431154"},
        {"name": "BERGHEIM: Apotheke Bergheim", "adresse": "Dorfstraße 33, 5101 Bergheim", "telefon": "454043"},
    ],
    "B": [
        {"name": "Alte Hofapotheke bis 22:00 Uhr!", "adresse": "Alter Markt 6", "telefon": "843623"},
        {"name": "Gnigler-Apotheke", "adresse": "Linzer Bundesstraße 30A", "telefon": "640644"},
        {"name": "Landesapotheke", "adresse": "Müllner Hauptstraße 50", "telefon": "432111"},
        {"name": "ELSBETHEN: Nautilus Apotheke", "adresse": "Gemeindeweg 2, 5061 Elsbethen-Glasenbach", "telefon": "621111"},
    ],
    "C": [
        {"name": "Josefiau-Apotheke", "adresse": "Friedensstraße 3", "telefon": "620210"},
        {"name": "Lehener Löwenapotheke", "adresse": "Ignaz-Harrer-Straße 54", "telefon": "431640"},
        {"name": "Wolf-Dietrich-Apotheke", "adresse": "Linzer Gasse 78", "telefon": "872629"},
    ],
    "D": [
        {"name": "Naturpark-Apotheke", "adresse": "Aigner Straße 78", "telefon": "624790"},
        {"name": "Salvator-Apotheke", "adresse": "Mirabellplatz 5", "telefon": "871411"},
        {"name": "GRÖDIG: Untersberg Apotheke", "adresse": "Marktstraße 19, 5082 Grödig", "telefon": "0624672474"},
    ],
    "E": [
        {"name": "Apotheke zum hl. Petrus", "adresse": "Münchner Bundesstraße 116", "telefon": "430505"},
        {"name": "Virgil-Apotheke", "adresse": "Gabelsbergerstraße 7-9", "telefon": "882413"},
        {"name": "Wassermann-Apotheke", "adresse": "Karolingerstraße 1", "telefon": "828293"},
    ],
    "F": [
        {"name": "Apotheke Itzling Zur Sonne", "adresse": "Bahnhofstraße 33", "telefon": "265124"},
        {"name": "Apotheke zum goldenen Biber bis 22:00 Uhr!", "adresse": "Getreidegasse 4", "telefon": "843134"},
        {"name": "Moos-Apotheke", "adresse": "Moosstraße 15", "telefon": "820278"},
        {"name": "Theresien-Apotheke", "adresse": "Europastraße 1", "telefon": "422040"},
    ],
    "G": [
        {"name": "Wir sind heute im Bereitschaftsdienst,\n\nbitte läuten.", "adresse": "", "telefon": ""},
        {"name": "Wir sind heute im Bereitschaftsdienst,\n\nbitte läuten.", "adresse": "", "telefon": ""},
        {"name": "Wir sind heute im Bereitschaftsdienst,\n\nbitte läuten.", "adresse": "", "telefon": ""},
    ],
    "H": [
        {"name": "Adler Apotheke", "adresse": "Klessheimer Allee 96", "telefon": "432648"},
        {"name": "Bahnhof Apotheke", "adresse": "Karl Wurmb-Straße 2", "telefon": "456555"},
        {"name": "Salzach Apotheke", "adresse": "Karl-Ginzkey-Platz 9", "telefon": "620193"},
    ],
    "I": [
        {"name": "Antonius Apotheke", "adresse": "Itzlinger Hauptstraße 2A", "telefon": "450028"},
        {"name": "St. Erhard Apotheke", "adresse": "Petersbrunnstraße 13", "telefon": "843630"},
        {"name": "Wals: Apotheke Himmelreich", "adresse": "Fachmarktstr. 14, 5073 Wals", "telefon": "854988"},
    ],
    "K": [
        {"name": "Anna Apotheke", "adresse": "Siebenstädterstraße 14", "telefon": "433643"},
        {"name": "Fürstenallee Apotheke", "adresse": "Nonntaler Hauptstraße 61", "telefon": "821964"},
        {"name": "HALLWANG: Barbara Apotheke", "adresse": "5300 Hallwang-Mayrwies", "telefon": "664401"},
    ],
    "L": [
        {"name": "Apotheke zum hl. Geist", "adresse": "Aigner Straße 50", "telefon": "623286"},
        {"name": "Apotheke zum hl. Rupertus", "adresse": "Maxglaner Hauptstraße 13", "telefon": "827765"},
        {"name": "Elisabeth Apotheke", "adresse": "Elisabethstraße 1A", "telefon": "871484"},
    ],
    "M": [
        {"name": "Borromäus Apotheke", "adresse": "Gaisbergstraße 20", "telefon": "643655"},
        {"name": "Engel-Apotheke", "adresse": "Linzergasse 5", "telefon": "873221"},
        {"name": "Raphael Apotheke", "adresse": "Hans-Schmid-Platz 1", "telefon": "422020"},
    ],
}

# Samstag 12:00–18:00: feste, geöffnete Apotheken (kein rotierender Notdienst)
STATISCHE_APOTHEKEN_SAMSTAG = [
    {"name": "Bahnhof Apotheke", "adresse": "Karl Wurmb-Straße 2", "telefon": "456555"},
    {"name": "Engel-Apotheke", "adresse": "Linzergasse 5", "telefon": "873221"},
    {"name": "Theresien-Apotheke", "adresse": "Europastraße 1", "telefon": "422040"},
]


def aktuelle_gruppe(test_datum: datetime | None = None) -> str:
    """Liefert den Gruppenschlüssel für den laufenden Notdienst-Tag.

    Der Notdienst-Tag wechselt um 08:00 Uhr. Vor 08:00 gilt noch die
    Gruppe des Vortags. Die Rotation beginnt am 1. Jänner 2025 mit M.
    """
    jetzt = test_datum if test_datum else datetime.now()
    wechsel = datetime.combine(jetzt.date(), datetime.min.time()) + timedelta(hours=WECHSEL_STUNDE)
    if jetzt < wechsel:
        wechsel -= timedelta(days=1)

    tage_seit_start = (wechsel - START_DATUM).days
    gruppen_index = tage_seit_start % len(GRUPPEN_ROTATION)
    return GRUPPEN_ROTATION[gruppen_index]


def folien_fuer(jetzt: datetime) -> list[tuple[str, str, int, str]]:
    """Baut die Textfolien für den aktuellen Zeitpunkt."""
    gruppe = aktuelle_gruppe(jetzt)
    tag = Wochentag(jetzt.weekday())
    folien: list[tuple[str, str, int, str]] = []

    if tag == Wochentag.SAMSTAG and jetzt.hour < SAMSTAG_BEREITSCHAFT_AB:
        folien.append(("Heute haben wir\n\n8:00 bis 14:00\n\ngeöffnet.", "white", 60, "bold"))
        for apotheke in STATISCHE_APOTHEKEN_SAMSTAG:
            text = (
                "Geöffnete Apotheken\nzwischen 12:00 und 18:00 Uhr\n\n"
                f"{apotheke['name']}\n{apotheke['adresse']}\nTel. {apotheke['telefon']}"
            )
            folien.append((text, "white", 60, "center"))
        return folien

    for apotheke in APOTHEKEN_GRUPPEN.get(gruppe, []):
        if tag == Wochentag.SAMSTAG:
            text = (
                "Bereitschaftsdienst ab 18:00 Uhr\n\n"
                f"{apotheke['name']}\n{apotheke['adresse']}\nTel. {apotheke['telefon']}"
            )
        elif gruppe == "G":
            text = f"{apotheke['name']}\n{apotheke['adresse']}"
        else:
            text = f"{apotheke['name']}\n{apotheke['adresse']}\nTel. {apotheke['telefon']}"
        folien.append((text, "white", 60, "center"))

    return folien


class NotdienstAnzeige:
    """Tkinter-Vollbildanzeige mit rotierenden Folien."""

    def __init__(self) -> None:
        self.fenster = tk.Tk()
        self.fenster.title("Apotheken-Bereitschaftsdienst")
        self.fenster.geometry("1024x600")
        self.fenster.configure(bg="black")
        self._vollbild()

        self.header_label = Label(self.fenster, bg="black", fg="white", font=("Arial", 50, "bold"))
        self.header_label.pack(fill="x", padx=10, pady=10)

        self.datum_label = Label(self.fenster, bg="black", fg="white", font=("Arial", 45))
        self.datum_label.pack(fill="x", padx=10)

        self.canvas = Canvas(self.fenster, bg="black", highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)

        self.apotheken_labels: list[tuple[str, str, int, str]] = []
        self.current_index = 0
        self.update_timer: str | None = None
        self.element_timer: str | None = None

    def _vollbild(self) -> None:
        try:
            self.fenster.attributes("-zoomed", True)
        except tk.TclError:
            self.fenster.attributes("-fullscreen", True)

    def aktualisiere_anzeige(self) -> None:
        jetzt = datetime.now()
        self.datum_label.config(text=jetzt.strftime("%A, %d. %B %Y %H:%M"), fg="white", font=("Arial", 50))
        self.header_label.config(text="\nApotheken-Bereitschaftsdienst", fg="white", font=("Arial", 60, "bold"))

        self.apotheken_labels = folien_fuer(jetzt)
        self.current_index = 0
        self.zeige_naechstes_element()

        if self.update_timer:
            self.fenster.after_cancel(self.update_timer)
        self.update_timer = self.fenster.after(AKTUALISIERUNG_MS, self.aktualisiere_anzeige)

    def zeige_naechstes_element(self) -> None:
        if not self.apotheken_labels:
            return

        self.canvas.delete("all")
        text, color, font_size, _anchor = self.apotheken_labels[self.current_index]

        temp_text_id = self.canvas.create_text(0, 0, text=text, font=("Arial", font_size), anchor="nw")
        bbox = self.canvas.bbox(temp_text_id)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]
        self.canvas.delete(temp_text_id)

        breite = self.canvas.winfo_width()
        hoehe = self.canvas.winfo_height()
        if breite < 10:
            breite = self.fenster.winfo_screenwidth()
        if hoehe < 10:
            hoehe = self.fenster.winfo_screenheight()

        x_pos = breite / 2 - text_width / 2
        y_pos = hoehe / 2 - text_height / 2
        self.canvas.create_text(x_pos, y_pos, text=text, fill=color, font=("Arial", font_size), anchor="nw")

        self.current_index = (self.current_index + 1) % len(self.apotheken_labels)

        if self.element_timer:
            self.fenster.after_cancel(self.element_timer)
        self.element_timer = self.fenster.after(FOLIEN_INTERVALL_MS, self.zeige_naechstes_element)

    def starten(self) -> None:
        self.aktualisiere_anzeige()
        self.fenster.mainloop()


def main() -> None:
    NotdienstAnzeige().starten()


if __name__ == "__main__":
    main()
