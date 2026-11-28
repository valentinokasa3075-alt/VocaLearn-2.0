# VocaLearn 2.0

**Projektdokumentation – Integrationsprojekt nach HERMES 2022**

| Angabe | Inhalt |
|---|---|
| Projektteam | Valentino und Erduan |
| Dozent | Thomas Benz |
| Ausgangsbasis | Schulprojekt VocaLearn 1.0; Weiterentwicklung bewilligt |
| Technologie | Python, Tkinter |
| Zusammenarbeit | Git und GitHub |
| Schriftliche Abgabe | Spätestens 14.01.2027, mindestens 24 Stunden vor dem letzten Unterrichtsblock |
| Abschlusspräsentation | 15.01.2027, 15–20 Minuten mit Live-Demonstration |
| Dokumentationsstand | 28.11.2026 |

Teile der Projektplanung und methodischen Einordnung wurden im Rahmen der Projektdokumentation nachträglich festgehalten.

## Inhaltsverzeichnis

1. [Projektbeschreibung und Projektziele](#1-projektbeschreibung-und-projektziele)
2. [Projektorganisation und Projektplanung](#2-projektorganisation-und-projektplanung)
3. [HERMES 2022 – Initialisierung](#3-hermes-2022--initialisierung)
4. [HERMES 2022 – Konzept](#4-hermes-2022--konzept)
5. [HERMES 2022 – Realisierung](#5-hermes-2022--realisierung)
6. [HERMES 2022 – Einführung](#6-hermes-2022--einführung)
7. [HERMES 2022 – Abschluss, Fazit und Ausblick](#7-hermes-2022--abschluss-fazit-und-ausblick)
8. [Projekttagebuch](#8-projekttagebuch)
9. [Lessons Learned](#9-lessons-learned)

---

# 1. Projektbeschreibung und Projektziele

VocaLearn ist ein lokaler Vokabeltrainer für Englisch und Französisch. VocaLearn 1.0 bot bereits ein Terminalmenü, Vokabelverwaltung, normale Abfrage, Multiple Choice, Wiederholung falscher Antworten und JSON-Speicherung. VocaLearn 2.0 ergänzt eine grafische Oberfläche, bessere Navigation und Lernfortschrittsanzeigen. Die Wiederholung falscher Antworten wird neu in die GUI integriert.

Die Anwendung ermöglicht das Verwalten und Üben von Vokabeln nach Sprache und Niveau. Lernstatistik, Profil, XP/Levels und Professor Voci ergänzen die Lernoberfläche. Die Daten bleiben lokal.

| Bereich | Bestand / Abgrenzung |
|---|---|
| Bestehende Basis | Terminalanwendung, Vokabelklasse, Lernmodi, Wiederholung falscher Antworten, JSON-Daten |
| Technische Weiterentwicklung | Ein-Fenster-GUI, objektorientierte GUI-Klasse, Modultrennung, Tabellen und lokale Profil-/Statistikverwaltung |
| Neu in der GUI | Navigation, grafische Statistik, Profil mit XP/Levels, Professor Voci und Wiederholung falscher Antworten |
| Nicht enthalten | Server, Cloud-Synchronisation, Mehrbenutzerverwaltung, Bearbeiten von Vokabeln, Import/Export und Audiofunktionen |

## Bestätigte Ziele und Soll-Ist-Vergleich

Die gemeinsam vereinbarten Projektziele sind nachfolgend dokumentiert. Die Statusangabe «Implementiert» bezieht sich auf den Quellcode, nicht auf eine formelle Abnahme.

| ID | Ziel / Soll | Priorität | Ist |
|---|---|---|---|
| MZ-01 | Tkinter-GUI bereitstellen | Muss | Ein-Fenster-GUI implementiert |
| MZ-02 | Vokabeln hinzufügen, anzeigen und löschen | Muss | In GUI und CLI implementiert |
| MZ-03 | Englisch und Französisch mit B1 und B2 unterstützen | Muss | Auswahl und Filter implementiert |
| MZ-04 | Normalen Lernmodus und Multiple Choice bereitstellen | Muss | In GUI und CLI implementiert |
| MZ-05 | Antworten prüfen und Lernergebnisse anzeigen | Muss | Antwortprüfung und Ergebnisansicht implementiert |
| MZ-06 | Dauerhafte lokale Datenspeicherung gewährleisten | Muss | JSON und CSV implementiert |
| MZ-07 | Objektorientierte Struktur gegenüber VocaLearn 1.0 verbessern | Muss | `Vokabel` und `VocaLearnGUI` vorhanden |
| EZ-01 | Falsche Antworten innerhalb der GUI wiederholen | Soll | Implementiert |
| EZ-02 | Grafische Lernstatistik | Soll | CSV-Auswertung und GUI-Ansicht implementiert |
| EZ-03 | Benutzerprofil | Soll | Lokales Profil in `profil.json` implementiert |
| EZ-04 | XP- und Levelsystem | Soll | 10 XP pro richtiger Antwort, 100 XP pro Level |
| EZ-05 | Animierter Professor Voci | Kann | Canvas, Stimmungen und Blinkanimation implementiert |

# 2. Projektorganisation und Projektplanung

## Team und Verantwortlichkeiten

| Rolle | Zuständigkeit |
|---|---|
| Gemeinsame Projektleitung | Valentino und Erduan |
| Entwicklung und Verantwortung Vokabelverwaltung | Valentino |
| Entwicklung und Verantwortung Lernfunktionen, Statistik, Profil und Professor Voci | Erduan |
| Qualitätssicherung, Tests und Dokumentation | Beide |
| Projektbetreuung und Bewertung | Thomas Benz |

Die Zuständigkeiten wurden von beiden Projektmitgliedern bestätigt. Valentino verantwortet ausserdem GUI-Grundstruktur und Design sowie Hinzufügen, Anzeigen, Nummerierung, Speichern und Löschen. Erduan verantwortet Kategorie-Korrektur, Ein-Fenster-Navigation und die Lernintegration. Thomas Benz betreut und bewertet das Integrationsprojekt. Weitere Git-Beiträge sind im Projekttagebuch nach Commit-Verlauf aufgeführt.

## Arbeitspakete

| ID | Arbeitspaket | Verantwortung | Abhängigkeit |
|---|---|---|---|
| AP-01 | Bestehende Terminalanwendung und Datenhaltung prüfen | Beide | – |
| AP-02 | Grafische Oberfläche und Navigation erstellen | Valentino | AP-01 |
| AP-03 | Vokabelverwaltung integrieren | Valentino | AP-02 |
| AP-04 | Lernmodus sowie Sprach- und Niveaufilter integrieren | Erduan | AP-01, AP-02 |
| AP-05 | Statistik und Benutzerprofil ergänzen | Erduan | AP-04 |
| AP-06 | Professor Voci und Lernreaktionen integrieren | Erduan | AP-04 |
| AP-07 | Projektdokumentation nach HERMES führen | Beide | Laufend |
| AP-08 | Tests, Abnahme und Abschluss vorbereiten | Beide | AP-03–AP-07 |

## HERMES-Phasen

| Phase | Anwendung im Projekt | Entscheidungspunkt |
|---|---|---|
| Initialisierung | Ausgangslage, Auftrag, Umfang, Variante und Risiken festhalten | MS-01 Projektfreigabe |
| Konzept | Anforderungen, Architektur, Datenhaltung und Testfälle definieren | MS-02 Phasenfreigabe Konzept |
| Realisierung | GUI, Verwaltung, Lernen, Profil, Statistik und Professor Voci umsetzen | MS-10 Freigabe Realisierung |
| Einführung | Voraussetzungen, Start, Benutzung und Tests dokumentieren | MS-16 Freigabe Einführung |
| Abschluss | Zielerreichung, Übergabe, Lessons Learned und Präsentation vorbereiten | MS-21 Projektabschluss |

### Projektszenario

Für VocaLearn 2.0 wird das HERMES-Szenario «IT-Individualanwendung» verwendet. Dieses passt zur individuellen Weiterentwicklung einer bestehenden Python-Anwendung: Die bestehende Vokabel- und Datenlogik wird lokal mit Tkinter zu einer Desktop-GUI erweitert, wobei Konzeption, Entwicklung, Test und Dokumentation als zusammenhängendes Schulprojekt erfolgen.

### Vorgehensweise

Die Projektführung folgt einer hybriden Vorgehensweise. Die übergeordneten HERMES-Phasen strukturieren Initialisierung, Konzept, Realisierung, Einführung und Abschluss. Innerhalb dieses Rahmens erfolgt die Softwareentwicklung schrittweise und iterativ über prüfbare Arbeitspakete für GUI, Vokabelverwaltung, Lernfunktionen, Qualität und Dokumentation.

### Tailoring

HERMES wird für das Zweierteam und die begrenzte Projektkomplexität angepasst. Mehrere Rollen werden zusammengelegt; die Projektleitung bleibt gemeinsam, während Valentino und Erduan klar getrennte technische Zuständigkeiten haben. Die Projektdokumentation wird in dieser README.md gebündelt, und unnötige administrative Einzeldokumente werden nicht geführt. Die relevanten HERMES-Phasen, Entscheidungspunkte und Lieferergebnisse bleiben erhalten.

## Meilensteine

MS-03 bis MS-09 stammen aus Git-Daten, ohne rückwirkende Solltermine. MS-11 bis MS-15 wurden am 28.11.2026 abgeschlossen; MS-12 blieb mit dokumentierten Einschränkungen abgeschlossen. MS-01, MS-02, MS-10 und MS-16 wurden am 28.11.2026 intern bestätigt. MS-21 bleibt offen. Die übrigen Vorschlagstermine und die Präsentation am 15.01.2027 sind als geplant beziehungsweise bestätigt gekennzeichnet.

| ID | Beschreibung | Solltermin | Ist-Termin | Verantwortlichkeit | Status |
|---|---|---|---|---|---|
| MS-01 | Projektfreigabe (Initialisierung) | – | 28.11.2026 | Projektteam intern; Thomas Benz betreuend und bewertend | Intern bestätigt |
| MS-02 | Phasenfreigabe Konzept | – | 28.11.2026 | Projektteam intern; Thomas Benz betreuend und bewertend | Intern freigegeben |
| MS-03 | Projektbasis und Datenbestand vorhanden | – | 31.10.2026 | Beide | Erreicht |
| MS-04 | Erste GUI-Datei erstellt | – | 31.10.2026 | Valentino | Erreicht |
| MS-05 | GUI-Design verbessert | – | 31.10.2026 | Valentino | Erreicht |
| MS-06 | GUI-Vokabelverwaltung erweitert | – | 01.11.2026 | Valentino | Erreicht |
| MS-07 | Ein-Fenster-GUI und Lernintegration | – | 01.11.2026 | Erduan | Erreicht |
| MS-08 | Profil und XP-/Levelsystem integriert | – | 05.11.2026 | Erduan | Erreicht |
| MS-09 | Professor Voci integriert und animiert | – | 05.11.2026 | Erduan | Erreicht |
| MS-10 | Freigabe Realisierung | – | 28.11.2026 | Projektteam intern; Thomas Benz betreuend und bewertend | Intern freigegeben |
| MS-11 | Projektdokumentation vervollständigen | 13.12.2026 (Vorschlag) | 28.11.2026 | Beide | Abgeschlossen (vorgezogen) |
| MS-12 | Testphase durchführen und Ergebnisse dokumentieren | 20.12.2026 (Vorschlag) | 28.11.2026 | Beide | Abgeschlossen mit dokumentierten Einschränkungen |
| MS-13 | Technische Schwachstellen dokumentieren; keine Codekorrekturen im Umfang | 27.12.2026 (Vorschlag) | 28.11.2026 | Beide | Abgeschlossen (vorgezogen) |
| MS-14 | Persönliche Lessons Learned vervollständigen | 03.01.2027 (Vorschlag) | 28.11.2026 | Beide | Abgeschlossen (vorgezogen) |
| MS-15 | Abschliessende Qualitätskontrolle | 12.01.2027 (Vorschlag) | 28.11.2026 | Beide | Abgeschlossen (vorgezogen) |
| MS-16 | Freigabe Einführung | – | 28.11.2026 | Projektteam intern; Thomas Benz betreuend und bewertend | Intern freigegeben |
| MS-17 | Abschlusspräsentation erstellen | 07.01.2027 (Vorschlag) | – | Beide | Offen |
| MS-18 | Live-Demonstration testen | 10.01.2027 (Vorschlag) | – | Beide | Offen |
| MS-19 | Schriftliche Projektabgabe | 14.01.2027 | – | Beide | Offen |
| MS-20 | Abschlusspräsentation mit Live-Demonstration | 15.01.2027 | – | Beide | Offen |
| MS-21 | Projektabschluss | – | – | Projektteam intern; Thomas Benz betreuend und bewertend | Offen |

## HERMES-Freigaben

Die HERMES-Freigaben unterscheiden interne Teamentscheidungen von der abschliessenden formellen Abnahme. Thomas Benz betreut und bewertet das Projekt. Eine formelle Auftraggeberrolle ist nicht nachgewiesen.

| Entscheidungspunkt | Voraussetzung für die Freigabe | Entscheidungsverantwortlichkeit | Freigabestatus |
|---|---|---|---|
| MS-01 Projektfreigabe (Initialisierung) | Projektauftrag, Projektziele und Projektumfang sind festgehalten. | Intern: Valentino und Erduan bestätigen gemeinsam. | Am 28.11.2026 intern bestätigt; keine formelle Freigabe durch den Dozenten. |
| MS-02 Phasenfreigabe Konzept | Funktionale und nichtfunktionale Anforderungen, Softwarearchitektur, Datenhaltung und ISDS-Konzept sind dokumentiert und geprüft. | Intern: Valentino und Erduan geben gemeinsam frei. | Am 28.11.2026 intern freigegeben; keine formelle Freigabe durch den Dozenten. |
| MS-10 Freigabe Realisierung | Technische Umsetzung ist abgeschlossen; dokumentierte Testergebnisse und bekannte technische Einschränkungen sind berücksichtigt. | Intern: Valentino und Erduan geben gemeinsam frei. | Am 28.11.2026 intern freigegeben; keine formelle Freigabe durch den Dozenten. |
| MS-16 Freigabe Einführung | Anwendung, Benutzeranleitung und Projektdokumentation sind für die Einführung bereit. | Intern: Valentino und Erduan geben gemeinsam frei. | Am 28.11.2026 intern freigegeben; abschliessende formelle Abnahme steht aus. |
| MS-21 Projektabschluss | Schriftliche Abgabe, Abschlusspräsentation, Projektübergabe, dokumentierte Zielerreichung und formelle Abnahme müssen abgeschlossen sein. | Intern: Valentino und Erduan bestätigen die Vollständigkeit. Bewertung: Thomas Benz. | Offen bis zum tatsächlichen Projektabschluss. |

# 3. HERMES 2022 – Initialisierung

## Projektauftrag

VocaLearn 1.0 ist die Python-basierte Terminalanwendung. Wir entwickeln sie im bewilligten Integrationsprojekt zu einer bedienungsfreundlichen Desktopanwendung weiter. Der Umfang umfasst lokale Vokabeldaten (JSON), Lernstatistik (CSV), Profil (JSON), GUI und weiterhin verfügbares Terminalprogramm.

**Problem und Nutzen:** Die Terminalbedienung bietet weniger Übersicht. Die GUI vereint Vokabelverwaltung, Lernen, Rückmeldungen und Fortschritt in einem Hauptfenster.

**Organisation:** Betreuender und bewertender Dozent Thomas Benz; Projektteam Valentino und Erduan. Valentino verantwortet primär die GUI-Vokabelverwaltung, Erduan primär die Lernintegration.

**Lieferergebnisse:** Projektplanung mit Meilensteinen, Projektdokumentation, Projekttagebuch und Lessons Learned. Die Abschlusspräsentation wird separat mit PowerPoint erstellt; sie findet am 15.01.2027 vor der Klasse statt, dauert 15–20 Minuten und umfasst eine Live-Demonstration. Die schriftlichen Unterlagen werden mindestens 24 Stunden vor dem letzten Unterrichtsblock, spätestens am 14.01.2027, eingereicht.

## Variantenanalyse und Entscheid

Die folgende Varianten- und Nutzwertanalyse dokumentiert die Lösungsbewertung des Projektteams.

| Variante | Qualitative Einordnung |
|---|---|
| Terminal fortführen | Hohe Wiederverwendung und geringer Aufwand, aber nur mittlere Benutzerfreundlichkeit |
| Tkinter-Desktopanwendung | Gute Benutzerfreundlichkeit, hohe Wiederverwendung und angemessene Komplexität für ein Zweierteam |
| Webanwendung | Potenziell sehr gute Benutzerfreundlichkeit, aber höherer Aufwand, mehr Risiken und zusätzlicher Webtechnikbedarf |

### Nutzwertanalyse

Bewertungsskala: 1 = sehr schlecht, 2 = schlecht, 3 = mittel, 4 = gut, 5 = sehr gut.

Der gewichtete Nutzwert ergibt sich aus «Bewertung × Gewichtung»; der Gesamtnutzwert ist die Summe aller gewichteten Einzelbewertungen. Maximal sind 5.00 Punkte erreichbar.

| Kriterium | Gewichtung | Terminal fortführen | Tkinter-Desktopanwendung | Webanwendung |
|---|---:|---:|---:|---:|
| Entwicklungsaufwand | 20 % | 5 | 4 | 2 |
| Benutzerfreundlichkeit | 30 % | 2 | 4 | 5 |
| Wiederverwendung | 20 % | 5 | 5 | 2 |
| Komplexität und Risiko | 10 % | 5 | 4 | 2 |
| Lokale Nutzung | 10 % | 5 | 5 | 3 |
| Eignung für Zweierteam | 10 % | 4 | 5 | 2 |
| Gesamtnutzwert | 100 % | **4.00** | **4.40** | **3.00** |

Die Einzelwerte ergeben sich wie folgt:

| Variante | Berechnung |
|---|---|
| Terminal fortführen | 5 × 20 % + 2 × 30 % + 5 × 20 % + 5 × 10 % + 5 × 10 % + 4 × 10 % = **4.00** |
| Tkinter-Desktopanwendung | 4 × 20 % + 4 × 30 % + 5 × 20 % + 4 × 10 % + 5 × 10 % + 5 × 10 % = **4.40** |
| Webanwendung | 2 × 20 % + 5 × 30 % + 2 × 20 % + 2 × 10 % + 3 × 10 % + 2 × 10 % = **3.00** |

**Entscheid:** Die Tkinter-Desktopanwendung erreicht mit 4.40 den höchsten Gesamtnutzwert vor Terminal (4.00) und Web (3.00). Sie wiederverwendet bestehende Python-Komponenten, bietet eine gute Benutzerfreundlichkeit und ist mit klar getrennten Zuständigkeiten gut für das Zweierteam geeignet.

## Risikobewertung

Valentino und Erduan bestätigten Bewertungen und erwartete Restrisiken am 28.11.2026. Eintrittswahrscheinlichkeit (E) und Auswirkung (A): niedrig = 1, mittel = 2, hoch = 3. Risikowert = E × A; 1–2 niedrig, 3–4 mittel, 6–9 hoch. Der Wert 5 kommt bei dieser Skala nicht vor.

| Auswirkung ↓ / Eintritt → | Niedrig (1) | Mittel (2) | Hoch (3) |
|---|---|---|---|
| Hoch (3) | 3: R-05 | 6: R-01 | 9: R-07 |
| Mittel (2) | 2: R-02 | 4: R-03, R-04, R-06 | 6 |
| Niedrig (1) | 1: R-08 | 2 | 3 |

| ID | Risiko | E | A | Wert | Gegenmassnahmen: umgesetzt / Zukunftspotenzial | Verantwortung |
|---|---|---:|---:|---:|---|---|
| R-01 | Ungültiges JSON verhindert das Laden der Vokabeln | 2 | 3 | 6, hoch | Umgesetzt: Profil-JSON erhält bei ungültigen Werten Standardwerte. Zukunftspotenzial: Vokabel-JSON validieren und Fehler verständlich melden; im aktuellen Umfang keine Codekorrektur. | Beide |
| R-02 | Profil- oder Statistikdaten werden überschrieben oder verändert | 1 | 2 | 2, niedrig | Umgesetzt: Automatisierte Schreib-/Löschtests nutzten isolierte temporäre Daten; Produktivdaten blieben unberührt. Zukunftspotenzial: Backups und Prüfung von Schreibfehlern. | Erduan |
| R-03 | Zu wenige unterschiedliche Antworten für Multiple Choice | 2 | 2 | 4, mittel | Umgesetzt: GUI verwendet unterschiedliche verfügbare Antworten; Antwortoptionen mit isolierten Testdaten geprüft. Zukunftspotenzial: CLI absichern und bei zu wenigen Optionen hinweisen. | Erduan |
| R-04 | Python-/Tkinter-Versionen verursachen Startprobleme | 2 | 2 | 4, mittel | Umgesetzt: Entwicklung unter Windows; die Anwendung wurde am 28.11.2026 zusätzlich manuell auf einem MacBook getestet und funktionierte einwandfrei. Für den MacBook-Test sind keine Python-/Tkinter-Versionen dokumentiert. | Beide |
| R-05 | Lokale JSON-/CSV-Dateien gehen verloren, werden beschädigt oder überschrieben | 1 | 3 | 3, mittel | Dokumentierte organisatorische Massnahme: bestehende Daten vor Änderungen oder Übernahmen sichern. Keine automatische Backup- und Wiederherstellungsfunktion umgesetzt. | Beide |
| R-06 | Änderungen führen zu Merge-Konflikten oder überschreiben Arbeit | 2 | 2 | 4, mittel | Umgesetzt: Versionsverwaltung mit Git und GitHub. Zukunftspotenzial: Änderungen weiterhin klein halten und vor grösseren Anpassungen abgleichen. | Beide |
| R-07 | Tests werden nicht durchgeführt oder nicht nachvollziehbar protokolliert | 3 | 3 | 9, hoch | Umgesetzt: Testprotokoll mit 27 Fällen, Umgebung, Datum, Erwartung und tatsächlichem Ergebnis; automatisierte Prüfungen mit isolierten Daten. Stand: 21 vollständige Prüfungen bestanden, 1 manuelle Prüfung bestanden, 2 statische Prüfungen bestanden, 2 Teilprüfungen bestanden und 1 nicht bestanden. | Beide |
| R-08 | Unverschlüsselte lokale Daten enthalten einen Profilnamen | 1 | 1 | 1, niedrig | Umgesetzt: Name auf 20 Zeichen begrenzt; keine weiteren persönlichen Angaben. Zukunftspotenzial: Hinweis, keine unnötigen persönlichen Daten einzutragen. | Beide |

**Erwartete Restrisiken nach Umsetzung der vorgeschlagenen Gegenmassnahmen** (keine bereits erreichte Risikoreduktion):

| ID | E | A | Wert / Bewertung | Verbleibendes Risiko |
|---|---:|---:|---|---|
| R-01 | 2 | 2 | 4, mittel | Unerwartete Datenfehler bleiben möglich. |
| R-02 | 1 | 1 | 1, niedrig | Sicherung und isolierte Tests senken, beseitigen aber nicht alle Schreibfehler. |
| R-03 | 1 | 2 | 2, niedrig | Grenzfälle können trotz Absicherung auftreten. |
| R-04 | 1 | 2 | 2, niedrig | Lokale Installationsunterschiede bleiben möglich. |
| R-05 | 1 | 2 | 2, niedrig | Backups verhindern Datenverlust nicht vollständig. |
| R-06 | 1 | 2 | 2, niedrig | Abstimmungsfehler können weiterhin Konflikte auslösen. |
| R-07 | 2 | 2 | 4, mittel | Dokumentation hängt von vollständiger Testausführung ab. |
| R-08 | 1 | 1 | 1, niedrig | Lokale Daten können bei Gerätezugriff eingesehen werden. |

# 4. HERMES 2022 – Konzept

## Funktionale Anforderungen

Status «Implementiert» bezieht sich auf den Quellcode; die Testspalte verweist auf Kapitel 6.

| ID | Priorität | Anforderung und Akzeptanzkriterium | Status | Test |
|---|---|---|---|---|
| FA-01 | Muss | Hauptmenü öffnet Profil, Verwaltung, Lernen und Statistik. | Implementiert | TF-01 |
| FA-02 | Muss | Frage, Antwort, Sprache und Niveau hinzufügen; Eintrag erscheint in Liste und JSON. | Implementiert | TF-02 |
| FA-03 | Muss | Leere Frage/Antwort wird nicht gespeichert. | Implementiert | TF-03 |
| FA-04 | Muss | Gleiches Vokabelpaar derselben Sprache und desselben Niveaus wird nicht doppelt gespeichert. | Implementiert | TF-04 |
| FA-05 | Muss | Tabelle zeigt Nr., Vokabel, Übersetzung, Kategorie (Sprache) und Niveau. | Implementiert | TF-05 |
| FA-06 | Muss | Löschen entfernt nach Bestätigung den Eintrag; Abbruch erhält ihn. | Implementiert | TF-06 |
| FA-07 | Muss | Lernrunde enthält nur die gewählte Sprache und das gewählte Niveau. | Implementiert | TF-07 |
| FA-08 | Muss | 5, 10 oder alle Fragen wählen; Anzahl wird auf Bestand begrenzt. | Implementiert | TF-08 |
| FA-09 | Muss | Normalmodus zeigt Texteingabe, Multiple Choice Antwortoptionen. | Implementiert | TF-09 |
| FA-10 | Muss | Antwortprüfung zeigt Richtig/Falsch; Gross-/Kleinschreibung wird ignoriert. | Implementiert | TF-10 |
| FA-11 | Soll | Falsch beantwortete Vokabeln können wiederholt werden. | Implementiert | TF-11 |
| FA-12 | Muss | Ergebnis zeigt richtige, falsche Antworten und passende Trefferquote. | Implementiert | TF-12 |
| FA-13 | Soll | Eine abgeschlossene ursprüngliche Runde erzeugt genau eine CSV-Zeile. | Implementiert | TF-13 |
| FA-14 | Soll | GUI zeigt Einzelrunden und Summen der Lernstatistik. | Implementiert | TF-14 |
| FA-15 | Soll | Profilname, XP, Lernrunden und richtige Antworten bleiben nach Neustart erhalten. | Implementiert | TF-15 |
| FA-16 | Soll | Je 100 XP beginnt ein neues Level ab Level 1. | Implementiert | TF-16 |
| FA-17 | Kann | Professor Voci zeigt Nachricht und passende Stimmung in Lernansichten. | Implementiert | TF-17 |
| FA-18 | Muss | CLI ist unabhängig ausführbar und nutzt dieselbe Vokabeldatei. | Implementiert | TI-01 |
| FA-19 | Muss | `Vokabel` und `VocaLearnGUI` bilden die objektorientierten Klassenmodule. | Implementiert | TS-03 |
| FA-20 | Muss | JSON-Vokabeln bleiben nach Neustart erhalten. | Implementiert | TI-02 |

## Nichtfunktionale Anforderungen

| ID | Priorität | Anforderung und Akzeptanzkriterium | Status | Test |
|---|---|---|---|---|
| NF-01 | Muss | Lokal mit Python und Tkinter, ohne weitere Drittanbieterpakete, startbar. | Implementiert | TS-01 |
| NF-02 | Muss | JSON-Daten bleiben nach Neustart vorhanden. | Implementiert | TI-02 |
| NF-03 | Soll | Navigation bleibt in einem übersichtlichen Hauptfenster. | Implementiert | TU-01 |
| NF-04 | Soll | Fehlerhafte Eingaben erhalten verständliche Rückmeldung. | Implementiert | TU-02 |
| NF-05 | Soll | Datendateien werden relativ zu Modulen bzw. über absolute Pfade adressiert. | Teilweise implementiert | TP-01 |
| NF-06 | Soll | Kein Netzwerkdienst für Datenzugriff erforderlich. | Implementiert | TS-02 |
| NF-07 | Soll | Tests verwenden temporäre Daten oder Kopien, nicht Produktivdaten. | Im Testverfahren umgesetzt | TN-01 |
| NF-08 | Soll | Fehlerhafte lokale Daten werden kontrolliert behandelt. | Teilweise implementiert; Fehlerbehandlung für Vokabel-JSON fehlt | TG-01 |
| NF-09 | Soll | Vokabelmodell und GUI-Klasse sind in getrennten Klassenmodulen abgegrenzt. | Implementiert | TS-03 |

**Zuordnung der bestätigten Muss-Ziele:** MZ-01 → FA-01; MZ-02 → FA-02–FA-06; MZ-03 → FA-07; MZ-04 → FA-08–FA-09; MZ-05 → FA-10–FA-12; MZ-06 → FA-20/NF-02; MZ-07 → FA-19/NF-09.

## Systemkontext

```mermaid
flowchart LR
    L[Lernende] -->|Eingaben| GUI[VocaLearn-GUI]
    P[Benutzende] -->|Befehle| CLI[Terminalprogramm]
    GUI -->|Lesen/Schreiben| VD[vocalearn_data.json]
    CLI -->|Lesen/Schreiben| VD
    GUI --> PD[profil.json]
    GUI --> CS[lernstatistik.csv]
    CLI --> CS
```

## ISDS-Konzept – Informationssicherheit und Datenschutz

Die Schutzbedarfsanalyse dient der projektbezogenen Einordnung der vorhandenen Daten. Die Daten umfassen Vokabeln, Lernstatistiken und einen Profilnamen mit XP- und Lernwerten. Für den schulischen Vokabeltrainer werden die Schutzziele insgesamt mit «normal» bewertet; die Folgen eines Verlusts oder einer unbefugten Sichtbarkeit bleiben begrenzt.

| Schutzziel | Schutzbedarf | Begründung | Umgesetzte Massnahmen |
|---|---|---|---|
| Vertraulichkeit | Normal | Die lokalen Daten enthalten keinen zwingend vertraulichen Inhalt; allenfalls ist der frei eingegebene Profilname personenbeziehbar. | Keine externe Datenübertragung; der verfügbare Geräteschutz hängt von der Konfiguration des Betriebssystems ab. |
| Integrität | Normal | Falsche oder beschädigte Lern- oder Vokabeldaten beeinträchtigen das Lernerlebnis, führen aber nicht zu schwerwiegenden Folgen. | Eingabevalidierung und Duplikatprüfung bei Vokabeln; Löschbestätigung; Versionsverwaltung mit Git und GitHub. |
| Verfügbarkeit | Normal | Datenverlust oder Ausfall ist für die lokale Anwendung störend, kann aber durch erneute Eingaben oder lokale Sicherungen kompensiert werden. | Lokale JSON-/CSV-Datenhaltung und isolierte Testdaten verhindern Eingriffe in Produktivdaten während der Tests. |

Die Anwendung überträgt keine Daten über ein Netzwerk und verwendet keine Cloud-Synchronisation. Gespeichert werden Vokabeldaten in `vocalearn_data.json`, der Profilname sowie XP, Lernrunden und richtige Antworten in `profil.json` sowie Lernstatistiken in `lernstatistik.csv`. Zur Datenminimierung wird empfohlen, nur einen Pseudonymnamen zu verwenden. Eine integrierte Benutzeranmeldung und Verschlüsselung sind nicht vorhanden. Der Zugriffsschutz wird nicht durch VocaLearn gewährleistet, sondern hängt vom Betriebssystem und dessen Konfiguration ab. Persönliche Profildaten sollen nicht ins GitHub-Repository veröffentlicht werden.

Empfohlene Massnahmen sind insbesondere regelmässige lokale Backups, die Sicherung vor grösseren Änderungen oder Datenübernahmen und die Prüfung beziehungsweise Absicherung fehlerhafter Vokabel-JSON-Daten. Dies sind organisatorische Empfehlungen; VocaLearn besitzt keine automatische Backup- oder Wiederherstellungsfunktion. Sie sind von den bereits umgesetzten Eingabeprüfungen, Löschbestätigungen, isolierten Tests und der Versionsverwaltung zu unterscheiden. Git und GitHub dienen der Versionierung des Quellcodes und ersetzen kein vollständiges Backup der Benutzerdaten. Die bestehende [Risikoanalyse](#risikobewertung) sowie die dokumentierten technischen Einschränkungen in Kapitel 5 bleiben massgeblich; insbesondere sind R-01, R-02, R-05 und R-08 als Restrisiken relevant.

## Softwarearchitektur

```mermaid
flowchart TD
    GUI[gui.py: VocaLearnGUI] --> DB[datenbank.py]
    GUI --> V[vokabel.py: Vokabel]
    GUI --> P[professor.py]
    CLI[vocalearn.py] --> DB
    CLI --> V
    DB --> JSON[vocalearn_data.json]
    GUI --> PROFIL[profil.json]
    GUI --> CSV[lernstatistik.csv]
    CLI --> CSV
```

## Klassendiagramm

```mermaid
classDiagram
    class Vokabel {
        +String frage
        +String antwort
        +String kategorie
        +String niveau
        +pruefe_antwort(eingabe) bool
        +in_dictionary_umwandeln() dict
    }
    class VocaLearnGUI {
        +fenster
        +inhalt
        +profil
        +hauptmenue()
        +profil_anzeigen()
        +vokabelverwaltung()
        +vokabel_hinzufuegen()
        +vokabeln_anzeigen()
        +vokabel_loeschen()
        +lernen_info()
        +lernrunde_starten()
        +frage_anzeigen()
        +antwort_pruefen()
        +ergebnis_anzeigen()
        +fehler_wiederholen()
        +statistik_info()
        +starten()
    }
    VocaLearnGUI --> Vokabel : Antwortprüfung
```

## Ablauf einer Lernrunde

```mermaid
flowchart TD
    A[Filter und Modus wählen] --> B[JSON laden und filtern]
    B --> C{Passende Vokabeln?}
    C -->|Nein| D[Hinweis]
    C -->|Ja| E[Zufällige Auswahl]
    E --> F[Frage und Antwortmodus anzeigen]
    F --> G[Antwort prüfen und zählen]
    G --> H{Weitere Fragen?}
    H -->|Ja| F
    H -->|Nein| I[Ergebnis anzeigen]
    I --> J{Falsche Antworten?}
    J -->|Ja| K[Wiederholung anbieten]
    J -->|Nein| L[Neue Runde oder Statistik]
```

## Ablauf der Vokabelverwaltung

```mermaid
flowchart TD
    A[Verwaltung öffnen] --> B{Aktion}
    B -->|Hinzufügen| C[Eingaben erfassen]
    C --> D{Eingaben gültig?}
    D -->|Nein| E[Fehlermeldung]
    D -->|Ja| F[JSON laden und Duplikat prüfen]
    F --> G{Duplikat?}
    G -->|Ja| H[Duplikatmeldung]
    G -->|Nein| I[Hinzufügen und speichern]
    B -->|Anzeigen| J[Tabelle anzeigen]
    B -->|Löschen| K[Eintrag wählen und bestätigen]
    K --> L[Entfernen und speichern]
```

## Architektur, Daten und Datenschutz

| Modul / Datei | Aufgabe / Daten |
|---|---|
| `gui.py` | GUI-Einstieg, Navigation, Verwaltung, Lernen, Profil und Statistik |
| `vocalearn.py` | Separater CLI-Einstieg und Lernablauf |
| `datenbank.py` | `lade_vokabeln()`, `speichere_vokabeln()` |
| `vokabel.py` | `Vokabel`: Felder, Antwortvergleich, Dictionary-Konvertierung |
| `professor.py` | `professor_anzeigen()` und Blinkanimation |
| `vocalearn_data.json` | Liste mit `frage`, `antwort`, `kategorie`, `niveau` |
| `profil.json` | `name`, `xp`, `lernrunden`, `richtige_antworten` |
| `lernstatistik.csv` | `Richtig`, `Falsch`, `Trefferquote` |

`Vokabel` kapselt Daten und Antwortprüfung; `VocaLearnGUI` bündelt Fenster, Navigation und Lernzustand. GUI und CLI teilen Vokabelmodell und JSON-Funktionen. Das Profil nutzt die GUI. Die GUI schreibt die Statistik relativ zu `gui.py`, die CLI relativ zum aktuellen Arbeitsverzeichnis; ein abweichender Startordner kann eine zweite CSV erzeugen.

Es gibt keine Netzwerkübertragung, Anmeldung, Rechteverwaltung oder Verschlüsselung. JSON-/CSV-Dateien sind lokal und lesbar; Profilangaben sollten auf das Nötige beschränkt bleiben. Tkinter bildet die Oberfläche mit einem Hauptfenster, austauschbaren Ansichten, Tabellen, Auswahlfeldern und Fortschrittsanzeige.

# 5. HERMES 2022 – Realisierung

Die GUI wird über `VocaLearnGUI` in `gui.py` gestartet. Die Klasse verwaltet Hauptfenster und Lernzustand; `Vokabel` und die Funktionen aus `datenbank.py` werden wiederverwendet. `professor.py` zeichnet den Lernbegleiter. Es werden Python-Standardbibliotheken (`tkinter`, `json`, `csv`, `random`, `os`) genutzt; eine `requirements.txt` besteht nicht.

| Funktion | Umsetzung |
|---|---|
| Navigation | Ein Hauptfenster mit Ansichten für Profil, Vokabeln, Lernen und Statistik |
| Vokabelverwaltung | Hinzufügen, Anzeigen, Löschen; feste Sprach-/Niveauauswahl, Leerfeld- und Duplikatprüfung, nummerierte Tabelle und Löschbestätigung |
| Lernen | Englisch/Französisch, B1/B2, 5/10/alle Fragen; Freitext oder Multiple Choice; zufällige Auswahl, Antwortprüfung unabhängig von Gross- und Kleinschreibung und Feedback |
| Wiederholung | Falsch beantwortete Vokabeln erneut abfragen; keine zusätzlichen XP oder Statistikzeile |
| Statistik | CSV-Eintrag pro ursprünglicher Lernrunde; GUI zeigt Einzelwerte und Summen, jedoch keine Zeit-/Sprach-/Niveaudaten |
| Profil | Name bis 20 Zeichen; XP, Lernrunden und richtige Antworten in `profil.json`; 10 XP pro richtiger Antwort, 100 XP pro Level |
| Professor Voci | Tkinter-Canvas, Sprechblase, neutrale/glückliche/nachdenkliche Stimmung und Blinkanimation mit Aufräumen beim Zerstören |
| CLI | Weiterhin separat verfügbar; teilt Vokabeldaten und Klasse mit der GUI |

**Akzeptierte technische Einschränkungen:** `datenbank.py` fängt ungültiges Vokabel-JSON nicht vollständig ab; Dateischreibfehler können bis zur GUI durchschlagen. Die CLI kann bei weniger als drei unterschiedlichen Multiple-Choice-Antworten durch `random.sample()` einen `ValueError` auslösen. Diese Punkte sind dokumentiert; weitere Codeänderungen sind im aktuellen Projektumfang nicht vorgesehen.

# 6. HERMES 2022 – Einführung

## Voraussetzungen, Installation und Start

Die Entwicklung erfolgte ausschliesslich unter Windows. Am 28.11.2026 wurde die aktuelle Anwendung zusätzlich manuell auf einem MacBook getestet und funktionierte einwandfrei. Für diesen Test sind keine Python- oder Tkinter-Versionen dokumentiert. Für die Nutzung werden Windows oder macOS mit grafischer Desktopumgebung, Python und Tkinter sowie Schreibzugriff auf den Projektordner benötigt. Es gibt keinen Installer und keine zusätzlichen Drittanbieterpakete.

Repository bereitstellen, Python/Tkinter installieren und aus dem Repository-Hauptordner starten:

**Windows (PowerShell)**

```powershell
cd .\VocaLearn-main
python gui.py
```

Alternativ mit Python Launcher: `py gui.py`.

**macOS (Terminal)**

```bash
cd VocaLearn-main
python3 gui.py
```

CLI-Start im Projektordner: Windows `python vocalearn.py`, macOS `python3 vocalearn.py`.

## Benutzeranleitung

1. GUI starten und im Hauptmenü **Vokabeln verwalten** wählen.
2. Frage, Antwort, Sprache und Niveau hinzufügen; Tabelle zeigt Einträge, Löschen verlangt Bestätigung.
3. **Lernen starten** wählen, Filter, Anzahl und Modus festlegen.
4. Antwort eingeben oder Option wählen; Feedback und nächste Frage durchgehen.
5. Ergebnis, Wiederholung falscher Antworten, **Lernstatistiken** und **Mein Profil** aufrufen.
6. Vokabeln, Profil und Statistik liegen lokal in den beschriebenen JSON-/CSV-Dateien.

## Datenmigration und Datenübernahme

Die Vokabeldaten sind zwischen VocaLearn 1.0 und 2.0 strukturell kompatibel, wenn die ältere Datenquelle dieselben Felder `frage`, `antwort`, `kategorie` und `niveau` als JSON enthält. Sowohl `datenbank.py` als auch die GUI verwenden diese Struktur direkt für `vocalearn_data.json`; bei passender Struktur ist daher keine separate Konvertierung notwendig. Eine durchgeführte Datenübernahme ist nicht nachgewiesen.

Bestehende Lernstatistiken werden in der vorhandenen CSV weitergeführt oder in der GUI ausgewertet, sofern die Spaltenstruktur kompatibel ist. Das Benutzerprofil mit Name, XP, Lernrunden und richtigen Antworten ist in VocaLearn 2.0 neu und kann nicht aus VocaLearn 1.0 übernommen werden. Vor jeder Übernahme ist die bestehende JSON-/CSV-Datenbasis als dokumentierte organisatorische Massnahme manuell zu sichern. Diese Empfehlung ist keine implementierte automatische Backup- oder Wiederherstellungsfunktion.

## Benutzereinführung und Schulung

Die vorhandene Benutzeranleitung bildet die Grundlage für die selbstständige Nutzung der übersichtlichen Benutzeroberfläche. Die Einführung und Demonstration sind im Rahmen der Abschlusspräsentation mit Live-Demonstration geplant; eine zusätzliche umfangreiche Benutzerschulung ist aufgrund des kleinen Projektumfangs nicht vorgesehen. Die Live-Demonstration am 15.01.2027 bleibt geplant.

## Testkonzept und Testprotokoll

Valentino und Erduan tragen gemeinsam die Verantwortung für die Qualitätssicherung. GitHub Copilot wurde als technisches Hilfsmittel zur automatisierten Testdurchführung eingesetzt. Die automatisierten Ergebnisse ersetzen keine dokumentierten manuellen Prüfungen.

Die dokumentierte Testphase fand am 28.11.2026 statt. Geprüft wurden Funktions-, Integrations-, System-, Negativ- und Grenzfälle; Schreib-/Löschtests verwendeten ausschliesslich temporäre Daten. Frühere Modul- oder Unit-Testläufe sind nicht nachgewiesen.

Das Testprotokoll ist erstellt. Am 28.11.2026 wurden 27 Testfälle dokumentiert: **21 vollständige Prüfungen bestanden, 1 manuelle Prüfung bestanden, 2 statische Prüfungen bestanden, 2 Teilprüfungen bestanden und 1 nicht bestanden**. Der nicht bestandene JSON-Test schränkt die Testabdeckung ein; er ist als technische Einschränkung dokumentiert und keine offene Dokumentationsarbeit.

| Test-ID | Anforderung | Test / erwartetes Ergebnis | Tatsächliches Ergebnis | Datum / Umgebung / Durchführung | Status |
|---|---|---|---|---|---|
| TF-01 | FA-01 | GUI und Hauptmenüansichten öffnen | Hauptmenü, Verwaltung, Lernen, Statistik und Profil in isolierter Tkinter-GUI aufrufbar | 28.11.2026; Windows 10, Python 3.13.14, Tk 8.6.15; Automatisierte Prüfung | Vollständige Prüfung bestanden |
| TF-02 | FA-02 | Gültige Vokabel hinzufügen, speichern und in der GUI-Tabelle anzeigen | Mit isolierten Daten hinzugefügt: «Isoliertes Wort/isolated word/Englisch/B1» wurde gespeichert und in Zeile 1 der grafischen Tabelle angezeigt. | 28.11.2026; Windows 10, Python 3.13.14, Tk 8.6.15; Automatisierte Prüfung | Vollständige Prüfung bestanden |
| TF-03 | FA-03 | Leere Frage/Antwort abweisen | Kein Eintrag; Meldung «Bitte beide Eingabefelder ausfüllen» | 28.11.2026; gleiche Umgebung; Automatisierte Prüfung | Vollständige Prüfung bestanden |
| TF-04 | FA-04 | Duplikat erfassen | «Hund/dog/Englisch/B1» wurde abgewiesen; Bestand unverändert | 28.11.2026; gleiche Umgebung; Automatisierte Prüfung | Vollständige Prüfung bestanden |
| TF-05 | FA-05 | Nummerierte Tabelle auf Kategorie/Sprache und Niveau prüfen | 7 Zeilen, Spalten Nr., Vokabel, Übersetzung, Kategorie, Niveau | 28.11.2026; gleiche Umgebung; Automatisierte Prüfung | Vollständige Prüfung bestanden |
| TF-06 | FA-06 | Löschen abbrechen und bestätigen | Abbruch erhielt 7 Einträge; bestätigtes Löschen reduzierte auf 6 | 28.11.2026; gleiche Umgebung; Automatisierte Prüfung | Vollständige Prüfung bestanden |
| TF-07 | FA-07 | Sprache-/Niveaufilter | Runde Englisch/B1 enthielt 5 ausschliesslich passende Vokabeln | 28.11.2026; gleiche Umgebung; Automatisierte Prüfung | Vollständige Prüfung bestanden |
| TF-08 | FA-08 | 5 Fragen bei kleinerem Bestand wählen | 1 passende französische Vokabel ergab eine Frage | 28.11.2026; gleiche Umgebung; Automatisierte Prüfung | Vollständige Prüfung bestanden |
| TF-09 | FA-09 | Normal- und Multiple-Choice-Modus starten | Normalmodus zeigte Texteingabe; Multiple Choice vier Optionen (eine richtige, drei unterschiedliche falsche). CLI-Grenzfall bleibt bekannt. | 28.11.2026; Windows 10, Python 3.13.14, Tk 8.6.15; Automatisierte Prüfung | Vollständige Prüfung bestanden |
| TF-10 | FA-10 | Richtige/falsche Antwort prüfen | `Vokabel.pruefe_antwort()` akzeptierte `dog`/`DOG`; richtige und falsche GUI-Antwort lösten passendes Feedback aus. | 28.11.2026; Windows 10, Python 3.13.14, Tk 8.6.15; Automatisierte Prüfung | Vollständige Prüfung bestanden |
| TF-11 | FA-11 | Falsche Antwort wiederholen | Testvokabel in Wiederholung übernommen, Modus aktiv, Frageindex 0 | 28.11.2026; gleiche Umgebung; Automatisierte Prüfung | Vollständige Prüfung bestanden |
| TF-12 | FA-12 | Ergebniswerte prüfen | GUI zeigte 9 richtig, 1 falsch, 90.0 % | 28.11.2026; gleiche Umgebung; Automatisierte Prüfung | Vollständige Prüfung bestanden |
| TF-13 | FA-13 | CSV-Eintrag anfügen | Isolierte CSV mit Kopfzeile und genau einer Datenzeile erstellt | 28.11.2026; gleiche Umgebung; Automatisierte Prüfung | Vollständige Prüfung bestanden |
| TF-14 | FA-14 | GUI-Statistikansicht prüfen | Zwei isolierte Runden angezeigt; Summen: 7 richtig, 1 falsch, 87.5 %; beide Tabellenzeilen sichtbar. | 28.11.2026; Windows 10, Python 3.13.14, Tk 8.6.15; Automatisierte Prüfung | Vollständige Prüfung bestanden |
| TF-15 | FA-15 | Profilwerte speichern und erneut laden | Isoliertes Profil in neuer GUI-Instanz vollständig geladen: Name, 150 XP, 7 Lernrunden, 42 richtige Antworten. | 28.11.2026; Windows 10, Python 3.13.14, Tk 8.6.15; Automatisierte Prüfung | Vollständige Prüfung bestanden |
| TF-16 | FA-16 | XP-/Levelgrenzen prüfen | 100, 150, 200 XP ergaben Level 2, 2, 3 | 28.11.2026; gleiche Umgebung; Automatisierte Prüfung | Vollständige Prüfung bestanden |
| TF-17 | FA-17 | Professor Voci in allen Stimmungen | Neutrale, fröhliche und nachdenkliche Darstellung durch korrekte/falsche Antwort ausgelöst und im Canvas geprüft; gleiches Hauptfenster beibehalten. | 28.11.2026; Windows 10, Python 3.13.14, Tk 8.6.15; Automatisierte Prüfung | Vollständige Prüfung bestanden |
| TI-01 | FA-18 | GUI und CLI auf derselben Vokabeldatei | Gemeinsame Datenbankfunktionen lasen dieselbe isolierte JSON-Datei; ein vollständiger GUI-CLI-End-to-End-Test ist nicht dokumentiert. | 28.11.2026; Windows 10, Python 3.13.14, Tk 8.6.15; Automatisierte Prüfung | Teilprüfung bestanden |
| TI-02 | FA-20, NF-02 | JSON speichern, Anwendung vollständig neu starten und Daten erneut laden | Nach vollständigem GUI-Neustart in isolierter Kopie war «Isoliertes Wort/isolated word/Englisch/B1» weiterhin in der Vokabelliste vorhanden. | 28.11.2026; Windows 10, Python 3.13.14, Tk 8.6.15; Automatisierte Prüfung | Vollständige Prüfung bestanden |
| TS-01 | NF-01 | Start auf Windows und macOS | GUI unter Windows gestartet; zusätzlich am 28.11.2026 manuell von Valentino auf einem MacBook getestet und funktionierte einwandfrei. | 28.11.2026; Windows 10, Python 3.13.14, Tk 8.6.15; Windows: Automatisierte Prüfung; macOS: manuelle Prüfung durch Valentino | Vollständige Prüfung bestanden |
| TS-02 | NF-06 | Netzwerkabhängigkeit prüfen | Quellcodeprüfung fand keine Netzwerkbibliothek oder HTTP-Aufrufe in den relevanten Modulen | 28.11.2026; Quellcodeprüfung; Automatisierte Prüfung | Statische Prüfung bestanden |
| TS-03 | FA-19, NF-09 | Klassen und Modulgrenzen prüfen | Quellcodeprüfung und Importprüfung bestätigten `Vokabel`, `VocaLearnGUI`, Datenbank- und Professor-Funktionen; keine vollständige Laufzeittestreihe für alle Modulgrenzen dokumentiert. | 28.11.2026; Windows 10, Python 3.13.14, Tk 8.6.15; Quellcodeprüfung | Statische Prüfung mit Importprüfung bestanden |
| TU-01 | NF-03 | Benutzerfreundlichkeit, Übersichtlichkeit, Navigation und Bedienung im Hauptfenster beurteilen | Valentino und Erduan prüften die vier Kriterien manuell und beurteilten sie positiv. | 28.11.2026; Hauptfenster; manuelle Prüfung durch Valentino und Erduan | Manuelle Prüfung bestanden |
| TU-02 | NF-04 | Rückmeldung bei ungültiger Eingabe | Leere Eingabe zeigte verständliche Meldung | 28.11.2026; Windows 10, Python 3.13.14, Tk 8.6.15; Automatisierte Prüfung | Vollständige Prüfung bestanden |
| TP-01 | NF-05 | Start aus anderem Arbeitsverzeichnis | Datenbankpfad wurde absolut und relativ zum Modulverzeichnis geprüft; ein vollständiger GUI-/CLI-Start aus einem fremden Arbeitsverzeichnis ist nicht dokumentiert. | 28.11.2026; Quellcodeprüfung; Automatisierte Prüfung | Statische Teilprüfung bestanden |
| TN-01 | NF-07 | Schreib-/Löschtests isolieren | Temporäres Verzeichnis verwendet; Produktivdateien ausserhalb | 28.11.2026; Windows 10, Python 3.13.14, Tk 8.6.15; Automatisierte Prüfung | Vollständige Prüfung bestanden |
| TG-01 | NF-08 | Ungültige Profil- und Vokabel-JSON | Profil lieferte Standardwerte; Vokabel-JSON löste unbehandelten `json.JSONDecodeError` aus. Als akzeptierte technische Einschränkung dokumentiert. | 28.11.2026; Windows 10, Python 3.13.14, Tk 8.6.15; Automatisierte Prüfung | Nicht bestanden |

Die formelle Benutzerabnahme durch das Projektteam und Thomas Benz steht noch bevor. Implementiert, getestet und abgenommen bleiben getrennte Status.

# 7. HERMES 2022 – Abschluss, Fazit und Ausblick

## Abschluss und Soll-Ist

Die Entwicklungs- und Dokumentationsarbeiten sind abgeschlossen: alle sieben Minimal- und fünf Erweiterungsziele sind gemäss Quellcode implementiert und die Projektdokumentation liegt vor. Die formelle Abnahme ist davon getrennt und noch nicht dokumentiert.

| Ergebnis | Stand |
|---|---|
| Umsetzung | MZ-01–MZ-07 und EZ-01–EZ-05 gemäss Quellcode erfüllt |
| Tests | 21 vollständige Prüfungen bestanden, 1 manuelle Prüfung bestanden, 2 statische Prüfungen bestanden, 2 Teilprüfungen bestanden und 1 nicht bestanden (Kapitel 6) |
| Bekannte Einschränkungen | Ungültiges Vokabel-JSON wird nicht abgefangen; CLI-Multiple-Choice kann bei weniger als drei falschen Optionen einen Fehler auslösen |
| Umfangsentscheid | Schwachstellen werden akzeptiert und als Verbesserungspotenzial dokumentiert; keine weiteren Python-Codeänderungen im aktuellen Projektumfang |
| Formelle Abnahme | Durch Thomas Benz noch ausstehend |

## Übergabe, Wartbarkeit und Termine

Entwicklungs- und Dokumentationsarbeiten sind abgeschlossen. Projektübergabe und formelle Abnahme stehen noch bevor; übergeben werden Repository, Projektdateien und diese Dokumentation. Die Präsentation wird separat mit PowerPoint erstellt. Die Modultrennung, gemeinsame Vokabelklasse und Datenbankfunktionen unterstützen die Wartung; fehlende JSON-Fehlerbehandlung, CLI-Grenzfall, Backup und einheitliche Pfade bleiben dokumentierte Einschränkungen und Verbesserungspotenzial.

Die schriftlichen Unterlagen werden spätestens am **14.01.2027** und mindestens 24 Stunden vor dem letzten Unterrichtsblock abgegeben. Die Abschlusspräsentation mit Live-Demonstration findet am **15.01.2027** vor der Klasse statt und dauert **15–20 Minuten**.

## Fazit und Ausblick

VocaLearn 2.0 erweitert die Terminalbasis um eine übersichtliche Desktop-GUI, Lernintegration, lokale Statistik und Profil mit XP/Levels. Bestehende Daten- und Vokabelkomponenten wurden wiederverwendet. Damit sind die Entwicklungsziele im vereinbarten Umfang erreicht; die technische Umsetzung ist abgeschlossen. Die Testabdeckung hat dokumentierte Einschränkungen, die formelle Abnahme steht noch bevor.

Mögliche spätere Erweiterungen ausserhalb des aktuellen Umfangs sind Vokabelbearbeitung, Import/Export, Backup/Wiederherstellung, aussagekräftigere Statistiken, robustere JSON-Validierung, weitere Sprachen, vereinfachte Installation und mehrere Profile. Die bekannten Code-Schwachstellen werden derzeit nicht behoben.

Zukünftig stehen noch die Abschlusspräsentation, die Live-Demonstration, die schriftliche Abgabe und die formelle Abnahme aus. Die Projektübergabe ist für den Abschluss vorgesehen.

# 8. Projekttagebuch

Die Entwicklungseinträge beruhen auf Git-Commits. Organisatorische, methodische, qualitätssichernde und dokumentarische Tätigkeiten werden nachweisbaren Projektdaten zugeordnet.

## Entwicklungsaktivitäten

| Datum | Person | Tätigkeit und technisches Ergebnis |
|---|---|---|
| 31.10.2026 | Valentino | Projektstart mit Initial-Commit (`48e848c`) und ergänztem Datei-Upload (`f847ee1`) |
| 31.10.2026 | Erduan | Kategorieauswahl korrigiert (`8589a8c`, `vocalearn.py`) |
| 31.10.2026 | Valentino | GUI-Datei erstellt (`b52bf15`) |
| 31.10.2026 | Erduan | GUI integriert und angepasst (`c07edb9`, `2b740e7`) |
| 31.10.2026 | Valentino | GUI-Design verbessert (`525212c`) |
| 01.11.2026 | Valentino | GUI-Aktionen für Vokabelverwaltung ergänzt (`e423c06`) |
| 01.11.2026 | Valentino | Vokabelverwaltung und JSON-Speicherung erweitert (`1b2ebee`) |
| 01.11.2026 | Valentino | Nummerierte Anzeige und Löschfunktion ergänzt (`f8d41cc`) |
| 01.11.2026 | Valentino | Löschablauf und Nummerierung verbessert (`d2b62ea`) |
| 01.11.2026 | Erduan | GUI auf ein Fenster umgestellt (`b62b324`) |
| 01.11.2026 | Erduan | Lernmodus und Statistik integriert (`ae5b696`) |
| 05.11.2026 | Erduan | Profil, XP und Levels integriert (`bdfea8e`) |
| 05.11.2026 | Erduan | Professor Voci ergänzt (`e1d3d8a`) |
| 05.11.2026 | Erduan | Animation und Lernreaktionen ergänzt (`2c1916f`) |

## Projektorganisation, Qualitätssicherung und Dokumentation

| Datum | Person | Tätigkeit und Ergebnis |
|---|---|---|
| 28.11.2026 | Valentino und Erduan | Projektziele und Soll-Ist-Vergleich dokumentiert; technische Umsetzung von formeller Abnahme abgegrenzt |
| 28.11.2026 | Projektteam | Variantenbewertung als Nutzwertanalyse mit den Gesamtnutzwerten 4.00, 4.40 und 3.00 dokumentiert |
| 28.11.2026 | Valentino und Erduan | Risikobewertung für R-01 bis R-08 bestätigt und erwartete Restrisiken festgehalten |
| 28.11.2026 | Projektteam | HERMES-Szenario, hybride Vorgehensweise und projektspezifisches Tailoring methodisch eingeordnet |
| 28.11.2026 | Valentino und Erduan | Rollenmodell, Arbeitspakete und 21 Meilensteine dokumentiert |
| 28.11.2026 | Projektteam | ISDS-Konzept mit Schutzbedarf, Datenschutzangaben und dokumentierter Sicherungsempfehlung ergänzt |
| 28.11.2026 | Projektteam | Datenmigration und Datenübernahme anhand der kompatiblen JSON-Struktur bewertet; keine Migration als durchgeführt ausgewiesen |
| 28.11.2026 | Projektteam | 27 Testfälle mit dokumentierter Testphase und isolierten Daten ergänzt; 21 vollständige, 1 manuelle, 2 statische und 2 teilweise bestandene Prüfungen sowie 1 nicht bestandene Prüfung |
| 28.11.2026 | Valentino | TS-01 manuell auf einem MacBook geprüft; die Anwendung funktionierte einwandfrei |
| 28.11.2026 | Valentino und Erduan | TU-01 manuell geprüft; Benutzerfreundlichkeit, Übersichtlichkeit, Navigation und Bedienung wurden positiv beurteilt |
| 28.11.2026 | Projektteam | TF-02 und TI-02 mit isolierten Daten nachgeprüft; GUI-Tabelle und vollständiger GUI-Neustart bestätigt |
| 28.11.2026 | Valentino und Erduan | Interne HERMES-Freigaben MS-01, MS-02, MS-10 und MS-16 gemeinsam bestätigt |
| 28.11.2026 | Valentino und Erduan | Persönliche und gemeinsame Lessons Learned sowie zukünftige Verbesserungspotenziale dokumentiert |
| 28.11.2026 | Projektteam | README auf Meilensteine, Anforderungen, Teststatistik, Querverweise und Mermaid-Diagramme geprüft |
| 28.11.2026 | Valentino | Projektdokumentation und Testprotokoll finalisiert (`a2987cd`) |
| 28.11.2026 | Valentino | HERMES-Projektdokumentation finalisiert (`11b101e`) |

# 9. Lessons Learned

## Valentino

**Persönlicher Beitrag**

Ich entwickelte mit Tkinter die GUI-Grundstruktur und die grafische Vokabelverwaltung mit Hinzufügen, Anzeigen, Nummerierung, Speichern und Löschen.

**Herausforderungen und Tiefpunkte**

Die Umstellung der bestehenden Terminalanwendung auf eine grafische Benutzeroberfläche stellte mich vor gestalterische und technische Herausforderungen. Besonders die Verknüpfung der grafischen Vokabelverwaltung mit der bestehenden Datenhaltung war schwierig.

**Erkenntnisse**

Ich erkannte, dass Benutzeroberfläche, Datenhaltung und objektorientierte Programmierung frühzeitig aufeinander abgestimmt werden müssen.

**Zukünftige Verbesserungen**

Ich würde systematische Tests bereits während der Entwicklung durchführen, um Eingabefehler und Datenhaltung früher zu prüfen.

## Erduan

**Persönlicher Beitrag**

Ich integrierte die Lernfunktionen in ein gemeinsames Hauptfenster und ergänzte die Ein-Fenster-Navigation sowie Statistik, Profil, XP/Levels und Professor Voci.

**Herausforderungen und Tiefpunkte**

Die Verwaltung der verschiedenen Anwendungszustände sowie die Integration des Profil- und Levelsystems und der Animation von Professor Voci waren besonders anspruchsvoll.

**Erkenntnisse**

Ich erkannte, dass eine strukturierte Softwarearchitektur die Integration komplexerer Funktionen erleichtert.

**Zukünftige Verbesserungen**

Ich würde einzelne Komponenten bereits während der Entwicklung systematisch prüfen.

## Gemeinsame Erkenntnisse

**Höhepunkte**

Wir konnten die bestehende Terminalanwendung erfolgreich zu einer funktionsfähigen grafischen Desktopanwendung weiterentwickeln. Die klare Aufgabenverteilung ermöglichte eigenverantwortliches Arbeiten bei gemeinsamer Integration. Die Wiederverwendung bestehender Vokabel- und Datenkomponenten bestätigte den Nutzen objektorientierter Programmierung und modularer Architektur.

**Tiefpunkte**

Wir mussten feststellen, dass die systematische Testplanung und einzelne HERMES-Elemente zu spät ausgearbeitet wurden. Git und GitHub unterstützten die gemeinsame Versionsverwaltung, ersetzten jedoch keine frühzeitig integrierte Projekt- und Qualitätssicherung.

**Verbesserungen**

Wir werden Projektplanung, Dokumentation und Qualitätssicherung künftig von Projektbeginn an parallel zur Entwicklung durchführen. HERMES 2022 half uns, Initialisierung, Konzept, Realisierung, Einführung und Abschluss einzuordnen; die gemeinsame README-Dokumentation reduzierte unnötige administrative Einzeldokumente.
