# Monocell

**Ein Text-Desktop für Linux.** Überlappende Fenster, Taskleiste, Startmenü und ein
Dutzend Anwendungen – gezeichnet mit nichts als ASCII-Zeichen in 16 Farben. Läuft in
jedem Terminal und auf der nackten Linux-Konsole (Kernel-VT), auch auf sehr schwacher
Hardware (getestet gegen ein ThinkPad X61s mit 1024×768).

![Monocell desktop](screenshots/desktop.png)

| | |
|---|---|
| ![Start menu](screenshots/menu.png) | ![Four tiled applications](screenshots/apps.png) |
| ![Image viewer](screenshots/image-viewer.png) | ![PDF reader](screenshots/pdf.png) |
| ![Matrix rain](screenshots/matrix.png) | ![Paper theme](screenshots/paper.png) |

**Grafikmodus** – dieselben Looks wie der Videoplayer, für Karte, Bilder und den
Browser; `o` schaltet überall auf das Original (volle Auflösung, volle Farben):

| | |
|---|---|
| ![Maps im Grafikmodus](screenshots/maps.png) | ![Bild im Grafikmodus](screenshots/viewer-gfx.png) |
| ![Browser im Grafikmodus](screenshots/browser-gfx.png) | ![Derselbe Browser im Retro-Look](screenshots/browser-gfx-look.png) |

*Screenshots aus dem Demo-Home, 120–160 Spalten (die Grafikmodus-Bilder sind Abbilder
des Framebuffers; das Motiv im Bildbetrachter ist „The Blue Marble", NASA, gemeinfrei;
die zwei Browser-Bilder sind dieselbe Seite in Original und als `VGA 256`). Die
Fensterrahmen skalieren mit dem Terminal; alles hier ist echte Ausgabe, keine Mockups.*

**Auf der Konsole (X61s, IBM-3270-Font, 113×48):** echte Konsolenausgabe, gerendert mit
dem PSF-Font und der Theme-Palette (`tools/snap.py --psf`):

| | |
|---|---|
| ![Startmenü auf der Konsole](screenshots/console-menu.png) | ![Writer auf der Konsole](screenshots/writer.png) |
| ![Dateisuche](screenshots/console-search.png) | ![Login-Screen](screenshots/login.png) |

**Noch kleiner: minimal-cell.** Monocells eigene 5×7-Schrift (ASCII, Latin-1, Umlaute,
Rahmenlinien, Schattierungen und Blöcke über die ganze Zelle) zeigt auf dem X61s
**204×109** Zeichen statt 113×48; ein 5×8-Schnitt bringt eine Zeile mehr Abstand.
Erzeugt von `tools/make_minimal_cell.py`, im Font-Menü als *minimal-cell 5x7 / 5x8*.
Das Bild ist echte Ausgabe mit dem PSF-Font, 204×109:

![minimal-cell 5x7 auf der Konsole](screenshots/minimal-cell.png)

**Text-Screenshot:** `Alt+S` speichert zwei Dateien in `~/monocell-shots/`:
`…md` mit dem Bild als reinem Text (lesbar in Kate, GitHub und jedem Editor) und
`…-colour.html` mit derselben Ansicht in exakten Farben (im Browser oder in Kates
Dokumentvorschau öffnen). Ein einzelnes Markdown-File kann im Quelltext-Editor keine
Farbe pro Zeichen zeigen – deshalb die Begleitdatei. Beispiel:
[screenshots/desktop-text.md](screenshots/desktop-text.md) ·
[Farbfassung](screenshots/desktop-text-colour.html). Ordner in Einstellungen → Tools
änderbar.

## Starten

```sh
cd ~/monocell
./run.sh                  # normal im Terminal
./run.sh --open files,terminal
./run.sh bild.jpg         # Datei mit passender App öffnen
```

Optionen: `--open files,terminal` (Apps beim Start), `--tile` (Fenster kacheln),
`--color auto|truecolor|palette|linux|ansi` (Farbausgabe erzwingen; sonst per
`MONOCELL_COLOR` oder Automatik), dazu Dateien/Ordner als Argumente.

Voraussetzungen: Python ≥ 3.9, ein UTF-8-fähiges Terminal. Optional, aber empfohlen:
`ffmpeg` (Bilder/Video/Ton), `Pillow` (schnellere Bildskalierung), `brave-browser` oder
`chromium` (JS-Webseiten), `pw-cat`/`pacat`/`aplay` (Ton), **poppler-utils**
(`pdftocairo`, `pdftoppm`, `pdftotext`, `pdfinfo` – PDF-Reader), `yt-dlp` (YouTube),
`opencode` (Agent-TUI, lokal oder per SSH auf einem anderen Rechner),
`NetworkManager`/`nmcli` (WLAN-Auswahl und Umschalten). Für die Grafikspiele:
**chocolate-doom** (Doom), **ioquake3** + Quake-3-Daten, **openarena** (frei),
**freedoom** (WAD); die Textspiele kommen aus Debian bzw. Brogue CE/doom-ascii
aus dem Quelltext.

## Bedienung

Maus: Titelleiste ziehen = verschieben, an den Rand ziehen = andocken (oben = maximieren,
links/rechts = halbe Breite, Ecke = Viertel), Kanten/Ecken ziehen = Größe ändern,
Doppelklick auf den Titel = maximieren, Rechtsklick auf Titel/Taskleiste/Desktop = Menü.
**Mittlere Maustaste halten und ziehen** (auch mit dem Trackpoint) scrollt das Fenster
unter dem Zeiger – im Terminal durch den Scrollback, in Listen und Seiten. Der Zeiger
bleibt dabei stehen, wo das Scrollen begonnen hat.

| Taste | Wirkung |
|---|---|
| `F12` / `Alt+Space` | Startmenü (Kategorien öffnen ein Untermenü rechts; tippen filtert) |
| `Alt+Tab` / `Alt+P` | nächstes / vorheriges Fenster |
| `Alt+1…9` | Fenster N fokussieren |
| `Alt+Q` | Fenster schließen |
| `Alt+M` / `F11` | maximieren |
| `Alt+H` | minimieren |
| `Alt+D` | Desktop zeigen |
| `Alt+←/→` | halbe Breite andocken |
| `Alt+T` | alle Fenster kacheln |
| `Alt+Shift+Pfeile` | Größe ändern |
| `Ctrl+Alt+Pfeile` | verschieben |
| `Alt+Enter` | neues Terminal |
| `Alt+S` | Text-Screenshot als Markdown speichern |
| `Alt+,` / `Alt+.` | Lautstärke leiser / lauter |
| `Alt+0` | Ton stumm / wieder an |
| `Alt+-` / `Alt++` | Helligkeit dunkler / heller |
| `Alt+PgDn` / `Alt+PgUp` | Lautstärke leiser / lauter |

Das **Startmenü** listet nur die Kategorien (Apps, Office, Media, Games, System,
Tools, About). Klick, Hover, `→` oder `Enter` öffnet die Apps rechts daneben;
`←` oder `Esc` schließt das Untermenü, ein zweites `Esc` das Menü. Tippen filtert
weiterhin über alle Apps und zeigt die Treffer als flache Liste.

Die Apps haben eigene Tasten (im Editor `Ctrl+S/O/F`, im Browser `Ctrl+L`, `Tab`,
`Alt+←`, `Ctrl+D`, `Ctrl+F`, in der Musik `Leertaste`, `n`/`p`, `←`/`→`, …).
`Hilfe & Tastenkürzel` im Startmenü zeigt das Wichtigste.

