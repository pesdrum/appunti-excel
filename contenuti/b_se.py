from pezzi import *
id = 'se'
menu = 'SE'
titolo = 'La funzione SE, semplice e annidata'
idea = 'Fai una domanda a Excel e decidi che cosa scrivere se la risposta è sì e se è no.'
indice = [('SE', 'sceglie tra due risultati in base a una condizione'), ('SE annidato', 'sceglie tra tre o più risultati')]

SCALA = '''<div class="prova" id="prova-se"><h4>Prova: scrivi un punteggio e segui la strada</h4>
<label for="punti">Punteggio in B2</label> <input id="punti" type="number" inputmode="numeric" min="0" max="100" value="72">
<ol class="scala"><li data-min="80"><span>B2&gt;=80 ?</span><b>Ottimo</b></li><li data-min="60"><span>B2&gt;=60 ?</span><b>Sufficiente</b></li><li><span>altrimenti</span><b>Insufficiente</b></li></ol>
<p class="esito" aria-live="polite"></p></div>'''

corpo = [
 sintassi('SE', [('test','la domanda, con risposta sì o no. Per esempio `B2>=60`'),('se_vero','che cosa scrivere se la risposta è sì'),('se_falso','che cosa scrivere se la risposta è no')],
  'Si legge: **se** il test è vero scrivi questo, **altrimenti** scrivi quest’altro.'),
 dove(('Dal menu','Formule > Libreria di funzioni > Logiche > SE'),('Scrivendo','Digita =SE( nella cella')),
 h('Il SE semplice: due risultati'),
 foglio([['#Nome','#Punteggio','#Esito'],['Anna','82','=Superato'],['Bruno','58','=Non superato'],['Carla','60','=Superato'],['Dario','45','=Non superato']], barra=('C2','=SE(B2>=60;"Superato";"Non superato")'), nota='Carla ha esattamente 60 e supera la prova, perché il test dice `>=`, cioè maggiore **o uguale**.'),
 tabella(['Simbolo','Significa','Esempio'],
  ['`=`','uguale a','`A2="Roma"`'],['`<>`','diverso da','`A2<>"Roma"`'],['`>` e `<`','maggiore di, minore di','`B2>100`'],['`>=` e `<=`','maggiore o uguale, minore o uguale','`B2>=60`']),
 ricorda('I **testi** vanno tra virgolette, i **numeri** no. Due virgolette vicine, `""`, lasciano la cella vuota alla vista.'),
 h('Il SE annidato: tre o più risultati'),
 p('Al posto del “se falso” metti un **altro SE**. Excel fa le domande in ordine e si ferma al primo sì.'),
 foglio([['#Nome','#Punteggio','#Giudizio'],['Anna','82','=Ottimo'],['Bruno','58','=Insufficiente'],['Carla','60','=Sufficiente'],['Dario','45','=Insufficiente']], barra=('C2','=SE(B2>=80;"Ottimo";SE(B2>=60;"Sufficiente";"Insufficiente"))')),
 SCALA,
 ricorda('Con `>=` parti dalla soglia **più alta** e scendi. Se cominci da 60, anche chi ha 82 si ferma lì e risulta “Sufficiente”.'),
 errori('**Compare `#NOME?`:** quasi sempre mancano le virgolette intorno a un testo.',
        '**Excel non accetta la formula:** conta le parentesi. Alla fine ne serve una chiusa per ogni SE aperto.',
        '**Compare FALSO:** manca il terzo argomento, cioè che cosa scrivere se la risposta è no.'),
]
