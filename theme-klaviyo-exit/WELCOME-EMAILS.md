# Welcome-Mail (Shopify Messaging) – Texte DE / EN / NL

Code: **WILLKOMMEN10**: 10 % auf die ganze Bestellung, 1× pro Kunde, nur mit Versandrabatten kombinierbar.
Flow-Verzweigung: Bedingung `customer.locale` beginnt mit `de` → DE · beginnt mit `nl` → NL · sonst → EN.

---

## DE
**Betreff:** Willkommen bei Velluto – dein 10-%-Code
**Vorschautext:** Dein Code für die erste Bestellung ist da.

Hi {{ customer.first_name | default: "du" }},

danke für deine Anmeldung zum Velluto-Newsletter!

Wie versprochen: Mit dem Code **WILLKOMMEN10** bekommst du **10 % Rabatt** auf deine erste Bestellung.

Bei uns findest du Rennrad-Brillen wie die StradaPro mit Wechselgläsern und die Chromo mit selbsttönenden Gläsern. Dazu gibt es Zubehör und unsere Winterkollektion.

**[Jetzt shoppen]** → https://velluto-shop.com/de

Gute Fahrt!
Dein Velluto-Team

<small>Der Code gilt einmal pro Kunde und lässt sich nur mit Versandrabatten kombinieren.</small>

---

## EN
**Subject:** Welcome to Velluto – your 10% code
**Preview text:** Your code for your first order is here.

Hi {{ customer.first_name | default: "there" }},

thanks for signing up for the Velluto newsletter!

As promised, use the code **WILLKOMMEN10** to get **10% off** your first order.

We make road cycling glasses, like the StradaPro with interchangeable lenses and the photochromic Chromo. We also have accessories and our winter collection.

**[Shop now]** → https://velluto-shop.com

Ride safe,
The Velluto team

<small>The code can be used once per customer and can only be combined with shipping discounts.</small>

---

## NL
**Onderwerp:** Welkom bij Velluto – jouw 10%-code
**Previewtekst:** Je code voor je eerste bestelling is er.

Hoi {{ customer.first_name | default: "daar" }},

bedankt voor je aanmelding voor de Velluto-nieuwsbrief!

Zoals beloofd: met de code **WILLKOMMEN10** krijg je **10% korting** op je eerste bestelling.

Je vindt bij ons racefietsbrillen, zoals de StradaPro met verwisselbare lenzen en de Chromo met fotochrome lenzen. Daarnaast hebben we accessoires en onze wintercollectie.

**[Nu shoppen]** → https://velluto-shop.com/nl

Goede rit!
Het Velluto-team

<small>De code is één keer per klant te gebruiken en alleen te combineren met verzendkortingen.</small>