Taskleiste: Die **Signalstärke** des WLANs steht als Balken (`)))`, `))-`, `)--`,
`---`), Helligkeit und Lautstärke mit Prozentwert. Klick auf das Symbol öffnet
einen Regler (Klick in den Balken, `M` stumm, `Esc` zu), das Mausrad über dem
Symbol ändert den Wert direkt. Der Akku zeigt beim Entladen die **Restzeit**,
beim Laden (`+` am Akkusymbol) die **Zeit bis voll**. Klick auf die **Uhr** öffnet
eine große analoge Uhr mit Minutenstrichen und den Ziffern 12/3/6/9 (Klick oder
`d` wechselt zur großen Digitalanzeige); das **Datum** öffnet weiterhin den
Kalender. **Fn-Tasten** für Helligkeit und Lautstärke sowie
**Fn+F5** (WLAN) funktionieren auf der Linux-Konsole.
Helligkeit braucht Schreibrechte auf `/sys/class/backlight/*/brightness` – dafür
gibt es eine udev-Regel in `deploy/x61s/`. WLAN-Netze wählen, Passwort eingeben
und das Radio ab-/anschalten: Startmenü → System → **Network**
(NetworkManager/`nmcli`). Bei Captive Portals (Bahn, Hotel, Flughafen) zeigt die App
`sign-in`, und der Knopf **Anmeldeseite** (`p`) **sucht die Seite des Netzes** –
kein fest eingetragener Link: die drei Sondieradressen, die Telefone und Laptops
für diesen Zweck abfragen, und die Antwort darauf – eine Umleitung, ein 511, eine
Seite, wo keine erwartet war. Gefundenes Login geht gleich im Grafikmodus auf.
Meldet die Prüfung ein offenes Netz, sagt die App das und öffnet nichts; findet
sie gar nichts, bleibt als letzte Möglichkeit das Gateway (bei Bahn-Netzen
`wifi.bahn.de` bzw. `login.wifionice.de`). Netze, die bis zur Anmeldung **gar kein
DNS** herausgeben (Zug, Hotel), werden über Adressen gesucht: Gateway, die
DNS-Server selbst und eine vom DHCP genannte Portal-Adresse (RFC 8910) – eine
Umleitung oder 511 dort ist Beweis, eine gewöhnliche Seite zählt nur, wenn sie wie
eine Anmeldung aussieht.

Ein **Klick** auf ein Netz verbindet (Doppelklick und `Enter` auch); ohne
polkit-Agent auf der Konsole braucht NetworkManager dafür die Regel aus
`deploy/x61s/install-login.sh` (`50-monocell-network.rules`) – fehlt sie, sagt die
App das und nennt den Befehl.

**Captive Portal, automatisch:** Ein eigener Wächter (`monocell/portal.py`) hängt an
`nmcli monitor`, prüft beim Start und danach alle 90 s und schaltet sofort, wenn
NetworkManager eine Anmeldung meldet. Findet er ein Portal, steht in der
Taskleiste am Netz-Symbol ein **`!`** (gelb), es kommt ein Hinweis, und die
**Anmeldeseite öffnet sich von selbst** im Grafikmodus – die Seite braucht fast
immer JavaScript. Das passiert einmal je Netz; wer die Seite wegklickt, bekommt sie
nicht bei jeder Prüfung wieder. Ist die Anmeldung durch, meldet `nmcli monitor`
„full“ → Hinweis „online“. Zwei Prüfungen müssen sich einig sein, damit ein
Proxy auf einem normalen Netz nicht zur Anmeldeseite wird. Antwortet eine
HTTPS-Seite mit einem Zertifikat, das niemand prüfen kann (Portale haben ihre
eigene CA), lädt der Grafikmodus sie einmal mit `Security.
setIgnoreCertificateErrors` nach – Chromium kann in einem headless Tab nicht auf
„Trotzdem fortfahren“ klicken. Bluetooth-Geräte koppeln und
verbinden: Startmenü → System → **Bluetooth**, oder Klick auf das Bluetooth-Symbol
in der Taskleiste (`bluetoothctl`/BlueZ, mit Pairing-Agent).

### Zwischenablage

* **Shift+Ziehen** markiert Text in jedem Fenster und kopiert ihn beim Loslassen
  (**Ctrl+Shift+Ziehen**: Rechteck). In Terminal und Editor markiert schon normales Ziehen.
* **Ctrl+Shift+C** kopiert, **Ctrl+Shift+V**, **Ctrl+V**, **Shift+Insert** oder ein **Mittelklick**
  fügen ein; **Rechtsklick** zeigt Kopieren/Einfügen. Das funktioniert auch auf der
  Linux-Konsole: deren Keymap verschluckt Shift bei Ctrl+Shift+V – Monocell fragt den
  Modifier-Zustand dort direkt beim Kernel ab (`TIOCL_GETSHIFTSTATE`).
* Eingabefelder (Adresszeile, Dialoge, Suche) verstehen `Ctrl+V` direkt.

Monocell hält eine gemeinsame Zwischenablage (auch über Sitzungen hinweg) in
`~/.cache/monocell/clipboard`. In modernen Terminals geht sie zusätzlich per OSC 52 an
die System-Zwischenablage. Auf der Linux-Konsole gibt es keine System-Zwischenablage –
dort dient das kleine CLI als Brücke:

```sh
monocell-clip                 # Inhalt ausgeben, z. B. $(monocell-clip)
monocell-clip --set < datei   # Inhalt setzen
monocell-clip --clear
```

## Anwendungen

* **Dateien** – navigieren, kopieren/ausschneiden/einfügen, umbenennen, Papierkorb
  (freedesktop), neue Ordner/Dateien, Vorschau (Text/Bild), Öffnen mit … Der zuletzt
  geöffnete Ordner wird gemerkt (`files_dir` in der Konfiguration) und beim nächsten
  Start wieder geöffnet; ist er inzwischen weg, geht es nach `~`. Links unter PLACES
  stehen die **Wechselmedien** (USB-Stick, SD-Karte, CF/Microdrive): Klick mountet ein
  nicht gemountetes Medium und springt hinein, Rechtsklick bietet Mount/Unmount,
  gemountete sind normal, ungemountete gedimmt. Siehe *Wechselmedien* unten.
  **Suche:** `Ctrl+F` (oder Rechtsklick → Search…) sucht Namen rekursiv ab dem
  aktuellen Ordner, zeigt die Treffer mit relativem Pfad und kehrt mit `Esc`
  zur normalen Liste zurück. **Kopieren/Verschieben zeigt Fortschritt** in der Statuszeile: Dateien gezählt,
  Balken, Prozent, Größe und der aktuelle Name, dazu ein **Stop**-Knopf. Die Größen
  werden vorher zusammengezählt, damit der Balken stimmt; abgebrochene Kopien werden
  weggeräumt (fertige Dateien bleiben), ein Wechsel auf ein anderes Laufwerk läuft
  als Kopie mit Fortschritt, innerhalb eines Laufwerks ist Verschieben ein Rename.
  Der Kopiervorgang läuft im Hintergrund weiter, auch wenn man im Dateimanager
  weiterblättert.
  **Ziehen und Ablegen:** eine Datei (oder alle markierten) aus der Liste herausziehen
  und über einem Ordner loslassen – kopiert dorthin, mit `Shift` verschiebt es. Ein
  zweites Dateifenster nimmt sie genauso auf, und der Videoplayer, die Musik, der
  Bildbetrachter und ein Terminal sind ebenfalls Ziele. Während des Ziehens steht der
  Name am Zeiger, der Zielordner leuchtet und das annehmende Fenster bekommt einen
  Rahmen.

  ![Datei auf den Videoplayer ziehen](screenshots/dnd.png)

