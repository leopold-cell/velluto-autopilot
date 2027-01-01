# Store Credit automatisch vergeben (Shopify Flow)

Regel aus unserem Vorschlag:
- Einmalig 10 € Guthaben für die **erste Bestellung ab 60 €**.
- Gutschrift **14 Tage nach dem Versand**, und nur, wenn die Bestellung dann nicht storniert oder erstattet ist.
- Das Guthaben **verfällt nach 60 Tagen**.
- Der Kunde bekommt eine Mail.

Dauer: etwa 15 Minuten. Du brauchst nichts zu programmieren, nur einen Textblock zu kopieren.

---

## 1. Workflow anlegen

1. Shopify Admin → **Apps → Flow → Workflow erstellen**.
2. Oben links den Namen setzen: `Store Credit 10 € Erstbestellung`.

## 2. Auslöser

1. **Auslöser auswählen** → suche `Order fulfilled` (Bestellung ausgeführt).
2. Auswählen. Flow startet dann bei jeder Bestellung, die komplett versendet ist.

## 3. Bedingung: erste Bestellung ab 60 €

1. Auf das **+** unter dem Auslöser → **Bedingung**.
2. Erste Regel:
   - `Order / Customer / Number of orders` **ist gleich** `1`
3. **Regel hinzufügen**, Verknüpfung **UND**:
   - `Order / Current subtotal price set / Shop money / Amount` **größer oder gleich** `60`
   - Das ist der Warenwert nach Rabatten, ohne Versand.
4. Den **Falsch**-Zweig leer lassen.

## 4. 14 Tage warten

1. Am **Wahr**-Zweig auf **+** → **Aktion** → suche `Wait` (Warten).
2. `14` **Tage** einstellen.

## 5. Nach der Wartezeit erneut prüfen

Flow lädt nach der Wartezeit die Bestelldaten neu. Damit bekommt niemand Guthaben, der inzwischen storniert oder zurückgeschickt hat.

1. Unter **Wait** auf **+** → **Bedingung**.
2. Regel 1: `Order / Cancelled at` **ist leer**.
3. **UND** Regel 2: `Order / Display financial status` **ist gleich** `PAID`.
   - Damit sind auch teilweise erstattete Bestellungen (`PARTIALLY_REFUNDED`) ausgeschlossen.

## 6. Guthaben buchen

1. Am **Wahr**-Zweig auf **+** → **Aktion**.
2. Zuerst nach `store credit` suchen.
   - **Gibt es eine fertige Store-Credit-Aktion**, nimm die: Kunde = Besteller, Betrag `10`, Währung `EUR`, Ablauf in 60 Tagen, Benachrichtigung an. Dann weiter mit Schritt 7.
   - **Gibt es keine**, nimm **`Send Admin API request`** (Admin-API-Anfrage senden):
     - Mutation: **`storeCreditAccountCredit`**
     - In das Feld für die Variablen diesen Block kopieren:

```liquid
{
  "id": "{{ order.customer.id }}",
  "creditInput": {
    "creditAmount": { "amount": "10.00", "currencyCode": "EUR" },
    "expiresAt": "{{ 'now' | date: '%s' | plus: 5184000 | date: '%Y-%m-%dT%H:%M:%SZ' }}",
    "notify": true
  }
}
```

So liest sich der Block:
- `id` ist der Kunde der Bestellung. Shopify legt das Guthaben-Konto automatisch an.
- `5184000` Sekunden sind 60 Tage, gerechnet ab der Gutschrift.
- `notify: true` schickt dem Kunden die Shopify-Mail zum Guthaben. Meldet Flow beim Speichern einen Fehler zu `notify`, lösch die Zeile `"notify": true` und das Komma davor. Dann kommt keine Mail, das Guthaben wird aber trotzdem gebucht.

## 7. Einschalten und testen

1. Oben rechts **Workflow aktivieren**.
2. Test:
   - Leg eine Bestellung über mindestens 60 € für eine Test-Kundin mit deiner eigenen zweiten Mailadresse an, zum Beispiel als Entwurfsbestellung, die du als bezahlt markierst.
   - Markiere sie als ausgeführt.
3. Für den Test stellst du **Wait** auf **5 Minuten** und danach wieder auf **14 Tage**.
4. Prüfen:
   - Flow → **Ausführungen**: Der Lauf muss grün sein.
   - Kunde im Admin → **Store Credit**: 10 € mit Ablaufdatum.
5. Die Testbestellung danach stornieren. Das gebuchte Guthaben kannst du beim Kunden im Admin wieder abziehen.

---

## Gut zu wissen

- **Einlösen:** Kunden sehen und nutzen das Guthaben nur, wenn sie sich beim Checkout mit ihrem Kundenkonto anmelden. Einstellungen → **Kundenkonten** muss auf die **neuen Kundenkonten** stehen.
- **Währung:** Das Guthaben ist in Euro. Wer in Franken zahlt (Schweiz), kann es dort voraussichtlich nicht einlösen.
- **Kombination:** Store Credit ist kein Rabattcode. Er lässt sich deshalb immer mit Bundle-Preisen kombinieren. Das hatten wir so festgehalten.
- **Kosten:** Nach 24 bezahlten Bestellungen in 3 Monaten (etwa 8 pro Monat) sind das höchstens rund 80 € Guthaben im Monat, und nur, wenn alle Bestellungen die Regel erfüllen.
- **Alte Bestellungen:** Der Workflow wirkt nur auf Bestellungen, die nach dem Einschalten versendet werden.
- **WILLKOMMEN10:** Der Code ist weiter aktiv. Sag Bescheid, wenn ich ihn deaktivieren soll.
