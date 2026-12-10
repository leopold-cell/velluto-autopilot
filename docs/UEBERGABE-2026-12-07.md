# Übergabe (7.12.2026) – Velluto Autopilot

Antworte Leopold IMMER auf Deutsch. Kurz, ohne Rückfragen, wo ein sinnvoller Standard existiert.

## Dauerregeln (Leopold)
- Übersetzungen IMMER per Shopify Translate & Adapt API (translationsRegister), 10 Sprachen: de, nl, fr, it, es, da, nb, sv, pl, pt-PT. Basissprache der Produkte ist Englisch.
- Shopify GraphQL ist dauerhaft freigegeben (.claude/settings.json). Nicht deswegen nachfragen.
- Kein Theme veröffentlichen ohne OK. Live-Theme (MAIN) ist per API nicht beschreibbar.
- Preise/Zahlarten nicht ohne Freigabe ändern. EK-Preise nur intern.
- Nie „Herstellerangabe“/„laut Hersteller“ schreiben (Velluto ist der Hersteller).
- Keine unbelegten Claims (wasserdicht, Aero/Pro, „italienisches Design“ bei Bekleidung, Prüfsiegel, Fake-Bewertungen, Herkunftsversprechen, Fake-Dringlichkeit).
- Alpensattel: Aufbau, Gliederung und Bildtyp 1:1 übernehmen (wie bei Trikot/Hose/Kit), Texte in eigenen Worten mit nur belegten Fakten (keine fremden Texte/Bilder wörtlich, urheberrechtlich).
- Instinct-Mails nur im Thread 1a226863af9ea9a3 an 4b5051@mail.instinct.com, nie neuer Thread.
- Higgsfield-Credits sparen.

## Theme
- v32 „Velluto v32 Bildsprache DE/AT/CH (Entwurf)“ (209894015317) = v31 + deutsche Bildvarianten für locale de ODER Land DE/AT/CH (sonst …-en Datei), auch auf Produktkarten (snippets/velluto-card-img.liquid, product-card.liquid geändert) und „Passt dazu“. Getestet: /fr+AT, /+CH, /de → DE; /+NL, /it+FR → EN; keine kaputten Bilder. Wartet auf Veröffentlichung.
- STAND 7.12. (später): v30 (209892606293) ist LIVE. Regression darin: Set-Ersparnis-Zeile beim Winter-Set fehlt. Fix in **v31 „Velluto v31 Set-Ersparnis Fix (Entwurf)“ (209893622101)**, geprüft (Kit zeigt „Einzeln €319,80, du sparst €19,90“, Socken-Badge ok). Wartet auf Veröffentlichung. Socken weiter DRAFT bis Leopolds „geh live“.
- STAND 7.12.: V29 (209830510933) ist jetzt LIVE (MAIN, per API nicht beschreibbar). Neuer Entwurf: **v30 „Velluto v30 Thermo Socken (Entwurf)“ (209892606293)** = Kopie von V29 + Socken-Highlights (hl_s1–hl_s3) und en_map für Socken-Karten in templates/product.apparel.json (Repo: theme-apparel/templates/product.apparel.json). Übersetzungen der Highlights registriert (texts/socks_highlights_tr.json). Wartet auf Veröffentlichung durch Leopold.
- v30 zusätzlich (7.12.): Pack-Kacheln mit Ersparnis-Badge + Streichpreis in der Preiszeile (Section erkennt Optionen, deren erster Wert mit „1“ beginnt), neue Sektionen Vorteile (Blöcke benefit), „Darauf kannst du dich verlassen“ (Blöcke promise), Marke (story_*), Icons in snippets/velluto-pdp-icon.liquid. Alle neuen Texte in 10 Sprachen (texts/apparel_lower_tr.py). Hinweis: Leopolds Vorschaulink 865op9eh4r51040z… zeigt die LIVE-V29, nicht v30. Bulk-Mutationen sind im MCP gesperrt.
- Live: v28 (209707368789). Fertig und getestet: **V29 „Velluto v29 Bekleidung-Feinschliff (Entwurf)“ (209830510933)**, wartet auf Veröffentlichung durch Leopold im Admin.
- V29 enthält: Trust-Bar aus auf Kollektion velluto-cycling-apparel, Alt-Text-Fallback Galerie, Chromo-Tabelle ohne Querscrollen (mobil), Nachladen von Varianten >250 über ?option_values=…&section_id=… (Kit hat 504 Varianten; in v28 sind Kits mit Trikot Braun/Gelb nicht bestellbar!).
- Quelldateien: theme-apparel/sections/velluto-apparel-pdp.liquid, theme-apparel/sections/velluto-trust-bar.liquid, theme-chromo/v2/velluto-chromo.css. Upload: stagedUploadsCreate → curl PUT → themeFilesUpsert (nur unveröffentlichte Themes).

