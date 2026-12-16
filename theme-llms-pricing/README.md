# Ora-Scan 76/100 – Theme v28 (Dez 2026)
Entwurf "Velluto v28 llms + Pricing (Entwurf)" (209707368789), Kopie von v27.
- templates/llms.txt.liquid: Navigations-Index (~1 KB), beginnt mit "# Velluto", Links laut Auftrag + Pricing + UCP via {{ agents.ucp_discovery_url }}.
- sections/velluto-pricing.liquid + templates/page.pricing.json: Preisliste live aus den Kollektionen Fahrradbrillen, Wechselgläser, Accessoires (| money), ItemList/Product/Offer-JSON-LD mit price/priceCurrency aus denselben Liquid-Werten. Seite "Pricing" (/pages/pricing, Template-Suffix "pricing") angelegt, unveröffentlicht, Titel + Einleitung in 10 Sprachen.
- sections/footer.liquid: Link auf die Pricing-Seite neben "Für KI-Agenten" (erscheint erst, wenn die Seite veröffentlicht ist).
- templates/index.json: Infotext auf ~710 Zeichen erweitert (StradaPro, Chromo, EU + CH, gratis ab 89 €, 30 Tage, Link Pricing), 10 Sprachen. Ohne JavaScript: 718 Zeichen im Abschnitt, Überschriften H1, H2, H2.
Übersprungen laut Auftrag: MCP Apps, /.well-known/ard.json, Markdown-404, WebMCP.

## Winterkollektion für KI-Agenten (16.12.2026, Theme v39 = 210544132437, Entwurf)
- agents.md: Beschreibung, "Use this store when" und Read-only-Browsing um die Winterkollektion ergänzt (italienisches Design nur bei den Brillen)
- llms.txt: Zusammenfassung + Link /collections/velluto-cycling-apparel
- page.pricing.json: Kollektion velluto-cycling-apparel ergänzt
- Seite /pages/for-ai-agents: EN-Text per pageUpdate live, 10 Übersetzungen per translationsRegister
