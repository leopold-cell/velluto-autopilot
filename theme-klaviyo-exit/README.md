# Klaviyo-Ausstieg (Klaviyo endet 19.12.2026) – Theme v40 = 210576441685 (Entwurf)

| Datei | Änderung |
|---|---|
| sections/newsletter-popup.liquid | Shopify-Kundenformular statt Klaviyo; Tags newsletter,popup; neue Einstellung success_message; Fix: hide_for_account_holders; nicht auf *pre-order-Seiten |
| sections/overlay-group.json | Pop-up aktiv, alle Seiten, 10 s Verzögerung, 10-%-Angebot; Texte in 10 Sprachen per translationsRegister |
| snippets/velluto-waitlist.liquid | Warteliste per Shopify-Kundenformular (Tags waitlist, waitlist-<handle>, waitlist-farbe-<farbe>) statt Klaviyo-API |
| layout/theme.liquid | render 'velluto-klaviyo-lang-fix' entfernt |

Offen in Shopify-Admin (keine API):
- Willkommens-Automation (Messaging/Flow, Trigger "Kunde abonniert E-Mail-Marketing", Zweige nach customer.locale: de / nl / sonst en)
- Warenkorbabbrecher: Einstellungen → Checkout → Abgebrochene Checkouts automatisch senden (nur Abonnenten, nach 10 h); Shopify-Standardvorlage, mehrsprachig
- Double-Opt-in aktivieren
- Rabattcode für "10 % auf die erste Bestellung": WELCOME10 gilt nur für die 12 StradaPro-Kits
- Export Klaviyo-Listen: Email List RtETSv (245), Waitlist VpmHdk (164) → Import in Shopify mit Tags
