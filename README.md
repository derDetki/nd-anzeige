# Apotheken-Notdienst-Anzeige

Vollbild-Anzeige für den **Apotheken-Bereitschaftsdienst** in Salzburg und Umgebung. Das Programm läuft typischerweise auf einem Bildschirm in der Offizin und wechselt alle vier Sekunden zwischen den diensthabenden Apotheken.

Ursprünglich: `Nd-Anzeige23-d.py`

## Anforderungen

- Python 3.9 oder neuer
- Tkinter (bei den meisten Python-Installationen bereits enthalten)

macOS mit Homebrew-Python:

```bash
brew install python-tk
```

Unter Debian/Ubuntu:

```bash
sudo apt install python3-tk
```

Es gibt keine weiteren Pip-Abhängigkeiten.

## Start

```bash
python3 nd_anzeige.py
```

Das Fenster startet maximiert bzw. im Vollbild (schwarz, weiße Schrift). Beenden mit `Esc` ist nicht verdrahtet — Fenster schließen oder `Ctrl+C` im Terminal.

## So funktioniert der Dienstplan

Der Notdienst rotiert **täglich um 08:00 Uhr**. Vor 08:00 gilt noch die Gruppe des Vortags.

| Einstellung | Wert |
|---|---|
| Stichtag der Rotation | 1. Jänner 2025 = Gruppe **M** |
| Reihenfolge | M → A → B → C → D → E → F → G → H → I → K → L → (wieder M) |
| Folienwechsel | alle 4 Sekunden |
| Neu berechnen | jede Minute |

Gruppe **G** ist die eigene Apotheke: statt Fremdadressen erscheint *„Wir sind heute im Bereitschaftsdienst, bitte läuten.“*

### Samstag

| Uhrzeit | Anzeige |
|---|---|
| vor 18:00 | eigene Öffnungszeit 08:00–14:00, danach die drei fest hinterlegten Samstags-Apotheken (12:00–18:00) |
| ab 18:00 | rotierender Bereitschaftsdienst der Tagesgruppe |

Die festen Samstags-Apotheken sind Bahnhof Apotheke, Engel-Apotheke und Theresien-Apotheke.

## Daten anpassen

Namen, Adressen und Telefonnummern stehen in `nd_anzeige.py` in:

- `APOTHEKEN_GRUPPEN` — Notdienst-Gruppen A–M (ohne J)
- `STATISCHE_APOTHEKEN_SAMSTAG` — Samstag 12:00–18:00
- `START_DATUM` / `GRUPPEN_ROTATION` — nur ändern, wenn der offizielle Plan wechselt

Nach einer Änderung das Programm neu starten.

## Technik

Reine Standardbibliothek: `tkinter`, `datetime`, `enum`, `locale`. Keine Netzwerkverbindung, keine Konfigurationsdatei zur Laufzeit.
