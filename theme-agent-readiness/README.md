# Agent-Readiness (Ora-Scan 60/100) – Theme v27, Dez 2026

Auftrag: velluto-seo-bot/docs/agent_readiness_theme_handover.md. Umgesetzt im unveröffentlichten Theme
"Velluto v27 Agent-Readiness (Entwurf)" (209634394453), Kopie von v26.

| Datei | Änderung |
|---|---|
| templates/agents.md.liquid (neu) | Agent-Leitfaden wie im Auftrag, liefert /agents.md (text/markdown) |
| layout/theme.liquid | `<link rel="alternate" type="text/markdown" href="/agents.md">`; ein Organization-JSON-LD mit Impressumsdaten, contactPoint, sameAs aus Shop-Social-Links |
| snippets/microdata-schema.liquid | zweites Organization (Startseite) entfernt; erfundene Beispiel-Bewertung ("Verified Customer") im Product-JSON-LD entfernt |
| sections/header.liquid | Logo auf der Startseite kein H1 mehr |
| sections/cart-drawer.liquid | Drawer-Titel "Warenkorb" p statt h2 |
| sections/footer.liquid | Link auf /pages/for-ai-agents neben dem Copyright (Seitentitel, übersetzt) |
| sections/main-not-found.liquid + templates/404.json | Hilfetext mit Links: Suche, alle Produkte, Kontakt, /agents.md (10 Sprachen) |
| templates/index.json | Hero-Überschrift = H1 "Road cycling glasses for every light." (DE "Rennradbrillen für jedes Licht."); RIDE FAST/LIVE SLOW h6 -> p; Infotext-Abschnitt mit H2 (StradaPro, Chromo, UV400, Lieferländer, 30 Tage) – alles in 10 Sprachen per translationsRegister |

Nicht umgesetzt: Punkt 5 WebMCP – das Theme registriert keine eigenen Tools (webmcp kommt von Shopify selbst).
