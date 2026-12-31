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
 h('Il test logico'),
 p('Un test confronta due valori con un operatore. Il risultato è un **valore logico**, VERO o FALSO, che puoi vedere anche da solo: scrivi `=B2>=60` in una cella.'),
 tabella(['Operatore','Significato','Esempio'],
  ['`=`','uguale a','`A2="Roma"`'],['`<>`','diverso da','`A2<>"Roma"`'],['`>` e `<`','maggiore di, minore di','`B2>100`'],['`>=` e `<=`','maggiore o uguale, minore o uguale: la soglia è compresa','`B2>=60`']),
 ricorda('I **testi** vanno tra virgolette, i **numeri** e i riferimenti no: `"60"` è un testo, `60` è un numero. Nei confronti tra testi, maiuscole e minuscole sono equivalenti.'),
 h('SE semplice: due esiti'),
 foglio([['#Nome','#Punteggio','#Esito'],['Anna','82','=Superato'],['Bruno','58','=Non superato'],['Carla','60','=Superato'],['Dario','45','=Non superato']], barra=('C2','=SE(B2>=60;"Superato";"Non superato")'), nota='Carla ha esattamente 60: con `>=` la soglia è compresa e il test è VERO. Con `>` risulterebbe “Non superato”.'),
 p('I due valori possono essere anche calcoli: `=SE(B2>=500;B2*0,9;B2)` applica uno sconto del 10% solo da 500 in su. Per lasciare la cella vuota alla vista si restituisce una stringa vuota, `""`: la cella però contiene ancora la formula, e un calcolo come `=C2+1` su quella cella dà `#VALORE!`.'),
 h('SE annidato: tre o più esiti'),
 p('Un SE annidato è un SE usato come **argomento** di un altro SE, in genere al posto di `se_falso`. Excel valuta i test **nell’ordine in cui sono scritti** e si ferma al primo VERO: ogni test, quindi, riguarda solo i valori scartati dai precedenti.'),
 foglio([['#Nome','#Punteggio','#Giudizio'],['Anna','82','=Ottimo'],['Bruno','58','=Insufficiente'],['Carla','60','=Sufficiente'],['Dario','45','=Insufficiente']], barra=('C2','=SE(B2>=80;"Ottimo";SE(B2>=60;"Sufficiente";"Insufficiente"))')),
 tabella(['Valore in B2','Primo test: `B2>=80`','Secondo test: `B2>=60`','Risultato'],
  ['82','VERO','non viene valutato','Ottimo'],['60','FALSO','VERO','Sufficiente'],['45','FALSO','FALSO','Insufficiente']),
 SCALA,
 ricorda('Con `>=` le soglie vanno in ordine **decrescente**, con `<=` in ordine **crescente**. Se il primo test fosse `B2>=60`, anche 82 lo soddisferebbe e “Ottimo” non comparirebbe mai.'),
 p('Per tre esiti servono due SE, per quattro ne servono tre, e così via. Excel accetta fino a 64 livelli, ma già oltre tre o quattro la formula diventa difficile da controllare. Da Excel 2019 e in Microsoft 365 c’è anche `PIÙ.SE`, che elenca le coppie test e valore senza annidare: `=PIÙ.SE(B2>=80;"Ottimo";B2>=60;"Sufficiente";VERO;"Insufficiente")`. L’ultimo test, `VERO`, raccoglie tutti gli altri casi.'),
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
