import json,re
L=['en','de','nl','fr','it','es','da','nb','sv','pl','pt-PT']
ft3=json.load(open('ft3_out.json')); js=json.load(open('jersey_src.json'))
ph={'en':'Care instructions will follow.','de':'Pflegehinweise folgen.','nl':'Wasvoorschriften volgen.','fr':'Les conseils d’entretien suivront.','it':'Le istruzioni di lavaggio seguiranno.','es':'Las instrucciones de cuidado se añadirán más adelante.','da':'Plejeanvisning følger.','nb':'Vaskeanvisning kommer.','sv':'Skötselråd kommer.','pl':'Zalecenia pielęgnacyjne zostaną dodane.','pt-PT':'As instruções de cuidados serão adicionadas em breve.'}
intro={'en':'Care:','de':'Pflege:','nl':'Onderhoud:','fr':'Entretien :','it':'Cura:','es':'Cuidado:','da':'Pleje:','nb':'Vask og stell:','sv':'Skötsel:','pl':'Pielęgnacja:','pt-PT':'Cuidados:'}
wash={'en':'Machine wash at max. 30 °C on a delicate cycle with low spin','de':'Maschinenwäsche bei max. 30 °C im Schonwaschgang mit niedriger Schleuderzahl','nl':'Machinewas op max. 30 °C, fijnwasprogramma met laag toerental','fr':'Lavage en machine à 30 °C maximum, programme délicat, essorage faible','it':'Lavaggio in lavatrice a max. 30 °C, ciclo delicati, centrifuga bassa','es':'Lavado a máquina a 30 °C como máximo, programa delicado y centrifugado suave','da':'Maskinvask ved maks. 30 °C på skåneprogram med lav centrifugering','nb':'Maskinvask på maks. 30 °C på skånsomt program med lav sentrifugering','sv':'Maskintvätt i max. 30 °C, skonprogram med låg centrifugering','pl':'Pranie w pralce w maks. 30 °C, program delikatny, niskie wirowanie','pt-PT':'Lavagem à máquina a 30 °C no máximo, programa delicado e centrifugação baixa'}
prep={'J':{'en':'Close the zip and turn inside out before washing','de':'Vor dem Waschen Reißverschluss schließen und auf links drehen','nl':'Rits sluiten en binnenstebuiten keren voor het wassen','fr':'Fermer la fermeture éclair et retourner le vêtement avant le lavage','it':'Chiudere la zip e rovesciare il capo prima del lavaggio','es':'Cerrar la cremallera y dar la vuelta a la prenda antes de lavarla','da':'Luk lynlåsen og vend vrangen ud før vask','nb':'Lukk glidelåsen og vreng plagget før vask','sv':'Stäng dragkedjan och vänd ut och in före tvätt','pl':'Przed praniem zapiąć zamek i wywrócić na lewą stronę','pt-PT':'Fechar o fecho e virar do avesso antes de lavar'},
'B':{'en':'Turn inside out before washing','de':'Vor dem Waschen auf links drehen','nl':'Binnenstebuiten keren voor het wassen','fr':'Retourner le cuissard avant le lavage','it':'Rovesciare il capo prima del lavaggio','es':'Dar la vuelta a la prenda antes de lavarla','da':'Vend vrangen ud før vask','nb':'Vreng plagget før vask','sv':'Vänd ut och in före tvätt','pl':'Przed praniem wywrócić na lewą stronę','pt-PT':'Virar do avesso antes de lavar'},
'K':{'en':'Close the jersey zip and turn both pieces inside out before washing','de':'Vor dem Waschen den Reißverschluss des Trikots schließen und beide Teile auf links drehen','nl':'Rits van het shirt sluiten en beide delen binnenstebuiten keren voor het wassen','fr':'Fermer la fermeture éclair du maillot et retourner les deux pièces avant le lavage','it':'Chiudere la zip della maglia e rovesciare entrambi i capi prima del lavaggio','es':'Cerrar la cremallera del maillot y dar la vuelta a ambas prendas antes de lavarlas','da':'Luk trøjens lynlås og vend vrangen ud på begge dele før vask','nb':'Lukk glidelåsen på trøyen og vreng begge plaggene før vask','sv':'Stäng tröjans dragkedja och vänd båda plaggen ut och in före tvätt','pl':'Przed praniem zapiąć zamek koszulki i wywrócić obie części na lewą stronę','pt-PT':'Fechar o fecho da camisola e virar ambas as peças do avesso antes de lavar'}}
det={'en':'Use a mild detergent; no fabric softener, no bleach','de':'Mildes Waschmittel verwenden, keinen Weichspüler, kein Bleichmittel','nl':'Mild wasmiddel gebruiken, geen wasverzachter, geen bleekmiddel','fr':'Lessive douce, sans assouplissant ni javel','it':'Detersivo delicato, niente ammorbidente né candeggina','es':'Detergente suave, sin suavizante ni lejía','da':'Mildt vaskemiddel, intet skyllemiddel, intet blegemiddel','nb':'Mildt vaskemiddel, ikke tøymykner, ikke blekemiddel','sv':'Milt tvättmedel, inget sköljmedel, inget blekmedel','pl':'Łagodny detergent, bez płynu zmiękczającego i wybielacza','pt-PT':'Detergente suave, sem amaciador nem lixívia'}
dry={'en':'Do not tumble dry; hang to dry away from direct heat and sunlight','de':'Nicht in den Trockner; zum Trocknen aufhängen, nicht auf der Heizung und nicht in praller Sonne','nl':'Niet in de droger; ophangen om te drogen, uit de buurt van directe warmte en zon','fr':'Pas de sèche-linge ; faire sécher suspendu, à l’abri de la chaleur directe et du soleil','it':'Non usare l’asciugatrice; asciugare appeso, lontano da fonti di calore e dal sole diretto','es':'No usar secadora; secar colgado, lejos del calor directo y del sol','da':'Må ikke tørretumbles; hæng til tørre væk fra direkte varme og sol','nb':'Skal ikke i tørketrommel; heng til tørk unna direkte varme og sol','sv':'Torktumla inte; häng på tork, inte nära direkt värme eller i stark sol','pl':'Nie suszyć w suszarce; suszyć na wieszaku, z dala od źródeł ciepła i słońca','pt-PT':'Não usar máquina de secar; secar pendurado, longe de calor direto e do sol'}
iron={'en':'Do not iron, do not dry clean','de':'Nicht bügeln, nicht chemisch reinigen','nl':'Niet strijken, niet chemisch reinigen','fr':'Ne pas repasser, pas de nettoyage à sec','it':'Non stirare, non lavare a secco','es':'No planchar, no limpiar en seco','da':'Må ikke stryges eller renses kemisk','nb':'Skal ikke strykes eller renses kjemisk','sv':'Stryk inte, ingen kemtvätt','pl':'Nie prasować, nie czyścić chemicznie','pt-PT':'Não passar a ferro, não limpar a seco'}
def care(l,t):
    items=[wash[l],prep[t][l],det[l],dry[l],iron[l]]
    return '<p>'+intro[l]+'</p><ul>'+''.join('<li>'+i+'</li>' for i in items)+'</ul>'
