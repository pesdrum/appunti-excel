from pezzi import *
id = 'riferimenti'
menu = 'Riferimenti e $'
titolo = 'Riferimenti relativi e assoluti: il simbolo $'
idea = 'Il simbolo $ stabilisce quali parti di un riferimento restano fisse quando la formula viene copiata.'
indice = [('$', 'blocca la riga o la colonna di un riferimento')]

PROVA = '''<div class="prova" id="prova-dollaro"><h4>Prova: scegli dove mettere il dollaro</h4>
<div class="scelte" role="group" aria-label="Tipo di riferimento"></div>
<div class="scroll"><table aria-live="polite"></table></div><p class="esito" aria-live="polite"></p></div>'''

corpo = [
 p('Un riferimento **relativo**, come `B2`, non indica una cella fissa: Excel lo interpreta come una **distanza dalla cella che contiene la formula**. Per questo, se copi `=B2*2` da C2 a C3, trovi `=B3*2`: la distanza (una colonna a sinistra, stessa riga) è rimasta uguale. Il simbolo `$` rende **assoluta** la parte di riferimento che lo segue, cioè la lega a una colonna o a una riga precisa.'),
 tabella(['Riferimento','Tipo','Che cosa cambia quando copi la formula'],
  ['`E1`','relativo','la colonna, se copi in orizzontale, e la riga, se copi in verticale'],
  ['`$E$1`','assoluto','niente: punta sempre alla cella E1'],
  ['`E$1`','misto','solo la colonna; la riga 1 è bloccata'],
  ['`$E1`','misto','solo la riga; la colonna E è bloccata']),
 ricorda('Il `$` agisce su ciò che ha **subito dopo**: davanti alla lettera blocca la colonna, davanti al numero blocca la riga. Conta solo quando copi: non cambia il risultato della formula in cui lo scrivi.'),
 PROVA,
 h('Riferimento assoluto: un parametro unico per tutte le righe'),
 p('Aliquote, soglie e tassi si scrivono **una volta sola**, in una cella dedicata, e si richiamano con un riferimento assoluto. Se il parametro cambia, si aggiornano tutte le formule che lo usano. Qui l’aliquota è in `E1` e la formula, scritta in `C2`, è copiata fino a `C4`.'),
 due(foglio([['#Articolo','#Prezzo','#IVA','#Aliquota','!22%'],['Sedia','100','=22'],['Tavolo','250','=55'],['Lampada','40','=8,80']], barra=('C2','=B2*$E$1'), nota='**Corretto.** In C3 la formula diventa `=B3*$E$1`: il prezzo è relativo e scorre, l’aliquota è assoluta.'),
     foglio([['#Articolo','#Prezzo','#IVA','#Aliquota','22%'],['Sedia','100','22'],['Tavolo','250','x 0'],['Lampada','40','x 0']], barra=('C2','=B2*E1'), nota='**Errato.** In C3 la formula diventa `=B3*E2`. E2 è vuota e nei calcoli una cella vuota vale 0.')),
 passi('Inserire i dollari con F4',
  'Mentre scrivi la formula, seleziona la cella oppure porta il cursore sul suo riferimento.',
  'Premi [[F4]]. A ogni pressione il riferimento cambia tipo: `E1`, `$E$1`, `E$1`, `$E1`, poi di nuovo `E1`. Su molti portatili serve [[Fn]] + [[F4]].',
  'Conferma con [[Invio]] e copia la formula con il quadratino di riempimento, nell’angolo in basso a destra della cella.'),
 h('Riferimento misto: le tabelle a doppia entrata'),
 p('Quando un valore sta nell’intestazione di riga e l’altro in quella di colonna, ogni riferimento va bloccato in **una sola direzione**. Le ore sono tutte nella colonna A, quindi `$A2`; le tariffe sono tutte nella riga 1, quindi `B$1`. Una formula sola riempie l’intera tabella: in D4, per esempio, diventa `=$A4*D$1`.'),
 foglio([['#Ore \\ Tariffa','#20','#30','#40'],['#5','=100','150','200'],['#10','200','300','400'],['#15','300','450','600']], barra=('B2','=$A2*B$1')),
 h('Copiare, tagliare, inserire righe'),
 tabella(['Operazione','Effetto sui riferimenti della formula'],
  ['Copia e incolla, riempimento','i riferimenti relativi si adattano, quelli assoluti no'],
  ['Taglia e incolla','la formula spostata mantiene gli stessi riferimenti, anche se relativi'],
  ['Inserire o eliminare righe e colonne','Excel aggiorna tutti i riferimenti, **anche quelli assoluti**, perché continuino a puntare agli stessi dati'],
  ['Eliminare la cella a cui punta la formula','il riferimento si perde e compare `#RIF!`']),
 errori('**Zeri o `#DIV/0!` scendendo lungo la colonna:** un riferimento che doveva essere assoluto è rimasto relativo e punta a celle vuote. Fai doppio clic sulla cella: Excel colora le celle usate dalla formula.',
        '**Lo stesso risultato in tutte le righe:** è bloccato anche il riferimento che doveva scorrere.',
        '**Per controllare molte formule insieme:** **Formule**, **Mostra formule** visualizza le formule al posto dei risultati.'),
]
