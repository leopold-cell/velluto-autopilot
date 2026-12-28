# Chromo PDP: Moodshots ersetzt (28.12.2026)

Outdoor-/KI-Moodshots ersetzt durch Studio-Behind-the-Scenes, Café- und UGC-Bilder (Higgsfield, 10 Generierungen).
Austausch per `fileUpdate` auf denselben Dateien (gleiche IDs und Dateinamen), daher keine Theme-Änderung nötig.
Erstes Studiobild (chromo_nero_fuomo.png) und `velluto-chromo-tint-pov.jpg` (Tönungs-Demo) unverändert.

| Datei | neues Motiv |
|---|---|
| life-nero-fumo-w | Café, Kuchen (Nero Fumo) |
| life-nero-fumo-m | Studio BTS, Mann auf Apple-Box (Nero Fumo) |
| life-bianco-lago-m | Spiegelselfie Flur, Hoodie, ohne Radklamotten |
| life-bianco-lago-w | Cappuccino im Café, Helm |
| life-bianco-viola-m | Bäckerei, Croissant |
| life-bianco-viola-w | Spiegelselfie Bad, GRWM |
| life-nero-fuoco-m | Studio BTS, trinkt Wasser |
| life-nero-fuoco-w | Zuhause Sofa, Strickpulli, ohne Radklamotten |
| slate-pass | Brille auf Studiotisch (Banner) |
| handlebar-garda | Brille auf Cafétisch mit Espresso und Kuchen |

Originale in `alt_backup/`.

## Update 2 (28.12.2026)
- Drei Bilder neu, deren Gesichter den Vorlagen zu ähnlich waren (life-nero-fumo-w, life-bianco-lago-w, life-bianco-viola-w). Neu generiert ohne Personen-Referenz, nur mit Produktbild.
- Tönungs-Demo (`velluto-chromo-tint-pov.jpg`) neu im UGC-Stil: iPhone-Blick vom Lenker auf eine Landstraße.
- Theme v43 (Entwurf, gid://shopify/OnlineStoreTheme/211330138453), Dateien in `theme_v43/`:
  - Lookbook-Titel „Ride fast, live slow.“ (Setting `look_title`)
  - Tönungs-Demo vollflächig, Stufen-Badge im Bild
  - KI-Hinweis unter den FAQ (Setting `ai_note`, 10 Sprachen per translationsRegister)

## Update 3 (28.12.2026)
- Studio-Bilder (Hover + Galerie, je 2 Dateien pro Farbe) neu: vier verschiedene Models, unterschiedliche Trikots ohne Fremdlogos. Alte in `alt_backup/studio/`.
- „Kennst du das?“: neues Tunnel-Selfie `velluto-chromo-tunnel.jpg` (neue Datei). Theme v44 (Entwurf, 211333513557) setzt `sit_image` darauf (`theme_v43/page.chromo.v44.json`). Sofa-Bild bleibt in der Galerie.