* **Browser** – die Seite als Text (eigener HTML-Parser, `urllib`, ohne JavaScript; sehr
  schnell): Lesemodus (`Aa` in der Leiste schaltet zwischen Lesemodus und ganzer Seite),
  Links, Formulare, Tabellen, Symbole und Bilder als geditherte Blöcke. `Ctrl+L`
  Adresszeile, `Tab` Links, `Alt+←/→` oder `Backspace` Verlauf, `Ctrl+D` Lesezeichen,
  `Ctrl+F` suchen. Erkennt die Textansicht eine reine JavaScript-Seite, sagt sie es.
  Die Startseite führt unter „WLAN login pages“ die Bahn-Logins (WIFI@DB,
  WIFIonICE) mit einem Klick; das Browser-Menü ebenso.
  **WLAN-Anmeldung (Captive Portal):** Scheitert eine Seite an der Namensauflösung,
  an einer Zeitüberschreitung oder an einer abgefangenen HTTPS-Verbindung, sagt die
  Fehlerseite das und der Browser **sucht selbst die Anmeldeseite** – findet er sie,
  springt er direkt in den Grafikmodus auf das Login. Dasselbe von Hand über
  *Find the network sign-in page* im Browser-Menü. Der Hintergrund-Wächter des
  Systems macht es zusätzlich beim Start und bei jedem Netzwechsel von selbst.
  **`Ctrl+G`** (oder `Gfx` in der Leiste) zeigt dieselbe Seite als **echte Pixel**: ein
  headless Chromium/Brave rendert sie und schickt über das DevTools-Protokoll ein Bild,
  sobald sich etwas ändert (kein Dauerfeuer; die Seite wartet auf unsere Bestätigung,
  also höchstens ~20 Bilder/s). Maus und Tastatur gehen als echte Eingaben zurück;
  der Zeiger wird selbst gezeichnet und zeilenweise aktualisiert. Der Browser startet
  im eingestellten Retro-Look mit einem Viertel der Auflösung (Chromium liefert dann
  entsprechend kleine JPEGs); `Ctrl+O`/`o` schaltet auf das Original in voller
  Auflösung und Farbe. **Ton** läuft über die System-Audioausgabe (Wiedergabe erst
  nach einem Klick, Autoplay ist aus). Werbefarmen sind geblockt, Schriften und
  Bilder nicht;
  `--password-store=basic` (ohne Desktop-Sitzung hing die erste Anfrage sonst 25 s am
  Schlüsselbund). Popups bleiben im selben Tab, Dialoge werden angenommen.

  | Taste im Grafikmodus | Wirkung |
  |---|---|
  | `Ctrl+G` / `g` | zurück zur Textansicht (lädt dieselbe Adresse) |
  | `Ctrl+L` / `l` | Adresszeile in der Statusleiste (Klick auf die Leiste auch) |
  | `Ctrl+R` / `F5` / `r` | neu laden · `Alt+←/→`, `Backspace` Verlauf |
  | `+` / `-` (oder `Alt++` / `Alt+-`) | zoomen, 50–300 %; `Alt+0` zurück auf 100 %. Das Mausrad schwenkt den vergrößerten Ausschnitt. (`Ctrl++` geht nur in Terminalfenstern – die Konsolen-Keymap macht daraus `Ctrl+^`.) |
  | `Ctrl+O` / `o` | Original ↔ Retro-Look · `Alt+C/D/S` Look, Dithering, Scanlines |
  | `Ctrl+C` / `Ctrl+V` | Auswahl kopieren / monocell-Zwischenablage einfügen |
  | `Esc` | Feld verlassen, sonst Grafikmodus beenden |

  In einem Textfeld tippt alles normal – die Einzeltasten-Hotkeys (`g`, `o`, `l`, `r`,
  `c`, `d`, `s`) gelten nur außerhalb; die `Ctrl`-Kombinationen immer.
* **Terminal** – eigener VT100/xterm-Emulator (Farben, Alternativbildschirm, Maus,
  Bracketed Paste, Scrollback, Kopieren per Ziehen) auf einer echten PTY; vim, top, less
  laufen darin. `Ctrl+Shift+C` kopiert, `Ctrl+Shift+V`/`Ctrl+V`/`Shift+Insert`/Mittelklick fügt ein.
* **opencode** – öffnet die opencode-TUI in einem Terminalfenster. Standard ist die
  lokale Installation; mit `user@host` unter Einstellungen → Tools läuft sie stattdessen
  per SSH auf einem anderen Rechner. Schlägt die Verbindung fehl, startet lokal
  `opencode`.
* **KDE Connect** – Geräte, Pairing, Ping/Ring, Dateien teilen und die Zwischenablage
  in beide Richtungen. Auf einem reinen Text-Terminal läuft dafür ein headless Xvfb
  (`deploy/x61s/install-kdeconnect.sh`); sonst liest die App neu empfangene Dateien aus
  `~/Downloads` in die Zwischenablage.
* **Tailscale** – Status, eigene IPs, Peers (online/offline, Exit-Node) und
  Connect/Disconnect (`tailscale up/down`). Der Deploy richtet den Operator ein, damit
  das ohne Root funktioniert.
* **Editor** – Zeilennummern, Suchen/Ersetzen, Undo, Syntaxhervorhebung.
* **PDF** – drei Ansichten per Umschalter in der Leiste (oder `t`/`a`/`v`): **Page** rastert
  die Seite mit poppler (`pdftocairo`/`pdftoppm`) zu Farbzellen (blend/pixel/grey/mono,
  Fit-Seite/-Breite, Zoom), **Text** zeigt den extrahierten Text (`pdftotext`) zum Lesen,
  Markieren und Kopieren, **ASCII** zeichnet die Seite als ASCII-Art (Tinte als Zeichen auf
  dunklem Grund).
