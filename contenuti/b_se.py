from pezzi import *
id = 'se'
menu = 'SE'
titolo = 'La funzione SE, semplice e annidata'
idea = 'Valuta una condizione e restituisce un valore se è vera, un altro se è falsa.'
indice = [('SE', 'sceglie tra due risultati in base a una condizione'), ('SE annidato', 'sceglie tra tre o più risultati')]

SCALA = '''<div class="prova" id="prova-se"><h4>Prova: scrivi un punteggio e segui la valutazione</h4>
<label for="punti">Punteggio in B2</label> <input id="punti" type="number" inputmode="numeric" min="0" max="100" value="72">
<ol class="scala"><li data-min="80"><span>B2&gt;=80</span><b>Ottimo</b></li><li data-min="60"><span>B2&gt;=60</span><b>Sufficiente</b></li><li><span>altrimenti</span><b>Insufficiente</b></li></ol>
<p class="esito" aria-live="polite"></p></div>'''

corpo = [
 sintassi('SE', [('test','un’espressione che restituisce VERO o FALSO, di solito un confronto come `B2>=60`'),('se_vero','il valore restituito se il test è VERO: un testo, un numero, un riferimento o un’altra formula'),('[se_falso]','il valore restituito se il test è FALSO. È facoltativo: se lo ometti, la funzione restituisce FALSO')],
  'Excel valuta prima il **test**, poi restituisce uno solo dei due valori.'),
 dove(('Dal menu','Formule > Libreria di funzioni > Logiche > SE'),('Dalla tastiera','Digita =SE( e scegli gli argomenti dal suggerimento')),
 h('SE semplice: due esiti'),
 animazione('se-semplice','Da “Formule” al risultato: chi ha superato la prova?',
  ('Seleziona la cella del risultato','In `C2` deve comparire “Superato” se il punteggio in `B2` è almeno 60, altrimenti “Non superato”.'),
  ('Formule › Logiche › SE','Nella scheda **Formule** apri **Logiche** e scegli **SE**. Si apre la finestra **Argomenti funzione**.'),
  ('Scrivi il test','`B2>=60` confronta il punteggio con la soglia. Il risultato è un valore logico: VERO o FALSO.'),
  ('Scrivi i due esiti','I testi vanno tra virgolette, i numeri e i riferimenti no.'),
  ('Conferma con OK','La cella mostra il risultato, la barra della formula la formula completa: `=SE(B2>=60;"Superato";"Non superato")`. Puoi anche digitarla direttamente.'),
  ('Copia la formula in basso','Trascina il quadratino di riempimento: `B2` diventa `B3`, `B4`, `B5`. Carla ha esattamente 60 e risulta “Superato”, perché `>=` comprende la soglia.')),
 p('I due esiti possono essere anche calcoli: `=SE(B2>=500;B2*0,9;B2)` applica uno sconto del 10% solo da 500 in su. Con `""` la cella appare vuota, ma contiene ancora la formula: un calcolo come `=C2+1` su quella cella dà `#VALORE!`.'),
 h('Gli operatori del test'),
 tabella(['Operatore','Significato','Esempio'],
  ['`=`','uguale a (maiuscole e minuscole sono equivalenti)','`A2="Roma"`'],['`<>`','diverso da','`A2<>"Roma"`'],['`>` e `<`','maggiore di, minore di: la soglia è esclusa','`B2>100`'],['`>=` e `<=`','maggiore o uguale, minore o uguale: la soglia è compresa','`B2>=60`']),
 h('SE annidato: tre o più esiti'),
 p('È un SE usato come **argomento** di un altro SE, in genere al posto di `se_falso`. Excel valuta i test **nell’ordine in cui sono scritti** e si ferma al primo VERO: ogni test, quindi, riguarda solo i valori scartati dai precedenti.'),
 animazione('se-annidato','Dentro la formula: il percorso di tre punteggi',
  ('Un SE dentro l’altro','In `C2` scrivi `=SE(B2>=80;"Ottimo";SE(B2>=60;"Sufficiente";"Insufficiente"))`. Il secondo SE occupa il posto di `se_falso`.'),
  ('82: il primo test è VERO','Excel restituisce “Ottimo” e si ferma. Il secondo test non viene valutato.'),
  ('60: decide il secondo test','`B2>=80` è FALSO, quindi si passa al SE interno. `B2>=60` è VERO: “Sufficiente”.'),
  ('45: entrambi i test sono FALSI','Resta l’ultimo argomento, che raccoglie tutti gli altri casi: “Insufficiente”.')),
 ricorda('Con `>=` le soglie vanno in ordine **decrescente**, con `<=` in ordine **crescente**. Se il primo test fosse `B2>=60`, anche 82 lo soddisferebbe e “Ottimo” non comparirebbe mai.'),
 SCALA,
 p('Per tre esiti servono due SE, per quattro ne servono tre, e così via. Excel accetta fino a 64 livelli, ma già oltre tre o quattro la formula è difficile da controllare. Da Excel 2019 e in Microsoft 365 c’è anche `PIÙ.SE`, che elenca le coppie test e valore senza annidare: `=PIÙ.SE(B2>=80;"Ottimo";B2>=60;"Sufficiente";VERO;"Insufficiente")`. L’ultimo test, `VERO`, raccoglie tutti gli altri casi.'),
 h('Celle vuote e testi nel test'),
 tabella(['Contenuto di B2','`B2>=60`','Perché'],
  ['cella vuota','FALSO','in un confronto con un numero, una cella vuota vale 0'],
  ['un testo, per esempio “assente”','VERO','per Excel qualsiasi testo è maggiore di qualsiasi numero']),
 p('Per trattare a parte le celle vuote, controllale **per prime**: `=SE(B2="";"Da valutare";SE(B2>=60;"Superato";"Non superato"))`.'),
 errori('**`#NOME?`:** un testo è senza virgolette, oppure il nome della funzione è scritto male.',
        '**Excel rifiuta la formula:** controlla le parentesi. Ne serve una di chiusura per ogni SE; mentre scrivi, Excel le colora a coppie.',
        '**Compare FALSO:** manca l’argomento `se_falso`.',
        '**Un esito inatteso:** **Formule**, **Valuta formula** esegue il calcolo un passaggio alla volta e mostra il risultato di ogni test.'),
]