## Bekleidung (live)
- Trikot gid://shopify/Product/11868899148117: XS–XXL (kein 3XL), 149,90.
- Hose gid://shopify/Product/11868899508565: XS–3XL, 169,90, 85 % Nylon / 15 % Elasthan.
- Kit gid://shopify/Product/11868905996629: 504 Varianten (Trikot XS–XXL × Hose XS–3XL), 299,90.
- Texte inkl. Pflegehinweise in allen Sprachen: theme-apparel/texts/*.json und build_care_no3xl.py.

## Velluto Thermo Socken – LIVE seit 7.12. (ACTIVE, Online Store, automatisch in Kollektion velluto-cycling-apparel; v31 live)
- Produkt gid://shopify/Product/11875776725333, Handle velluto-thermal-socks, Status DRAFT, Template apparel, Tags apparel/Bekleidung/winter.
- EN-Titel „Velluto Thermal Socks“, DE-Titel soll „Velluto Thermo Socken“ sein.
- Varianten: Black × M/L × Pack (1 Pair 24,90 € / 3 Pairs 49,90 €, von Leopold freigegeben), CONTINUE, nicht lagergeführt. Pack-Option in 10 Sprachen übersetzt.
- Material (Leopold): 76 % Polyacryl, 12 % Wolle, 11 % Polyamid, 1 % Elasthan. Lieferzeit 4–7 Tage bestätigt. Body in 10 Sprachen aktualisiert.
- Bilder (7.12., Aufbau wie Alpensattel-Bildset, Velluto-Look): Leopolds Foto + 6 Karten (01 Thermo, 02 Details, 03 Rippbund/Zoom, 04 Rad, 05 Materialmix %, 06 Größen M/L + Preise). DE = Produktmedien 61669900714325…61669900878165, EN = Dateien velluto-socks-0X-*-en.jpg via en_map in v30. Fotos per Higgsfield (gpt_image_2_6, Referenz Leopolds Foto, ~4 Credits). Skript: theme-apparel/design/cards_socks.py <fotoordner> <out>. Highlights-Block (v30): Illustrationen wie Alpensattel im Velluto-Look – hl_s3 Wärme (velluto-socks-hl-heat.jpg), hl_s4 Kälte (hl-cold, neu, übersetzt), hl_s1 Ferse/Spitze rot (hl-heel), hl_s2 Bund blau (hl-cuff). Higgsfield gesamt ca. 10 Credits. Regel Leopold: Velluto-Logo NUR hinten auf den Socken (Bilder 02, 04, hl-heat, hl-heel als -v2 neu erzeugt).
- Optionen Colour/Size/Black in 10 Sprachen übersetzt.
- Erledigt (7.12.): title, body_html, meta_title, meta_description in allen 10 Sprachen per translationsRegister registriert (DE-Titel „Velluto Thermo Socken“), ohne Wärme-/Material-Claims; Material-Zeile lautet „Angaben folgen“. Bei neuem EN-Body (z. B. Material) müssen die Übersetzungen neu registriert werden (Digest ändert sich).
- Fehlt von Leopold: EK/Lieferant (Alibaba-Listing „Radsport-Leistungssocken“, Custom-Logo, Oeko-Tex 100 beim Lieferanten – nicht als eigenes Siegel bewerben). „Thermo“ (Winter-Qualität) und Material laut Lieferant/Etikett von Leopold bestätigt (7.12.). Offen nur: Live-Gang-OK; dann Status ACTIVE + Online Store veröffentlichen (Produkt ist aktuell in keinem Verkaufskanal).
- Vorbild Struktur: alpensattel.de/products/thermo-socken (Beschreibung, Produktdetails, Highlights) – nur eigene Worte, keine fremden Claims (deren Material Polyacryl/Wolle gilt nicht für uns).

## Sonstiges offen
- ora Front: Site velluto-brand.com (3213dafb-…), Mail an hello@ora.ai gesendet (Thread 1a249e9a47c95b5c) zur Shopify-Anbindung. Antwort abwarten, keine DNS-Änderung ohne OK.
- Täglicher Instinct-Check: Sheet 1WZ0-xleXb8OmTd0VNhdrklC_5TJEbmYUh3nCGVIJl24, still bleiben wenn nichts Neues.

## So wurde Bekleidung gebaut („wie zuvor“) – für die Socken genauso
- Vorbild Aufbau: alpensattel.de/products/thermo-socken (und thermounterwaesche): Galerie → Titel/Preis → Varianten → Lieferhinweis → Beschreibung als Akkordeon (Beschreibung, Highlights, Produktdetails, Größentabelle & Pflege, Versand) → „Die Highlights“-Block → Vorteile „Auf einen Blick“.
- Template: product.apparel (Section theme-apparel/sections/velluto-apparel-pdp.liquid), Look der Night-Glow-Seite. Socken bekommen templateSuffix apparel (schon gesetzt).
- Produktbilder SELBST GENERIEREN mit Features & Benefits (Feature-Karten), Deutsch zuerst, Englisch für alle anderen Märkte. Skripte: theme-apparel/design/cards.py, cards_jf.py (Features), cards_jc.py (Farben); Beispiele theme-apparel/design/cards/*-de.jpg; Logo theme-apparel/design/logo_black.png. Fonts: Inter (/usr/share/fonts/opentype/inter/). Sprachabhängige Bilder werden pro Sprache über die Galerie-Zuordnung (va_map) ausgespielt – siehe Section.
- Lifestyle-/Model-Bilder bei Bedarf mit Higgsfield (Credits sparen, erst Kosten schätzen).
- Inventar: wie bei den anderen Bekleidungsprodukten.
- Design-Skills: artifact-design / brand-voice / marketing-Skills sind im Account vorhanden (Skill-Tool).

## Velluto Fleece-Sturmhaube (P013) – LIVE seit 8.12. (ACTIVE, Online Store, manuell in Kollektion velluto-cycling-apparel; Sheet P013 = angelegt; SEO-Bot informiert)
- Auftrag Leopold direkt (Link P013, Shanghai Xianzhou, „ohne Velluto Logo“). Achtung: Instinct hatte P013 um 09:33 als abgelehnt (zugunsten P012) gemeldet, Leopold hat danach den P013-Link geschickt.
- Produkt gid://shopify/Product/11876343513429, Handle velluto-fleece-balaclava, DRAFT, Template apparel, Tags apparel/Bekleidung/winter, 1 Stück 19,90 € / 2 Stück 34,90 € (Streichpreis 39,80; Option Pack, übersetzt; freigegeben Leopold 7.12.), 5 Farben × One Size, CONTINUE, nicht lagergeführt.
- Bilder: logofrei per Higgsfield (gpt_image_2_6, Referenz Lieferantenbild 14, 10 × 0,75 Credits), keine Lieferantenfotos. Karten DE als Produktmedien, EN in Dateien; Skript theme-apparel/design/cards_balaclava.py.
- en_map-Einträge für EN-Karten stehen in theme-apparel/templates/product.apparel.json; im LIVE-Theme v32 (MAIN, API-gesperrt) noch NICHT eingetragen -> im Theme-Editor (Produktseite apparel, „Englische Bilder“) anhängen oder in nächster Theme-Kopie.
- Texte EN + 10 Sprachen registriert (Titel DE „Velluto Fleece-Sturmhaube“), Optionen übersetzt. Lieferzeit 4–7 Tage (Leopold 7.12.), Inhalt-Zeile ergänzt, Body in 10 Sprachen neu registriert. Material 90 % Polyester, 10 % Elasthan (Leopold 7.12.), in 10 Sprachen. Offen: nur „geh live“ -> Status ACTIVE + Online Store (+ ggf. Märkte/Kataloge prüfen).
- Farben erscheinen als Text-Buttons, weil die Option-Value-IDs nicht in colour_map des Live-Themes stehen (Theme-Editor oder nächste Theme-Kopie).
- 9.12.: **v33 „Velluto v33 Sturmhaube Farbkreise + EN-Karten (Entwurf)“ (210048352597)** = Kopie v32 + colour_map für Sturmhaube (5 Farbkreise), en_map für 6 Sturmhauben-Karten, neue Einstellung pack_unit_piece („[price] pro Stück“, 10 Sprachen) – Section nutzt pack_unit („pro Paar“) nur bei product.type mit „Sock“. Getestet: /de Farbkreise + „17,45 € pro Stück“, NL-Land EN-Karten, Socken weiter „pro Paar“. In v32 (live) steht bei der Sturmhaube fälschlich „pro Paar“ -> v33 veröffentlichen. Repo-Template jetzt = v33-Stand.
- 9.12.: **v34 „Velluto v34 Homepage Winter (Entwurf)“ (210048418133)** = Kopie v33 + Homepage Winter: Hero (dynamic_grid_RTpw6t) mit Banner A (Produkt-Stillleben Sturmhaube + StradaPro Nero + Socken; Dateien velluto-winter-hero-desktop-v2.jpg / -mobile-v2.jpg, Verlauf eingebrannt, kein Text im Bild), Tag-Pill, Headline „Warm durch den Winter.“, 3 Häkchen, roter runder Button -> /collections/velluto-cycling-apparel; StradaPro-Slider ersetzt durch Winterkollektion (5 Produkte, Karussell) + roter Button darunter. Alle Texte in 10 Sprachen per translationsRegister (texts/home_winter_tr.json). Template-Stand: theme-apparel/templates/index.v34.json. Kollektion velluto-cycling-apparel jetzt MANUAL sortiert (T-Shirt zuletzt). T-Shirt: quadratisches Erstbild. SEO-Session: Winter-Blogfokus bis März übergeben.

## Stand 9.12. nachmittags
- **Regel (Leopold 9.12.): Auf allen Bildern dürfen nur Velluto-Brillen zu sehen sein** (StradaPro/Chromo). Bei KI-Bildern immer StradaPro-Referenz mitgeben (Higgsfield media 59d5f275… Freisteller Nero, 944a9a5a… Model).
- v34 ist LIVE (von Leopold im Admin veröffentlicht). v35 (210069225813) = v34 + Sturmhaube „2. Farbe“ beim 2er-Pack (fügt zwei Einzelvarianten hinzu) + bergauf.cc-Testbericht direkt unter dem Hero (Section velluto-press-quote) + Handschuh-Vorlage (en_map, „pro Paar“). Wartet auf Veröffentlichung.
- Automatischer Rabatt „Sturmhaube 2er-Pack (Farben frei kombinierbar)“ (DiscountAutomaticNode/1860078928213): 12,32 % auf die 1-Stück-Varianten ab 2 Stück = 34,90 € für 2, kombinierbar. Live.
- P014 Thermo-Radhandschuhe (Product/11885024248149) als ENTWURF: 8 Bilder (Packshot, 🤌-Geste Comer See, 4 Karten DE + EN-Karten als Dateien, Fahrer + Winter-Set mit StradaPro). Preis-Vorschlag 29,90 / 2 Paar 49,90 (59,80) – Freigabe offen. Lieferant (ohne SPORT, Velluto-Druck grau, Größentabelle) NICHT angefragt. Übersetzungen folgen nach Freigabe.

## Stand 10.12. früh
- Handschuhe P014 (velluto-thermal-cycling-gloves) ACTIVE, im Onlineshop veröffentlicht, Winter-Kollektion Platz 2.
- v35: Vergleichstabelle (Block „Vergleich Zeile“) + Material Kälte/Wärme (Block „material“) auf der Handschuh-PDP, 10 Sprachen übersetzt. Template product.apparel hat 49/50 Blöcke.
- v35 ist weiterhin NICHT veröffentlicht. Leopold muss im Admin veröffentlichen (Onlineshop → Themes → v35).
- Meta Static Ads Handschuhe: ads-winter/ (6 Motive, 4:5 + 9:16, DE + EN, Texte in ANZEIGENTEXTE.md). Keine Higgsfield-Credits verbraucht.