* **Writer** – WYSIWYG-Wortprozessor für den Nadeldrucker: die Seite wird beim
  Schreiben so gezeigt, wie sie gedruckt wird (Blatt mit Rand, `Seite k/N`, Umbruch nur
  zwischen Zeilen, Kopf- und Fußzeile). **Menüleiste** mit `F10` bzw. `Alt+F/E/O/I/V`
  (Datei, Bearbeiten, Format, Einfügen, Ansicht), darunter eine Formatleiste:
  Absatzformat (Text, Überschrift 1–3, Zitat, Listen, Code), `B`, `U`, `U2`,
  Schriftgröße und Ausrichtung (`Ctrl+E` schaltet links/zentriert/rechts/Blocksatz).
  **Seiteneinrichtung** pro Dokument: Papier (A4, Letter, Endlospapier 11"/12"),
  10/12 Zeichen pro Zoll, 6/8 Zeilen pro Zoll, Ränder, Kopf-/Fußzeile mit
  `{page} {pages} {title} {date}`. **Schriften** (Graceful, Block, Block 3D, Big …)
  stehen im Dokument (Format → Schriften, mit Vorschau und Zeichen-pro-Zeile) und
  werden mit ihm gespeichert; alte Einstellungen aus den Systemeinstellungen gibt es
  nicht mehr. **Große Schrift** als FIGlet direkt im Text (`S1`/`S2`/`S3`, `Ctrl+G`),
  **Block 3D** als neue Pixel-Schrift (3×5-Raster, zwei Zellen pro Pixel, Schatten
  `:` eine Zelle rechts/unter – passt auf eine 68er-Zeile). **Unterstreichen** mit
  `Ctrl+U` (`-`) und `Alt+U`/`U2` (`=`), **Bilder** schweben an einem Absatz, der Text
  fließt drumherum (ziehen, `#`-Ecke skaliert, `W` wechselt den Umbruch, `G` schaltet
  zwischen Grafik- und Zeichendruck); Datei-Syntax
  `![alt](pfad){x=4 dy=1 w=30 wrap=square print=text}`. **Tabellen** als
  Markdown-Gitter (`| a | b |`, Trennzeile `|---:|` für rechtsbündig, `Tab` in die
  nächste Zelle), **Seitenumbruch** `Ctrl+Enter` bzw. `<pagebreak>`, Auto-Format beim
  Tippen (`# `, `- `, `1. `, `> `, `---`, ```` ``` ````, `| … |`). Suchen/Ersetzen
  (`Ctrl+F`, `F3`), Undo/Redo, formatbewahrendes Kopieren, Umriss-Spalte, Fokusmodus.
  `F5` schaltet auf die Markdown-Quelle. **Drucken** (`Ctrl+P`): IBM Proprinter X24E
  (PPDS, Zeichensatz 2 für Umlaute, 10/12 cpi, 6/8 lpi, Entwurf/Briefqualität,
  Seitenbereich, Kopien), Bilder als 24-Nadel-Bitgrafik (180 dpi, Floyd-Steinberg,
  Text der Bildzeilen mitgerastert) oder als Zeichen; ohne Gerät als `.prn`-Datei.
  `F6` zeigt die **Druckvorschau** als gerasterte Seite im Framebuffer (wie der
  Drucker sie setzt, mit Seiten blättern). Vorlagen für Brief, Flyer und Notizen.
  Import `.docx`/`.odt`, Export `.docx` (mit Tabellen, Ausrichtung, Seitenumbrüchen
  und eingebetteten Bildern) und `TXT` (wie gedruckt, mit Kopf-/Fußzeile). Kein Kursiv –
  Konsole und Nadeldrucker können es nicht.
* **Sheets** – Formeln (`=SUM(A1:A5)`, `IF`, `ROUND`, …), CSV/TSV/XLSX/ODS lesen,
  CSV/XLSX/nativ schreiben, Sortieren, Spaltenbreiten.
* **Rechner** – Ausdrücke, Funktionen, Verlauf (`2^10+sqrt(16)`).
* **Kalender** – Monatsansicht mit ISO-Wochen, **reines Google-Calendar-Abo** über die
  geheime iCal-Adresse (inkl. einfacher Wiederholungsregeln; Einstellungen → Calendar;
  Aktualisierung alle 20 Minuten). Anzeigen nur – Termine werden in Google selbst
  angelegt, in Monocell gibt es weder lokale Einträge noch Löschen.
* **Famagic** – shared family tasks and shopping lists via the self-hosted
  [famagic-sync](https://github.com/3p1cball-code/famagic-sync) bridge: list tabs,
  real-time-ish refresh, person filter, due dates with a calendar, series ("done
  until the next date"), a collapsible done section, shopping lists and private
  lists without assignees. A small bottom-right desktop widget (Settings → Famagic)
  shows due tasks with time range, person and per-list switches; long titles wrap.
  Needs the service on the LAN (VEGA).
* **Bilder** – fünf Darstellungen: `blend` (zwei Palettenfarben pro Zelle mit
  Dichtezeichen `.:+*%#@`), `pixel` (ein geordnet geditherter Pixel pro Zelle), `grey`,
  `ascii`, `mono`; Zoom, Pan, Blättern (auch per Pfeiltasten), Vollbild. **Vollbild** (`f`
  oder `Full`) zeigt das Bild randlos in der **größten Textauflösung** (eine Zelle pro
  Bildpixel, gewählter Modus, 16 Farben); `Esc` oder `F` kehrt zurück.
  **Dithering** (`d` oder der Knopf mit dem Modusnamen): `bayer4`, `bayer8`, `fs`
  (Fehlerdiffusion bei `pixel`, in ASCII die 4×4-Matrix) und `none`. In **`ascii`** gibt
  es keinen Hintergrund, also mischt der Dither die **zwei nächsten Palettenfarben von
  Zelle zu Zelle** – ein Himmel zwischen Blau und Petrol bekommt abwechselnd beide
  Töne statt einer harten Kante; die Helligkeit trägt weiter das Zeichen.
  **Grafikmodus** (`g` oder `Gfx`, nur auf der Linux-Konsole): dasselbe Bild als echte
  Pixel im Framebuffer, durch dieselbe Kette wie der Videoplayer, mit denselben Looks
  (`c`), Dithering (`d`) und Scanlines (`s`). Für `VGA 256` wird eine Palette aus dem
  Bild selbst gerechnet (aus dem schon geladenen Bild, gecacht wie beim Video) – bis sie
  fertig ist, läuft der 6×7×6-Würfel. `+`/`-` und Mausrad zoomen (bis 16×, aus dem
  Original gecroppt statt hochskaliert), Pfeile panen, `0`/`z` passt wieder ein,
  `n`/`p`/`Leertaste` blättern, `o` Original (volle Auflösung, volle Farben),
  `g`/`Esc` zurück. Fit und Zoom rechnen auf dem Canvas
  (256×192), damit das Bild bei jedem Zoom scharf aus der Quelle kommt.
* **Video** – ffmpeg dekodiert direkt auf Zellauflösung; im randlosen Vollbild wird die
  volle Bildfläche als Zellen genutzt. Ton läuft parallel über die Audio-Pipeline (die
  auch die Master-Uhr stellt).
  **Playlist:** Filme, die man auf den Player zieht, landen in einer Liste; `l` zeigt und
  verbirgt die Spalte, `n`/`b` springen zum nächsten/vorigen Film, und am Ende eines
  Films läuft der nächste von selbst weiter. Ohne laufenden Film startet ein Drop sofort.
  **Darstellung:** `m` (oder der Knopf mit dem Modusnamen) schaltet `blend`, `pixel`,
  `grey`, `ascii`, `mono` durch, `d` denselben Dither wie im Bildbetrachter (`bayer4`,
  `bayer8`, `fs`, `none`) – im Fenster wie im Vollbild, und `ascii` mischt seine Farbe
  damit zwischen den zwei nächsten Palettenfarben, statt in Streifen zu springen.
  **Grafikmodus** (`g` oder `Gfx`, nur auf der Linux-Konsole): wie ein DOS-Spiel verlässt
  monocell den Textmodus – die Konsole wird per `KDSETMODE` auf `KD_GRAPHICS` gestellt und
  das Video landet direkt im Framebuffer (`/dev/fb0`), als harte Pixel in einem Viertel
  der Bildschirmauflösung (X61s: 256×192), hochskaliert per Nearest Neighbour – jeder
  Bildpunkt ist ein 4×4-Block. Looks nach echten PC-Grafikkarten und Monitoren, alle mit
  geordnetem Bayer-Dithering:

  | Look | Farben |
  |---|---|
  | `VGA 256` | 256, eine Palette pro Video – aus den Keyframes der ersten 90 s berechnet (2 s, mit `nice`, gecacht), wie die eine Palette eines DOS-Spiels |
  | `EGA 16` | die 16 EGA-Farben |
  | `THEME 16` | die 16 Farben des Desktop-Themes |
  | `CGA 4` | Schwarz, Magenta, Cyan, Weiß – nach Helligkeit verteilt |
  | `AMBER` | Bernstein-Monitor: Schwarz, Glimmen, Bernstein, Lichter brennen fast weiß aus |
  | `GREEN` | grüner Phosphor-Monitor, ebenso mit fast weißen Lichtern |
  | `B/W 2` | nur Schwarz und Weiß – jede Abstufung entsteht allein aus dem Dithering |
  | `GREY 16` | Schwarz, Weiß und 14 gleichabständige Graustufen, dazwischen gedithert |

  Die fehlenden Zwischenstufen macht das Dithering (`d`):

  | Dithering | Wirkung |
  |---|---|
  | `BAYER 4` | 4×4-Matrix, 16 Schwellen – der Klassiker (Standard) |
  | `BAYER 2` | 2×2, nur 4 Schwellen: grob und sehr sichtbar |
  | `BAYER 8` | 8×8, 64 Schwellen: fast weich |
  | `NOISE` | Zufallsschwellen ohne Muster, stehen still |
  | `GRAIN` | Zufallsschwellen, die mit jedem Bild wandern – wie Filmkorn |
  | `OFF` | kein Dithering: die Stufen bleiben stehen |

  ![Dithering im Look B/W 2: BAYER 2, BAYER 4, BAYER 8, NOISE, GRAIN, OFF](screenshots/dither.png)

  Tasten im Grafikmodus: `c` Look, `d` Dithering, `s` Scanlines, `o` Original
  (volle Auflösung und Farbe, ohne Palette – für Texte und Details),
  `Leertaste`/Klick Pause, Pfeile spulen, `+`/`-` Lautstärke, `n`/`b` nächster/voriger
  Film, `g`/`Esc` zurück zum Desktop.
  Ein OSD in 3×5-Pixelschrift (2×2-Pixelblöcke, halb so groß wie ein Video-Pixel –
  auch im Original-Modus) zeigt Zeit und Modus; es wird im Speicher in das Bild
  gesetzt und mit ihm in einem Schreibvorgang ausgegeben, damit es nicht flackert. Die
  ganze Pixelarbeit macht ffmpeg in C (Python kopiert nur fertige Frames); 25 fps hält der
  X61s auch bei 1080p mit Ton. Fällt das Bild mehr als 3 s hinter den Ton, startet nur der
  Bild-Decoder neu (der Ton läuft weiter, höchstens alle 10 s); passiert das zweimal in
  30 s, sinkt die Bildrate in 5er-Schritten, statt dauernd nachzuziehen.
  **Achtung Netzwerk:** Die Palette nie aus der ganzen Datei berechnen, wenn sie auf einem
  Share liegt – 188 MB über CIFS zu lesen kostet mehr, als das Abspielen selbst braucht
  (gemessen: 16 statt 24 fps). Deshalb nur ein Ausschnitt und mit `nice`.
  Ein Absturz kann die Konsole nicht dunkel lassen: beim Beenden und beim nächsten Start
  wird `KD_TEXT` gesetzt. Einstellungen → Images & video, Messwerte im Log
  (`gfx: … frames/s shown`). `python3 -m monocell.fbmode VIDEO OUT.png --look cga`
  rendert ein Standbild durch dieselbe Pipeline.
* **Maps** – OpenStreetMap im selben Grafikmodus wie der Videoplayer; die App öffnet
  sich direkt im Framebuffer (auf einem Terminalfenster bleibt das Fenster mit Hinweis).
  Kartenkacheln werden zu einem Viertelauflösungs-Canvas (X61s: 256×192) zusammengesetzt
  und durch **dieselbe** Filterkette geschickt (Palette, Bayer-Dither, Scanlines,
  Nearest-Upscale) – kein zweiter Renderer. Für `VGA 256` gibt es eine eigene
  Kartensatz-Palette (Papier, Wasser, Wald, Bebauung, Straßenklassen, Beschriftungsgrau),
  damit große Flächen unter dem Dither ruhig bleiben; `bayer_scale=4` statt 2, weil Fotos
  mehr Dithering brauchen als flächige Karten.

  | Taste | Wirkung |
  |---|---|
  | Pfeile, Ziehen | panen (auch quer über den 180. Längengrad) |
  | `+`/`-`, Mausrad | zoomen (Z2–Z19, ganzzahlige Kachelstufen) |
  | `b` oder `/` | Ortssuche; tippen, `Enter` sucht, Pfeile wählen, `Enter` springt hin |
  | `c` `d` `s` | Look, Dithering, Scanlines (wie im Player) |
  | `o` | Original: volle Auflösung und Farbe (zwei Zoomstufen höher, gleicher Ausschnitt) |
  | `t` | Kachelquelle wechseln (OSM, OSM DE, Carto Light/Dark, OpenTopoMap) |
  | `w` | Regenradar an/aus (DWD, wird gemerkt) |
  | `,` `.` | Radarzeit −/+ 10 Minuten (−2 h … +2 h, Nowcast) |
  | `n` | Radarzeit zurück auf jetzt |
  | `r` | Kacheln neu laden · `h` Berlin · `g`/`Esc` zurück |

  Sucht über **Nominatim**, bevorzugt rund um den sichtbaren Ausschnitt (`viewbox`,
  nicht `bounded`) – „Potsdamer Platz“ findet so Berlin und nicht das gleichnamige
  Dorfgemüse in Brandenburg. Das Ergebnis zoomt auf die Bounding-Box. Kacheln liegen
  unter `~/.cache/monocell/maps/<quelle>/z/x/y.png` und sind danach offline nutzbar;
  es wird nur geladen, was sichtbar ist (Kachel-Policy), Fehlversuche pausieren 30 s.
  Quelle und Zoomstufe stehen in Einstellungen → Maps (`map_tiles` nimmt auch eine
  eigene `{z}/{x}/{y}`-URL). Der Standort (Mittelpunkt, Zoom) wird gemerkt.
  HUD unten: Zoomstufe, Koordinaten, Maßstabsbalken, Attribution; ein Fadenkreuz
  markiert das Ziel einer Suche. Gemessen auf dem X61s: Canvas 0,3 ms, ein Bild durch
  die Filterskette 26 ms (VGA) bzw. 24 ms (CGA) → ~30 fps beim Panen.

  ![Regenradar über Mainz: Regenband in Gelb und Orange, Karte bleibt lesbar](screenshots/maps-radar.png)

  **Regenradar (`w`).** Der **Radarkomposit RV des DWD** (Deutscher Wetterdienst) als
  transparente Schicht über der Karte: 1 km Auflösung, ganz Deutschland plus einen Ring
  ringsum, Analyse plus **Nowcast zwei Stunden voraus**, ein Bild alle fünf Minuten.
  Ein `GetMap` pro Ausschnitt in EPSG:3857 liefert das Bild in den fünfzehn
  Klassenfarben der DWD-Legende (0,1 bis ≥150 mm/h); ohne Schlüssel, ohne Anmeldung.
  Die Klassen werden nicht deckend gemalt, sondern
  **nach Stärke abgestuft** (Niesel 4 %, Starkregen 100 %, `radar.ALPHA`): bei einem
  Viertelauflösungsbild wäscht sonst schon 0,2 mm/h die ganze Stadt grün – an Hamburg
  und Mainz ausgemessen. Für den Look `VGA 256` wandern die fünfzehn Klassen samt
  Zwischentönen zusätzlich in die Kartensatz-Palette (`maps.map_palette(radar.RAMP)`),
  damit ein Regenband seine Farbe behält statt in Waldgrün zu dithern; andere Looks
  dithern die Klassen in ihre eigene Palette. Das Legendenfeld unten rechts zeigt
  Rampenstufe, Uhrzeit und Abstand zu jetzt (`JETZT`, `-1:10`, `+0:40`).

  Die gültigen Zeiten und das Abdeckungsgebiet kommen aus den Capabilities des
  DWD-GeoServers (~1 MB, einmal pro Start und dann alle 30 Minuten; die Zeitachse läuft
  drei Tage zurück und zwei Stunden voraus). Dazwischen wird das Nowcast-Ende einfach mit
  der Uhr fortgeschrieben und zusammen mit den Bildern gespeichert - der Server antwortet
  gemessen in 0,2 bis 20 s, da fragt man nicht für jede Taste. Abgefragt wird **doppelt so groß wie der Bildschirm** um
  einen auf eine halbe Kachel gerasteten Mittelpunkt: ein paar Pfeiltasten panen dann
  aus demselben Bild, statt für jeden Tastendruck neu zu fragen. Bilder liegen unter
  `~/.cache/monocell/radar/` (~30 kB, 240 Stück) und sind danach offline da; geholt
  wird im Hintergrund, solange das alte Bild steht – die Karte blockiert nie. Der
  Nowcast schiebt sich von selbst weiter (alle 20 s geprüft, neues Bild alle 5 min).
  Ausserhalb der DWD-Abdeckung sagt das Feld „NUR UEBER DEUTSCHLAND“.
  Daten: © Deutscher Wetterdienst, `maps.dwd.de`, frei nutzbar (CC BY 4.0); der
  Kartenstil bleibt OSM bzw. der gewählten Quelle.
* **YouTube** – Suche über `yt-dlp` (auch Video-Links), Ergebnisliste mit Thumbnail,
  Kanal, Dauer und Aufrufen; Wiedergabe lädt max. 480p in den Cache und öffnet den
  Video-Player. **Für dich** (Button, `F3`) zeigt die persönlichen Vorschläge des
  angemeldeten Kontos von `youtube.com/feed/recommended` – höchstens 25 normale
  Videos, Shorts und Mixe werden aussortiert, die Liste ist 15 Minuten gecacht.
  Dafür in Einstellungen → YouTube `Firefox`, `Brave`, `Chromium` oder `Chrome`
  wählen (dort bei YouTube angemeldet; Firefox braucht keinen Keyring) oder eine
  exportierte Netscape-`cookies.txt` angeben. Keine API, keine Passwörter;
  `yt-dlp` sollte aktuell sein.
* **Musik** – Ordner-Playlist, Transport, Spulen, Lautstärke, Live-Spektrum
  (Goertzel-Bänder, in Python). Ton geht über PipeWire/PulseAudio/ALSA
  (`pw-cat --raw` → `pacat` → `aplay`, mit automatischem Fallback).
* **Paint** – ASCII-Art malen: Stift, Linie, Rechteck, Oval, Füllen, Radierer,
  Text und Pipette, Undo/Redo, drei Pinselmodi (`char`; `ramp` nimmt die Dichte aus
  dem Stiftdruck; `smart` nimmt `- | / \` aus der Richtung), 16 Text- und 16
  Hintergrundfarben plus „kein Hintergrund“. Dokumente sind `.mcpaint`-JSON und
  lassen sich als `.txt` oder `.ans` exportieren. Auf der Konsole liest Paint Stift
  und Touchscreen eines Convertibles direkt über evdev, solange es den Fokus hat
  (die Geräte werden gegrabbt, damit mousedev aus dem absoluten Tippen keinen
  wandernden Zeiger macht): Druck ist Tintendichte und Pinselgröße, das
  Radierer-Ende radiert. Im Terminal arbeitet die Maus wie sonst.
* **Snake** – klassisches Schlangenspiel im Zellenraster: Pfeile/WASD, Futter
  fressen, länger werden, Highscore. `Space` pausiert, `R` startet neu.
* **Jump** – kleiner Plattformer mit drei Leveln, Münzen, Stacheln und drei
  Leben. Pfeile/WASD laufen, `Space`/`↑` springen, `S`/`↓` stoppen, `P` pausiert.
  Die Level liegen als ASCII-Karten in `monocell/apps/jump.py` und lassen sich
  dort direkt erweitern.
* **JezzBall** – die Spielfläche teilen, während die Bälle umherfliegen: eine Wand
  wächst von der Zielfläche aus nach beiden Seiten (ganze Zeile oder Spalte), ein
  Ball, der sie beim Wachsen berührt, zerstört sie und kostet ein Leben. Jede
  eingeschlossene Fläche ohne Ball wird gefüllt und zählt; 75 % räumen das Level,
  danach kommen ein Ball und etwas Tempo dazu. Pfeile/WASD zielen, `Space`/Linksklick
  baut waagerecht, `Enter`/Rechtsklick senkrecht – das Fadenkreuz zeigt vorher, wie
  weit beide reichen. `P` pausiert, `R` startet neu, `Q` beendet.
* **Spiele (extern)** – Startmenü → Games startet die installierten Spiele
  **bildschirmfüllend und ohne Fenster**: Dungeon Crawl (DCSS), Cataclysm, Brogue,
  NetHack, Doom (Text über `doom-ascii`, Grafik über Chocolate Doom), OpenArena,
  Quake 3 Arena (ioquake3, braucht die Retail-Daten in `~/.q3a/baseq3/`), vitetris,
  Nudoku, FreeSweep, Solitaire, Pac-Man, nInvaders und Moon Buggy. Textspiele
  übernehmen kurz die Konsole (wie der Lockscreen), Grafikspiele nutzen SDL/KMSDRM;
  nach dem Beenden ist der Desktop wieder da. **OpenArena** läuft über **Quake3e** mit
  internem 800×600-Render und linearem Upscale auf 1024×768 (`r_fbo 1`,
  `r_renderScale 3`); die freien OpenArena-0.8.8-Daten liegen unter
  `/usr/local/share/openarena-0.8.8`. Ohne Quake3e fällt es auf ioquake3 zurück.
  **Quake 3 Arena** nutzt Quake3e, sobald die Retail-Daten in `~/.q3a` liegen.
  **Half-Life** läuft über **Xash3D FWGS** (i386) mit den Steam-Daten unter
  `/usr/local/share/half-life/valve`; das Spiel liegt unter Games → Half-Life.
  Doom läuft mit Freedoom; Quake 3 erklärt ohne Daten, wohin die `pak*.pk3` gehören,
  und bietet OpenArena an. Ein Befehl wird dort gesucht, wo die Distribution ihn
  hinlegt: erst der eingetragene Pfad, dann `PATH`, dann `/usr/local/games`,
  `/usr/games`, `/usr/bin` und `/usr/local/bin` (Debian vs. Fedora). Auf
  Fedora/Nobara installiert `sudo deploy/nobara/install-games.sh` die Pakete und
  kopiert die kleinen Konsolenspiele, die es nur in Debian gibt, nach
  `/usr/local/games`.
* **System** – Hardware, CPU-Kerne, Speicher, Datenträger, Netz, Batterie (mit
  Restzeit/Ladezeit), Temperatur, **Lüfterdrehzahl**, Prozessliste (SIGTERM/SIGKILL)
  und die eigenen Fenster samt Timern/Threads.
* **Pi Benchmark** – Machin in reiner Ganzzahl-Arithmetik, ein Prozess pro Kern, prüft
  Ziffern und Checksumme; Kerntemperaturen und Lüfter als ASCII-Graphen, auf Wunsch als
  Dauerlauf (5–60 min) mit Zusammenfassung.
* **Systemtest** – 21 Hardware-Checks (CPU, RAM, SSD, Akku, Netz, Funk, Display, Ton,
  Sensoren, Tastatur, TrackPoint, …) mit Metriken und Fortschritt; `m` prüft den freien
  RAM, die ThinkVantage-Taste öffnet ihn.
* **About** – warum dieses X61s existiert.
* **Network** – WLAN-Liste mit Signalstärke und Sicherheit, verbinden (maskierter
  Passwort-Dialog), trennen, Radio an/aus und Rescan über NetworkManager (`nmcli`);
  erkennt Captive Portals (`sign-in`) und öffnet sie per `p`/Portal im Browser;
  Bahn-Netze (WIFI@DB, WIFIonICE) auch ohne Redirect, mit der richtigen Login-Seite.
* **Bluetooth** – Adapterstatus (Name, Adresse, BT-Version), Geräte in der Nähe mit
  Signalstärke und Batteriestand, koppeln, verbinden/trennen, vertrauen und entfernen;
  während des Scans aktualisiert sich die Liste, `d` macht den Rechner 3 Minuten lang
  auffindbar (z. B. fürs Handy). Läuft über `bluetoothctl` (BlueZ) samt Pairing-Agent.
* **Updates** – Debian-Updates suchen und installieren: Liste ohne root
  (`apt list --upgradable`), Sicherheitsupdates zuerst, alte → neue Version und die
  letzte Suche. `Check` erneuert die Paketlisten, `Install all` installiert nach
  Rückfrage mit Fortschritt und Log – „Install all" erneuert die Listen zuerst, es
  wird nie ein Paket entfernt, geänderte Konfigurationsdateien bleiben erhalten.
  Läuft über `/usr/local/sbin/monocell-apt` und eine sudoers-Regel aus
  `deploy/x61s/install-extras.sh`; ohne die ist die App nur lesend. Meldet, wenn ein
  Reboot nötig ist.
* **Einstellungen** – Erscheinungsbild-Editor im Stil von Windows 95/98 (siehe unten),
  Taskleiste, Rahmen, Schatten, Uhr, Hintergrund inkl.
  Background-Reiter mit Regen-Dichte/-Geschwindigkeit/-Zufall, Symbole, Bild-/Video-Modus (inkl.
  ASCII-Zeichensatz), Browser-Grafikmodus (Chromium/Brave-Pfad), Google-Calendar-Adresse,
  opencode-Befehl/Host.

## Wechselmedien

Steckt ein USB-Stick, eine SD-Karte oder ein Microdrive im PC-Card-Schacht, taucht
er im Dateimanager unter **DRIVES** auf: Klick mountet und springt hinein, Rechtsklick
bietet Mount/Unmount. Der frühere Dialog beim Einstecken ist ab Werk **aus** (er kam bei
jedem Start); einschalten unter Einstellungen → Desktop → *Ask to mount removable
media*. Gemountet wird über **udisks2**
(`udisksctl`): Mountpoint unter `/media/<benutzer>/<LABEL>`, Rechte für vfat/ntfs,
fstab-Regeln beachtet – das ist derselbe Weg, den eine Desktop-Umgebung nimmt.
Erkannt wird über `lsblk` (alle 4 s im Hintergrund): alles mit Dateisystem, was
entfernbar ist (RM-Flag, Hotplug oder USB/mmc/PC-Card-Bus). Die Systemplatte und ihre
Partitionen sind ausgeschlossen, Swap und CD-ROMs ohne Medium ebenso.

Abgemeldet wird im Dateimanager per Rechtsklick auf das Laufwerk („Unmount“); war man
gerade darin, springt die Ansicht nach `~`, damit kein toter Pfad stehen bleibt. Ein
busy-Fehler (Datei noch offen) kommt als Toast. Auf dem X61s erlaubt die Polkit-Regel
`50-monocell-media.rules` (aus `deploy/x61s/install-login.sh`) das Mounten ohne
Passwort-Agent – auf der Konsole gibt es keinen.

**Langsame Karten:** FAT schreibt beim `close` alle schmutzigen Seiten der Partition
zurück (Mountoption `flush`). Eine 188-MB-Datei auf einem CF-Microdrive in PIO2 braucht
dafür Minuten – wer Monocell währenddessen beendet, lässt einen Thread in Disk-Sleep
zurück, und der Prozess kann erst sterben, wenn der Kernel die Seiten los ist (die
Login-Aufforderung kommt erst danach). Deshalb fragt Monocell beim Beenden/Rebooten,
wenn noch eine Kopie läuft („Copy still running … Stop and exit“), und **nur auf
solchen Dateisystemen** (vfat/exfat/ntfs bzw. Mountoption `flush`) macht der
Kopiervorgang alle 8 MB ein `fsync`, damit beim Schließen nie mehr viel offen ist. Auf
ext4/tmpfs wäre das nur Ballast: dort kehrt `close` sofort zurück, und ein fsync alle
8 MB machte eine Kopie auf dem X61s fünfmal langsamer (5,6 s statt 0,9 s für 300 MB).
Kopiert wird über `sendfile`, also so schnell wie `shutil.copy2`; vor dem ersten Byte
wird geprüft, ob der Platz reicht („not enough space“, statt nach Minuten mit ENOSPC
abzubrechen).

## Farben und Darstellung

Die Oberfläche benutzt ausschließlich 16 Palettenfarben. In modernen Terminals werden sie
per **OSC 4** live umprogrammiert (Palette in den Einstellungen ändern wirkt sofort), im
Truecolor-Modus werden die RGB-Werte direkt gesendet. Auf dem **Linux-VT** gibt es nur
8 Hintergrundfarben und die Palette wird per `ESC ] P` gesetzt – monocell sortiert die
Palette dafür intern so um, dass alle Flächenfarben in den Slots 0–7 liegen.

**Appearance** (Einstellungen → Appearance) funktioniert wie der Darstellungsdialog von
Windows 95/98: oben ein kleiner Live-Desktop mit allen Elementen (Desktop, aktives und
inaktives Fenster, Titelleisten, Buttons, Menü, Auswahl, Eingabefeld, Scrollbar,
Fortschrittsbalken, Toast, Taskleiste, Schatten, Mauszeiger, Signalfarben). Ein Klick auf
die **Buchstaben** eines Elements wählt dessen Textfarbe, ein Klick auf seine **Fläche**
die Hintergrundfarbe; alternativ über die Item-Liste. Darunter stehen die 16 Farben so,
wie ein Kernel-VT sie hat: **8 Hintergrundfarben** und **8 reine Textfarben** (rechts
steht, wie viele der 8 Hintergründe tatsächlich von Flächen bemalt sind und wie viele der
16 Einträge belegt sind). Klick auf
eine Farbe = dem Element zuweisen, die RGB-Regler/Hex ändern die Farbe selbst, Rechtsklick
= Farbe nur bearbeiten. Die 16 Farben sind gemeinsame Farbtöpfe: „used by“ zeigt, welche
Elemente sich eine Farbe teilen. Wird eine Textfarbe als Hintergrund gewählt, tauscht
monocell sie in die Hintergrundreihe, solange dort eine Farbe frei von Flächen ist – mehr
als 8 Flächenfarben lehnt der Editor ab. **New colour** (Taste `n`) gibt einem Element
eine eigene Farbe: ist noch ein Topf frei, wird die aktuelle Farbe dorthin kopiert (das
Aussehen bleibt, danach die Regler bewegen). Sind alle 16 belegt, bietet ein Menü die
Töpfe an (unten die, deren Verlust am wenigsten auffällt – Schatten zuerst, Text zuletzt);
die bisherigen Nutzer wandern auf die nächstliegende Farbe. Tastatur: ↑/↓ Element,
Leertaste Hintergrund/Text, ←/→ Farbe, `R/G/B` bzw. `r/g/b` ±8, Enter Hex.

Voreinstellung „Ember“: Anthrazit/Grau plus Orange als Akzent. Weitere Presets:
Graphite Blue, Amber CRT, Green Phosphor, CGA, Gruvbox, Nord, Paper und **Matrix**
(grün, schaltet automatisch den animierten Regen-Hintergrund ein).

**Hintergrund** (Einstellungen → **Background** oder Rechtsklick auf den Desktop):

| Modus | Bedeutung |
|---|---|
| `logo` | dezentes Monocell-Zeichen (Standard ohne Wallpaper) |
| `plain` | nur die Desktop-Farbe der Palette |
| `image` | Wallpaper-Bild, als Graustufen-Cover-Crop gedimmt |
| `matrix` | fallende Zeichen (Halbbreiten-Katakana, auf dem VT ASCII) |
| `auto` | Bild, falls gesetzt, sonst Matrix beim Matrix-Theme, sonst Logo |

**Fenster:** Das fokussierte Fenster hat eigene Farben für Körper, Titelleiste und Buttons
(„Window (focused)“, „Title bar (active)“, „Buttons (focused win)“); in den Presets liegt
es eine Palettenstufe heller als die anderen. Gleiche Farbe wie „Window“ schaltet das ab. Scrollbars sind bedienbar: Klick auf
die Leiste springt dorthin, das Ziehen des Griffs scrollt (auch über das Ende hinaus).
**Symbole:** Einstellungen → Desktop → „Symbols“. Mit `on` (Standard in Terminals) benutzt
die Oberfläche einbuchtige Unicode-Symbole (▤ ◉ ✉ ✎ ¶ ▦ ▣ ▶ ♪ ⚙); das Terminal holt
fehlende Glyphen per Fontconfig-Fallback. Auf dem Linux-VT ist es automatisch `off`
(reines ASCII), ebenso mit „Strict ASCII“.

**ASCII-Zeichensatz** für Bilder/Video: `full` nutzt den kompletten druckbaren
ASCII-Vorrat (77 Zeichen, nach Helligkeit sortiert), `simple` die alte 16er-Rampe,
`shades` die Unicode-Schattierungen ░▒▓█ (deutlich ruhigeres, fotografischeres Bild).

Bilder/Videos werden ausschließlich auf die 16 Palettenfarben abgebildet – **kein
globaler Farbfilter, keine Sättigungs-/Kontrastanhebung**. Ein Theme (Preset) lädt nur
diese 16 Farben (plus die Cursor-Farbe); fokussierte Medienfenster behalten ihre Farben,
nur die Titelleiste wird hervorgehoben. Die Matrix-Regentropfen nutzen die grüne Rolle
der Palette; Dichte, Geschwindigkeit und Zufall sind in den Einstellungen regelbar.

## Installation

```sh
./install.sh            # nach ~/.local/bin, Desktop-Eintrag, Icon
```

Für den **Kernel-VT** (ohne X/Wayland): von einem anderen VT oder per SSH

```sh
sudo systemctl start getty@tty2     # Anmeldung auf VT2
# dort einloggen und starten:
monocell            # nach ./install.sh
```

Damit die Maus auf dem VT funktioniert, muss der Benutzer in der Gruppe `input` sein
(monocell liest `/dev/input/mice`, zeichnet den Zeiger selbst):

```sh
sudo usermod -aG input $USER        # neu einloggen
```

Für UTF-8-Eingabe (Umlaute) auf der Konsole: `sudo kbd_mode -u` (dauerhaft z. B. per
`/etc/rc.local` oder systemd-Unit).

Für eine schärfere Schrift auf dem VT: `sudo setfont ter-116n` (kbd/fonts-Paket) und
`sudo dpkg-reconfigure console-setup`. **Mehr Zeilen und Spalten** gibt es mit einem
kleineren Font: Monocell bringt Terminus **6x12**, 8x14, 8x16 (auch fett), 10x20 und
12x24 mit (OFL) – unter Einstellungen → Appearance → Theme → *Font* steht hinter jedem
Eintrag, welches Raster er auf dem aktuellen Bildschirm ergibt. Mit 6x12 zeigt der
X61s **170x64** statt 113x48 Zeichen; ASCII-Bilder und Video gewinnen dadurch
deutlich (Fenster mit `Alt+M` maximieren, laufendes Video setzt sich neu). Noch
kleiner ist Monocells eigene Schrift **minimal-cell** (5x7, mit einer Zeile mehr
Abstand auch 5x8): alle ASCII- und Latin-1-Zeichen, Umlaute, Rahmenlinien,
Schattierungen und Blöcke in 5x7 Pixeln – **204x109** Zeichen auf dem X61s. Sie wird
von `tools/make_minimal_cell.py` aus einer Pixelvorlage erzeugt. monocell braucht kein `gpm`, kein X, kein
Framebuffer-Programm – nur eine Konsole mit ANSI-Farben. Für den Grafikmodus des
Videoplayers muss der Benutzer in der Gruppe `video` sein (Schreibrecht auf `/dev/fb0`).

## Architektur

```
monocell/
  term.py      Rohmodus, Eingabe-Parser (Tasten, SGR-Maus, Bracketed Paste),
               Diff-Renderer, Farb-Backends (truecolor/palette/linux/ansi)
  screen.py    Zellpuffer + geclippte Canvas-Views
  theme.py     Palette, Rollen, Presets, Konfiguration
  loop.py      Event-Loop: Dateideskriptoren, Timer, Thread-Handoff
  wm.py        Fenster, Z-Order, Ziehen/Größenändern/Andocken, Taskleiste,
               Startmenü, Popups, Toasts, Dialoge
  widgets.py   Buttons, Scrollbars, Textfelder, Listen, Menüs
  textarea.py  mehrzeiliger Editor (Umbrechen, Undo, Auswahl, Suche)
  formula.py   sichere Ausdrucksauswertung (kein eval)
  imaging.py   Dekoder (Pillow/ffmpeg/eigenes PNG/PPM/BMP) + Dithering-Modi
  audio.py     ffmpeg→PCM, Taktung in die Senke, Spektrum
  fbmode.py    Grafikmodus: KD_GRAPHICS, Framebuffer, ffmpeg-Filtergraphen der Looks,
               OSD mit 3x5-Pixelschrift
  vt.py        VT-Emulator (auch vom Test-Harness benutzt)
  web.py       lite- und CDP-Engine, DOM→Blockmodell
  gcal.py      iCalendar-Abo (Google Calendar) mit RRULE-Expansion und Cache
  maps.py      OSM-Kacheln, Kachel-Cache, Web-Mercator, Kartensatz-Palette,
               Ortssuche (Nominatim); ohne Terminal, damit testbar
  apps/        files browser terminal editor writer sheet pdf calc calendar viewer
               video maps music system bench settings appearance opencode snake jump …
tools/
  snap.py      Headless-Harness: PTY + VT-Parser + PNG-Renderer, Skripte aus Tasten/Maus
  imgtest.py   Bildpipeline offline testen
tests/         unittest (Formeln, VT, Eingabe, Canvas, Dithering, Palette)
```

Jede App läuft kooperativ im selben Prozess; blockierende Arbeit (HTTP, Bilddekodierung,
SSH/opencode, ffmpeg) läuft in Worker-Threads und wird über die Event-Loop
zurückgemeldet. Kindprozesse (Shell, ffmpeg, Browser) werden über Filedeskriptoren
eingebunden. Der **System**-Monitor zeigt diese Nebenläufigkeit an.

## Tests

```sh
python3 -m unittest discover -s tests -v
python3 tools/snap.py 128x48 "wait 1; shot desk; key f12; shot menu"
```

`tools/snap.py` startet monocell in einer PTY fester Größe, füttert Tasten- und
Mausereignisse ein, parst die Ausgabe mit dem eingebauten VT-Parser und rendert PNGs –
so lassen sich beliebige Auflösungen und Seitenverhältnisse reproduzierbar prüfen.
`tools/memcheck.py` misst den Speicherbedarf (im Leerlauf ~25 MB RSS; siehe unten).

## Text-Login, Reboot und Energie

Auf dem X61s gibt es einen echten Text-Login: `getty` auf tty1–3, **Fingerprint** über
PAM (`pam_fprintd`, Passwort bleibt Fallback) und nach dem Login startet monocell auf
tty1. Der Ablauf ist: **Benutzername eingeben, Enter, dann den Finger über den Sensor
ziehen** (das Login-Fenster sagt das auch). Für den Wischsensor sind 3 Versuche und
45 s Zeit eingestellt (`install-extras.sh`, änderbar über `FPRINT_TRIES`/`FPRINT_TIMEOUT`);
Debian stand vorher auf 1 Versuch / 3 s, da war ein leicht schräger Wisch sofort vorbei. tty2/tty3 bleiben normale Shell-Logins (Rettungsweg/SSH). Das Startmenü bietet
**Reboot** und **Shut down** (mit Rückfrage, per Polkit für den Benutzer freigegeben).
Beim Beenden von monocell endet die Sitzung und der Login erscheint wieder.
Ein loginloser Kiosk-Modus ist optional: `install-vt.sh --kiosk`.

**Sperren und Energie:** Das Startmenü hat **Lock screen** (`vlock -a`, Passwort/
Fingerprint über PAM) und **Suspend**. Bei 20 %, 10 % und 5 % Akku kommt ein
Hinweis, bei 3 % suspendiert Monocell nach kurzer Ankündigung (abschaltbar unter
Einstellungen → Desktop → *Suspend when the battery is critical*).

**Login-Screen:** `tools/make_issue.py` schreibt `/etc/issue` mit der Theme-Palette
(OSC), der MONOCELL-Wortmarke in Theme-Farben, Hostname, Debian-Version, Datum/Uhrzeit
und dem Fingerabdruck-Hinweis, zentriert für die Konsolengröße.
`sudo deploy/x61s/install-extras.sh --user NAME` installiert ihn (dazu die
`=`-Reparatur im 3270-Konsolenfont, den Update-Helfer und die Fingerprint-Optionen),
`--issue-only` erzeugt ihn nach einem Theme-Wechsel neu, `--uninstall` baut alles
zurück.

## Auf dem X61s (Kernel-VT)

`deploy/x61s/` installiert monocell als eigenes Konsolen-Frontend (eigener VT, optional
ohne grafische Session). Kurzfassung:

```sh
sudo deploy/x61s/install-vt.sh --user ariedel      # Dienst auf tty2
# oder vom Arbeitsrechner:
./deploy/x61s/deploy-from-workstation.sh ariedel@x61s
```

**Zellgröße:** Auf dem Kernel-VT meldet `TIOCGWINSZ` keine Pixelmaße; die Zellhöhe/Breite
kommt deshalb aus dem geladenen Konsolenfont (Fixed 8×16 → 2,0; IBM 3270 9×16 → 1,78;
Terminus 6×12 → 2,0).
Videos, Bilder, PDF-Seiten und der Desktop-Hintergrund rechnen damit und bleiben
unverzerrt – ein 4:3-Video füllt im Vollbild ein 4:3-Blatt ohne Ränder. Ein eigener
Wert lässt sich unter Einstellungen → Images & video setzen (0 = automatisch).

`--no-desktop` stellt auf `multi-user.target` um und deaktiviert den Displaymanager
(Rollback wird angezeigt). Ein **alternativer GRUB-Eintrag** („MONOCELL - TUI“)
bootet in eine **Text-Anmeldung** (Fingerprint/Passwort) und startet danach monocell,
ohne den Standard-Boot zu ändern: `sudo deploy/x61s/install-grub-entry.sh`, danach
`sudo deploy/x61s/install-login.sh --user NAME`. Für die Zwischenablage per Handy:
`sudo deploy/x61s/install-kdeconnect.sh --user NAME` (installiert KDE Connect, Xvfb
und xclip). `--lowmem` schaltet nur die Fenster-Schatten ab; die X61s-Session startet ohne den
Schalter, Video läuft mit der eingestellten Bildrate. Aussehen, Bildmodus und
Web-Engine bleiben deine Einstellungen.
Details, Maus-/Tastaturhinweise und Deinstallation: `deploy/x61s/README.md`.

## Grenzen

* Nur ASCII-Zeichen: Unicode-Boxen, Blöcke und Emoji werden auf ASCII abgebildet.
  Umlaute bleiben erhalten (abschaltbar über „Strict ASCII“).
* Auf dem Linux-VT sind nur 8 Hintergrundfarben möglich; die Palette wird entsprechend
  umsortiert. Unter `TERM=linux` kann das Bild daher anders wirken als im Terminal.
* Google Calendar ist **reines Abo** (iCal, nur Anzeige): kein Anlegen, kein Löschen,
  kein lokaler Speicher (`calendar.json` wird nicht mehr verwendet).
* opencode läuft standardmäßig lokal; für eine SSH-Instanz muss der Host in den
  Einstellungen stehen und der SSH-Key hinterlegt sein. Ist er nicht erreichbar, startet
  die lokale Installation.
* Video-Ton läuft über eine Pipe mit 250 ms Vorlauf; Pause/Spulen sind dadurch um diesen
  Betrag „weich“, dafür exakt und ohne Dropouts.
* Kein GPU-Zugriff, keine Bilder als Grafikprotokoll – alles bleibt Text.
* Der Writer kennt bewusst kein Kursiv: die Linux-Konsole stellt es nicht dar und der
  IBM Proprinter (PPDS) kann es nicht drucken.

## Fernsteuerung: TRD

[**TRD — Text Remote Desktop**](https://github.com/3p1cball-code/trd) zeigt den
Bildschirm eines Monocell-Desktops in einem Fenster auf einem anderen Rechner: die
Zellmatrix geht als Diff durch einen SSH-Tunnel, gezeichnet mit der PSF-Schrift des
Ziels, dazu der Ton. Der Server steckt in Monocell (`monocell/remote.py`, nur auf
127.0.0.1 mit Zufallstoken, Metadatei `~/.cache/monocell/trd.json`); der Client ist
ein eigenes Repo (PyQt6, MIT).

    ssh -L …   # passiert im Client; auf dem Ziel genügt ein laufendes Monocell
    trd --host x61s --user ariedel

## Lizenz

MIT, siehe [LICENSE](LICENSE). © 2026 Alexander Riedel.
