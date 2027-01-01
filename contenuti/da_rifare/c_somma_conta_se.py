from pezzi import *
id = 'somma-se'
menu = 'SOMMA.SE e CONTA.SE'
titolo = 'CONTA.SE, SOMMA.SE e le funzioni condizionali'
idea = 'Contano, sommano o fanno la media delle sole righe che soddisfano uno o più criteri.'
indice = [('CONTA.SE','conta le celle che rispettano una condizione'),('SOMMA.SE','somma solo le righe che rispettano una condizione'),('MEDIA.SE','fa la media delle sole righe che rispettano una condizione'),('CONTA.PIÙ.SE','conta con due o più condizioni'),('SOMMA.PIÙ.SE','somma con due o più condizioni')]
D = [['#Categoria','#Reparto','#Importo'],['Cancelleria','Segreteria','40'],['Trasferte','Didattica','120'],['Cancelleria','Didattica','25'],['Formazione','Segreteria','300'],['Trasferte','Segreteria','80'],['Cancelleria','Segreteria','35']]
corpo = [
 p('Queste funzioni esaminano un intervallo cella per cella e considerano solo le righe che soddisfano un **criterio**. L’elenco non viene filtrato né modificato. Gli esempi usano questi dati.'),
 foglio(D),
 h('CONTA.SE'),
 sintassi('CONTA.SE',[('intervallo','le celle da esaminare'),('criterio','la condizione: un numero, un testo, un’espressione come `">=100"` o un riferimento')],'Numero di spese di cancelleria: `=CONTA.SE(A2:A7;"Cancelleria")` restituisce **3**.'),
 h('SOMMA.SE e MEDIA.SE'),
 sintassi('SOMMA.SE',[('intervallo','le celle su cui verificare il criterio'),('criterio','la condizione da soddisfare'),('[int_somma]','le celle da sommare, nelle stesse righe. Se lo ometti, vengono sommate le celle di `intervallo`')],'Totale della cancelleria: `=SOMMA.SE(A2:A7;"Cancelleria";C2:C7)` restituisce **100**, cioè 40 + 25 + 35.'),
 p('`intervallo` e `int_somma` si corrispondono **per posizione**: se la terza cella di A2:A7 soddisfa il criterio, viene sommata la terza cella di C2:C7. Devono quindi iniziare dalla stessa riga e avere la stessa lunghezza. Se sono sfalsati, Excel non segnala errori ma il totale è sbagliato.'),
 p('`MEDIA.SE` ha la stessa sintassi: `=MEDIA.SE(A2:A7;"Cancelleria";C2:C7)` restituisce **33,33**. Se nessuna riga soddisfa il criterio dà `#DIV/0!`, mentre SOMMA.SE e CONTA.SE danno 0.'),
 dove(('CONTA.SE, CONTA.PIÙ.SE, MEDIA.SE','Formule > Altre funzioni > Statistiche'),('SOMMA.SE, SOMMA.PIÙ.SE','Formule > Matematiche e trig.'),('Ricerca per nome','Formule > Inserisci funzione')),
 h('Come si scrive il criterio'),
 p('Un criterio con un operatore è una **stringa di testo**, quindi va tra virgolette anche quando riguarda numeri. Se la soglia è in una cella, l’operatore resta tra virgolette e si unisce al riferimento con `&`, l’operatore di concatenazione: con 100 in E3, `">="&E3` diventa `">=100"`.'),
 tabella(['Condizione','Criterio','Esempio','Risultato'],
  ['uguale a un testo','`"Trasferte"`','`=CONTA.SE(A2:A7;"Trasferte")`','2'],
  ['uguale a una cella','`E2`','`=CONTA.SE(A2:A7;E2)`, con Trasferte in E2','2'],
  ['confronto con un numero','`">=100"`','`=SOMMA.SE(C2:C7;">=100")`','420'],
  ['confronto con una cella','`">="&E3`','`=SOMMA.SE(C2:C7;">="&E3)`, con 100 in E3','420'],
  ['diverso da','`"<>Trasferte"`','`=CONTA.SE(A2:A7;"<>Trasferte")`','4'],
  ['inizia per','`"Canc*"`','`=CONTA.SE(A2:A7;"Canc*")`','3']),
 p('I **caratteri jolly** valgono solo per i testi: `*` sostituisce una sequenza qualsiasi di caratteri, anche vuota, e `?` un solo carattere. Maiuscole e minuscole sono equivalenti.'),
 h('Riepilogo per categoria'),
 p('Con il criterio in una cella, una sola formula serve per tutte le categorie. Gli intervalli sono **assoluti**, perché devono restare identici in ogni copia; il criterio `E2` è **relativo**, perché deve scorrere.'),
 foglio([['#Categoria','#Totale'],['Cancelleria','=100'],['Trasferte','=200'],['Formazione','=300']], colonne='EF', barra=('F2','=SOMMA.SE($A$2:$A$7;E2;$C$2:$C$7)'), nota='Controllo: la somma dei totali, 600, coincide con `=SOMMA(C2:C7)`.'),
 h('Più condizioni: SOMMA.PIÙ.SE e CONTA.PIÙ.SE'),
 sintassi('SOMMA.PIÙ.SE',[('int_somma','le celle da sommare. Qui è il **primo** argomento, in SOMMA.SE è l’ultimo'),('int_criteri1; criterio1','la prima coppia: dove verificare e quale condizione'),('[int_criteri2; criterio2]','altre coppie, fino a 127')],
  'Cancelleria della Segreteria: `=SOMMA.PIÙ.SE(C2:C7;A2:A7;"Cancelleria";B2:B7;"Segreteria")` restituisce **75**.'),
 p('Le condizioni si combinano con la logica **E**: una riga è considerata solo se le soddisfa tutte. `CONTA.PIÙ.SE` funziona allo stesso modo, senza `int_somma`: `=CONTA.PIÙ.SE(A2:A7;"Cancelleria";B2:B7;"Segreteria")` restituisce **2**.'),
 p('Per la logica **O** si sommano più funzioni. Cancelleria oppure Trasferte: `=SOMMA.SE(A2:A7;"Cancelleria";C2:C7)+SOMMA.SE(A2:A7;"Trasferte";C2:C7)` restituisce **300**. Vale se nessuna riga può soddisfare entrambe le condizioni, altrimenti verrebbe contata due volte.'),
 p('Per un intervallo di valori o di date si ripete lo stesso intervallo in due coppie: `=CONTA.PIÙ.SE(C2:C7;">=40";C2:C7;"<=120")` restituisce **3**.'),
 errori('**Il risultato è 0 o troppo basso:** nei dati ci sono spazi in più, oppure numeri memorizzati come testo, che SOMMA.SE ignora nella somma. `ANNULLA.SPAZI` toglie gli spazi superflui.',
        '**Il confronto con una cella non funziona:** in `">=E3"` il riferimento è dentro le virgolette e viene letto come testo. Si scrive `">="&E3`.',
        '**`#VALORE!` con le funzioni PIÙ.SE:** gli intervalli non hanno tutti lo stesso numero di righe e di colonne.'),
]
