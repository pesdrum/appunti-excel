from pezzi import *
id = 'formattazione'
menu = 'Formattazione condizionale'
titolo = 'Formattazione condizionale'
idea = 'Applica un formato alle celle che soddisfano una condizione e lo aggiorna quando i dati cambiano.'
indice = [('Formattazione condizionale','colora celle o righe in base al contenuto')]
R = [['#Cliente','#Scadenza','#Importo','#Stato'],['Rossi','10/03','250','Pagato'],['~Verdi','~15/03','~480','~Scaduto'],['Neri','20/03','130','Pagato'],['~Gallo','~22/03','~90','~Scaduto']]
C = [['#Cliente','#Scadenza','#Importo','#Stato'],['Rossi','10/03','250','Pagato'],['Verdi','15/03','~480','Scaduto'],['Neri','20/03','130','Pagato'],['Gallo','22/03','90','Scaduto']]
corpo = [
 p('Una regola è formata da tre elementi: una **condizione**, un **formato** e l’**intervallo** a cui si applica. Excel verifica la condizione per ogni cella dell’intervallo e la ricalcola quando i dati cambiano. Il formato si sovrappone a quello della cella, senza modificarne il valore.'),
 dove(('Tutte le regole','Home > Stili > Formattazione condizionale'),('Elenco e modifica','Home > Stili > Formattazione condizionale > Gestisci regole')),
 h('Regole predefinite'),
 tabella(['Tipo di regola','Condizione o effetto'],
  ['Regole evidenziazione celle','confronto con un valore (maggiore, minore, tra, uguale), testo contenuto, data, valori duplicati'],
  ['Regole Primi/Ultimi','posizione nell’intervallo: primi o ultimi 10, primo o ultimo 10%, sopra o sotto la media'],
  ['Barre dei dati','barra proporzionale al valore'],
  ['Scale di colori','sfumatura tra il valore minimo e il massimo dell’intervallo'],
  ['Set di icone','icona assegnata in base a soglie, modificabili da Gestisci regole']),
 p('Le prime due confrontano ogni cella con un valore o con una statistica. Barre, scale e icone rappresentano invece la posizione di ogni valore rispetto agli altri: se cambia il massimo, può cambiare l’aspetto di tutte le celle.'),
 passi('Evidenziare gli importi superiori a 300',
  'Seleziona l’intervallo `C2:C5`.',
  'Scegli **Formattazione condizionale**, **Regole evidenziazione celle**, **Maggiore di**.',
  'Scrivi `300`, oppure seleziona una cella che contiene la soglia: Excel inserisce un riferimento assoluto, e potrai cambiare la soglia senza modificare la regola.',
  'Scegli il formato e conferma con **OK**.'),
 foglio(C, nota='La condizione riguarda il valore della cella stessa, quindi si colora solo l’importo.'),
 h('Regole basate su una formula'),
 p('Servono quando il formato di una cella dipende dal contenuto di **un’altra cella**, per esempio per colorare l’intera riga in base allo stato. La formula deve restituire VERO o FALSO, e il formato si applica dove restituisce VERO.'),
 foglio(R, barra=('Regola','=$D2="Scaduto"'), nota='Intervallo a cui si applica la regola: `A2:D5`.'),
 passi('Creare la regola',
  'Seleziona `A2:D5` partendo da `A2`, senza le intestazioni.',
  'Scegli **Formattazione condizionale**, **Nuova regola**, **Utilizza una formula per determinare le celle da formattare**.',
  'Scrivi `=$D2="Scaduto"`, cioè la formula valida per la **cella attiva**, quella da cui è partita la selezione.',
  'Premi **Formato**, imposta il **Riempimento** e conferma con **OK**.'),
 p('Excel adatta la formula alle altre celle **come se la copiasse**, quindi valgono le regole dei riferimenti relativi e assoluti:'),
 tabella(['Formula','Che cosa controlla ogni cella','Risultato'],
  ['`=$D2="Scaduto"`','la colonna D della propria riga','si colora la riga intera'],
  ['`=D2="Scaduto"`','una colonna diversa per ogni cella: A guarda D, B guarda E','si colora solo la colonna A'],
  ['`=$D$2="Scaduto"`','sempre la cella D2','si colora tutto o niente']),
 ricorda('Prima di creare la regola, prova la formula in una colonna libera del foglio e copiala in basso: vedrai VERO o FALSO riga per riga.'),
 h('Più regole sullo stesso intervallo'),
 p('In **Gestisci regole** le regole si applicano **dall’alto verso il basso**. Se due regole vere impostano la stessa proprietà, per esempio il colore di riempimento, prevale quella più in alto; se impostano proprietà diverse, gli effetti si sommano. **Interrompi se Vera** impedisce di valutare le regole successive. Le frecce cambiano l’ordine, il campo **Si applica a** l’intervallo.'),
 errori('**Si colorano righe sbagliate, spostate di una o più posizioni:** la riga nella formula non è quella della cella attiva. Se la selezione parte dalla riga 2, la formula deve contenere `$D2`.',
        '**Una soglia “minore di” colora anche le celle vuote:** in un confronto numerico una cella vuota vale 0.',
        '**Il colore non si toglie dal pulsante Riempimento:** dipende dalla regola, che va modificata o eliminata.',
        '**Le regole si moltiplicano:** copiando e incollando le celle si copiano anche le loro regole. Incolla solo i valori e ripulisci i doppioni in Gestisci regole.'),
]