def no3xl_bib(s):
    # drop 85–90 column of the bib table and the 3XL sentence after it
    def fix_table(m):
        t=m.group(0)
        t=t.replace('<th>85–90</th>','')
        t=re.sub(r'<td>[^<]*</td></tr>', '</tr>', t)
        return t
    s,n=re.subn(r'<table class="va-size va-size-bib">.*?</table>', fix_table, s, flags=re.S); assert n==1
    def fix_p(m):
        sents=re.split(r'(?<=\.)\s+', m.group(1)); keep=[x for x in sents if '3XL' not in x]; assert len(keep)==len(sents)-1, sents
        return '</table><p>'+' '.join(keep)+'</p>'
    s,n=re.subn(r'</table><p>(.*?)</p>', lambda m: fix_p(m) if '3XL' in m.group(1) and m.start()==s.index('</table>', s.index('va-size-bib')) else m.group(0), s); 
    return s
out={}
for l in L:
    o={}
    for t,src in (('B',ft3[l]['B']),('K',ft3[l]['K']),('J',js[l])):
        s=src.replace('\n','') if l=='en' else src
        if t in 'BK': s=no3xl_bib(s)
        old='<p>'+ph[l]+'</p>'; assert s.count(old)==1,(l,t); s=s.replace(old,care(l,t))
        o[t]=s
    # sanity
    assert '3XL' not in o['B'], (l, o['B'])
    assert o['K'].count('3XL')==2, (l,o['K'].count('3XL'))  # jersey sizes XS-3XL + jersey 3XL measurements note
    out[l]=o
json.dump(out,open('ft4_out.json','w'),ensure_ascii=False,indent=0)
print(out['de']['B'][-1400:])
