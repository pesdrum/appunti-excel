from pezzi import *
id = 'somma-se'
menu = 'SOMMA.SE e CONTA.SE'
titolo = 'Contare e sommare con una condizione'
idea = 'Conti o sommi solo le righe che ti interessano, senza filtrare l’elenco.'
indice = [('CONTA.SE','conta le celle che rispettano una condizione'),('SOMMA.SE','somma solo le righe che rispettano una condizione'),('MEDIA.SE','fa la media delle sole righe che rispettano una condizione'),('CONTA.PIÙ.SE','conta con due o più condizioni'),('SOMMA.PIÙ.SE','somma con due o più condizioni')]
D = [['#Categoria','#Reparto','#Importo'],['Cancelleria','Segreteria','40'],['Trasferte','Didattica','120'],['Cancelleria','Didattica','25'],['Formazione','Segreteria','300'],['Trasferte','Segreteria','80'],['Cancelleria','Segreteria','35']]
corpo = [
 p('Tutti gli esempi usano questo piccolo elenco di spese.'),
 foglio(D),
 h('CONTA.SE: quante sono?'),
 sintassi('CONTA.SE',[('intervallo','dove cercare'),('criterio','che cosa cercare')],'Quante spese di cancelleria ci sono? `=CONTA.SE(A2:A7;"Cancelleria")` dà **3**.'),
 h('SOMMA.SE: quanto fanno in tutto?'),
 sintassi('SOMMA.SE',[('intervallo','dove cercare'),('criterio','che cosa cercare'),('[int_somma]','quali numeri sommare')],'Quanto ho speso in cancelleria? `=SOMMA.SE(A2:A7;"Cancelleria";C2:C7)` dà **100**.'),
 p('`MEDIA.SE` si scrive allo stesso modo: `=MEDIA.SE(A2:A7;"Cancelleria";C2:C7)` dà **33,33**.'),
 dove(('CONTA.SE e MEDIA.SE','Formule > Altre funzioni > Statistiche'),('SOMMA.SE','Formule > Matematiche e trig.'),('Tutte, cercandole per nome','Formule > Inserisci funzione')),
 h('Come si scrive il criterio'),
 tabella(['Che cosa cerchi','Criterio','Esempio sull’elenco','Risultato'],
  ['un testo','`"Trasferte"`','`=CONTA.SE(A2:A7;"Trasferte")`','2'],
  ['il contenuto di una cella','`E2`','`=CONTA.SE(A2:A7;E2)`, con Trasferte in E2','2'],
  ['un confronto','`">=100"`','`=SOMMA.SE(C2:C7;">=100")`','420'],
  ['un confronto con una cella','`">="&E3`','`=SOMMA.SE(C2:C7;">="&E3)`, con 100 in E3','420'],
  ['tutto tranne','`"<>Trasferte"`','`=CONTA.SE(A2:A7;"<>Trasferte")`','4'],
  ['testi che iniziano per','`"Canc*"`','`=CONTA.SE(A2:A7;"Canc*")`','3']),
 h('Un riepilogo con una formula sola'),
 p('Scrivi le categorie in una colonna e usa la cella come criterio. Gli intervalli hanno il `$` perché devono restare fermi, `E2` no perché deve scorrere.'),
 foglio([['#Categoria','#Totale'],['Cancelleria','=100'],['Trasferte','=200'],['Formazione','=300']], colonne='EF', barra=('F2','=SOMMA.SE($A$2:$A$7;E2;$C$2:$C$7)')),
 h('Due o più condizioni: le versioni PIÙ.SE'),
 sintassi('SOMMA.PIÙ.SE',[('int_somma','quali numeri sommare. Qui viene **per primo**'),('int_criteri1; criterio1','la prima condizione: dove cercare e che cosa'),('int_criteri2; criterio2','la seconda condizione, e così via')],
  'Cancelleria della sola Segreteria: `=SOMMA.PIÙ.SE(C2:C7;A2:A7;"Cancelleria";B2:B7;"Segreteria")` dà **75**.'),
 p('Per contare, la formula è la stessa senza i numeri da sommare: `=CONTA.PIÙ.SE(A2:A7;"Cancelleria";B2:B7;"Segreteria")` dà **2**. Una riga entra nel calcolo solo se rispetta **tutte** le condizioni.'),
 errori('**Il risultato è 0:** controlla che il testo sia scritto come nell’elenco. Uno spazio in più basta a non trovarlo.',
        '**Il confronto con una cella non funziona:** il simbolo va tra virgolette e la cella fuori, uniti da `&`. Si scrive `">="&E3`, non `">=E3"`.',
        '**Compare `#VALORE!` con PIÙ.SE:** gli intervalli devono avere tutti lo stesso numero di righe.'),
]
