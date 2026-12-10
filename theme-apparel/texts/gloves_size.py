"""Größentabelle Thermo-Radhandschuhe P014 (Lieferant Modell LYYX02, Maße in cm, flach gemessen).
Nur die angebotenen Größen XS–XL (Lieferant hat zusätzlich 2XS/2XL)."""
import json, sys
SIZES = ['XS', 'S', 'M', 'L', 'XL']
ROWS = [[21.0, 21.6, 22.2, 22.8, 23.4], [9.1, 9.5, 9.9, 10.3, 10.7], [7.0, 7.5, 8.0, 8.5, 9.0]]
T = {
 'en': ('Size chart', 'Glove measurements in cm, measured flat:', 'Size', ['Length', 'Palm width', 'Cuff width'],
        'Tip: lay a pair of gloves that fits you well flat and compare. Between two sizes? Choose the larger one.', 'Shipping and delivery time', 'Delivery within 4 to 7 days.'),
 'de': ('Größentabelle', 'Maße des Handschuhs in cm, flach gemessen:', 'Größe', ['Länge', 'Breite Handfläche', 'Weite Bündchen'],
        'Tipp: Leg ein gut passendes Paar Handschuhe flach hin und vergleiche. Zwischen zwei Größen? Nimm die größere.', 'Versand und Lieferzeit', 'Lieferung innerhalb von 4 bis 7 Tagen.'),
 'nl': ('Maattabel', 'Maten van de handschoen in cm, plat gemeten:', 'Maat', ['Lengte', 'Breedte handpalm', 'Wijdte boord'],
        'Tip: leg een goed passend paar handschoenen plat neer en vergelijk. Twijfel je tussen twee maten? Kies de grotere.', 'Verzending en levertijd', 'Levering binnen 4 tot 7 dagen.'),
 'fr': ('Guide des tailles', 'Mesures du gant en cm, à plat :', 'Taille', ['Longueur', 'Largeur de paume', 'Largeur du poignet'],
        'Astuce : posez à plat une paire de gants qui vous va bien et comparez. Entre deux tailles ? Choisissez la plus grande.', 'Livraison et délai', 'Livraison sous 4 à 7 jours.'),
 'it': ('Tabella taglie', 'Misure del guanto in cm, rilevate in piano:', 'Taglia', ['Lunghezza', 'Larghezza palmo', 'Larghezza polsino'],
        'Consiglio: appoggia in piano un paio di guanti che ti calza bene e confronta. Sei tra due taglie? Scegli quella più grande.', 'Spedizione e tempi di consegna', 'Consegna entro 4-7 giorni.'),
 'es': ('Tabla de tallas', 'Medidas del guante en cm, tomadas en plano:', 'Talla', ['Largo', 'Ancho de palma', 'Ancho del puño'],
        'Consejo: coloca en plano unos guantes que te queden bien y compara. ¿Dudas entre dos tallas? Elige la más grande.', 'Envío y plazo de entrega', 'Entrega en 4 a 7 días.'),
 'da': ('Størrelsesguide', 'Handskens mål i cm, målt fladt:', 'Størrelse', ['Længde', 'Bredde håndflade', 'Vidde manchet'],
        'Tip: Læg et par handsker, der passer dig godt, fladt og sammenlign. Mellem to størrelser? Vælg den største.', 'Forsendelse og leveringstid', 'Levering inden for 4 til 7 dage.'),
 'nb': ('Størrelsesguide', 'Hanskens mål i cm, målt flatt:', 'Størrelse', ['Lengde', 'Bredde håndflate', 'Vidde mansjett'],
        'Tips: Legg et par hansker som passer deg godt flatt og sammenlign. Mellom to størrelser? Velg den største.', 'Frakt og leveringstid', 'Levering innen 4 til 7 dager.'),
 'sv': ('Storleksguide', 'Handskens mått i cm, mätt plant:', 'Storlek', ['Längd', 'Bredd handflata', 'Vidd mudd'],
        'Tips: Lägg ett par handskar som passar dig bra plant och jämför. Mellan två storlekar? Välj den större.', 'Frakt och leveranstid', 'Leverans inom 4 till 7 dagar.'),
 'pl': ('Tabela rozmiarów', 'Wymiary rękawiczki w cm, mierzone na płasko:', 'Rozmiar', ['Długość', 'Szerokość dłoni', 'Szerokość mankietu'],
        'Wskazówka: połóż płasko dobrze dopasowaną parę rękawiczek i porównaj. Jesteś pomiędzy rozmiarami? Wybierz większy.', 'Wysyłka i czas dostawy', 'Dostawa w ciągu 4–7 dni.'),
 'pt-PT': ('Tabela de tamanhos', 'Medidas da luva em cm, com a luva pousada na horizontal:', 'Tamanho', ['Comprimento', 'Largura da palma', 'Largura do punho'],
        'Dica: pouse na horizontal um par de luvas que lhe sirva bem e compare. Entre dois tamanhos? Escolha o maior.', 'Envio e prazo de entrega', 'Entrega em 4 a 7 dias.'),
}
def section(lang):
    h, intro, size, rows, tip, sh, st = T[lang]
    num = (lambda v: f'{v:.1f}') if lang == 'en' else (lambda v: f'{v:.1f}'.replace('.', ','))
    head = ''.join(f'<th>{s}</th>' for s in SIZES)
    body = ''.join(f'<tr><th>{r}</th>' + ''.join(f'<td>{num(v)}</td>' for v in vals) + '</tr>' for r, vals in zip(rows, ROWS))
    return (f'<h3>{h}</h3><p>{intro}</p><table class="va-size va-size-bib"><thead><tr><th>{size}</th>{head}</tr></thead>'
            f'<tbody>{body}</tbody></table><p>{tip}</p><h3>{sh}</h3><p>{st}</p>')
if __name__ == '__main__':
    print(json.dumps({l: section(l) for l in T}, ensure_ascii=False))
