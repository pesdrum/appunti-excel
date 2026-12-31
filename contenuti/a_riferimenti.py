from pezzi import *
id = 'riferimenti'
menu = 'Riferimenti e $'
titolo = 'Riferimenti relativi e assoluti: il simbolo $'
idea = 'Il dollaro dice a Excel che cosa deve restare fermo quando copi la formula.'
indice = [('$', 'blocca la riga o la colonna di un riferimento')]

PROVA = '''<div class="prova" id="prova-dollaro"><h4>Prova: scegli dove mettere il dollaro</h4>
<div class="scelte" role="group" aria-label="Tipo di riferimento"></div>
<div class="scroll"><table aria-live="polite"></table></div><p class="esito" aria-live="polite"></p></div>'''

corpo = [
 p('Quando copi una formula, Excel **sposta i riferimenti** insieme a lei: una riga più in basso, `B2` diventa `B3`. Di solito è comodo. Quando invece una cella deve restare sempre la stessa, la blocchi con `$`.'),
 tabella(['Scrivi', 'Si chiama', 'Quando copi la formula'],
  ['`E1`', 'relativo', 'cambiano sia la colonna sia la riga'],
  ['`$E$1`', 'assoluto', 'non cambia niente: è sempre la cella E1'],
  ['`E$1`', 'misto', 'resta ferma la **riga** 1, la colonna cambia'],
  ['`$E1`', 'misto', 'resta ferma la **colonna** E, la riga cambia']),
 ricorda('Il `$` blocca quello che ha **subito dopo**: davanti alla lettera blocca la colonna, davanti al numero blocca la riga.'),
 PROVA,
 h('L’esempio più comune: una percentuale uguale per tutti'),
 p('L’aliquota IVA è scritta una volta sola, in `E1`. La formula si scrive in `C2` e si copia in basso.'),
 due(foglio([['#Articolo','#Prezzo','#IVA','#Aliquota','!22%'],['Sedia','100','=22'],['Tavolo','250','=55'],['Lampada','40','=8,80']], barra=('C2','=B2*$E$1'), nota='**Giusto.** In C3 la formula diventa `=B3*$E$1`: il prezzo scorre, l’aliquota no.'),
     foglio([['#Articolo','#Prezzo','#IVA','#Aliquota','22%'],['Sedia','100','22'],['Tavolo','250','x 0'],['Lampada','40','x 0']], barra=('C2','=B2*E1'), nota='**Sbagliato.** In C3 la formula diventa `=B3*E2`, e E2 è vuota: il risultato è 0.')),
 passi('Mettere i dollari con il tasto F4',
  'Mentre scrivi la formula, clicca sulla cella da bloccare.',
  'Premi [[F4]]: compare `$E$1`. Su molti portatili serve [[Fn]] + [[F4]].',
  'Se ti serve un riferimento misto, premi ancora [[F4]]: a ogni pressione passi da `$E$1` a `E$1`, poi a `$E1`, poi di nuovo a `E1`.',
  'Conferma con [[Invio]] e copia la formula.'),
 h('Il riferimento misto: una formula per tutta la tabella'),
 p('Le ore stanno sempre nella colonna A, le tariffe sempre nella riga 1. Blocchi una cosa per parte e la stessa formula riempie tutta la tabella, copiandola a destra e in basso.'),
 foglio([['#Ore \\ Tariffa','#20','#30','#40'],['#5','=100','150','200'],['#10','200','300','400'],['#15','300','450','600']], barra=('B2','=$A2*B$1')),
 errori('**Compaiono degli zeri** scendendo lungo la colonna: manca il `$` sulla cella che doveva restare ferma.',
        '**Il risultato è uguale in tutte le righe:** hai bloccato anche il riferimento che doveva scorrere.'),
]
