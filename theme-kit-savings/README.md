# v42: Kit-Ersparnis in Euro statt Prozent (28.12.2026)

Theme: „Velluto v42 Kit-Ersparnis in Euro (Entwurf)“ (gid://shopify/OnlineStoreTheme/211304939861), Kopie von v41.
Datei: snippets/velluto-color-swatches.liquid

- Kit-Karten: „−32%“ → „Du sparst €47“ / „Du sparst €57“ (Label in 11 Sprachen, `t_save`)
- Vergleichstabelle: „−32%“ → „−€47“ / „−€57“ (kompakt wegen schmaler Spalten auf Mobil)
- Betrag = Summe `included_values` − Kit-Preis, berechnet je Farbe zur Laufzeit. Preise unverändert.
- Zufalls-Besucherzähler („X Radfahrer sehen sich dieses Produkt gerade an“, Math.random 4–27) samt CSS und Übersetzungen entfernt (Fake-Dringlichkeit).
