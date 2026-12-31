from pezzi import *
id = 'formattazione'
menu = 'Formattazione condizionale'
titolo = 'Formattazione condizionale'
idea = 'Le celle si colorano da sole in base a quello che contengono.'
indice = [('Formattazione condizionale','colora celle o righe in base al contenuto')]
R = [['#Cliente','#Scadenza','#Importo','#Stato'],['Rossi','10/03','250','Pagato'],['~Verdi','~15/03','~480','~Scaduto'],['Neri','20/03','130','Pagato'],['~Gallo','~22/03','~90','~Scaduto']]
C = [['#Cliente','#Scadenza','#Importo','#Stato'],['Rossi','10/03','250','Pagato'],['Verdi','15/03','~480','Scaduto'],['Neri','20/03','130','Pagato'],['Gallo','22/03','90','Scaduto']]
corpo = [
 p('Cambia solo l’**aspetto** della cella, mai il valore. Se il dato cambia, il colore si aggiorna.'),
 dove(('Per tutte le regole','Home > Stili > Formattazione condizionale')),
 h('Le regole già pronte'),
 tabella(['Voce del menu','A che cosa serve'],
  ['Regole evidenziazione celle','colora i valori maggiori, minori, uguali a…, un testo, una data, i duplicati'],
  ['Regole Primi/Ultimi','colora i primi 10, gli ultimi 10, i valori sopra o sotto la media'],
  ['Barre dei dati','disegna in ogni cella una barra lunga quanto il valore'],
  ['Scale di colori','sfuma dal valore più basso al più alto'],
  ['Set di icone','aggiunge frecce, semafori o bandierine']),
 passi('Colorare gli importi sopra i 300 euro',
  'Seleziona gli importi, da `C2` a `C5`.',
  'Vai su **Home**, **Formattazione condizionale**, **Regole evidenziazione celle**, **Maggiore di**.',
  'Scrivi `300`, oppure clicca su una cella che contiene la soglia: così potrai cambiarla senza rifare la regola.',
  'Scegli il colore e premi **OK**.'),
 foglio(C, nota='Si colora solo la cella che supera la soglia.'),
 h('Colorare tutta la riga, con una formula'),
 p('Le regole pronte guardano la cella che colorano. Per colorare **la riga intera** in base a una sola colonna serve una formula che risponda vero o falso.'),
 foglio(R, barra=('Regola','=$D2="Scaduto"'), nota='La regola è applicata all’intervallo `A2:D5`.'),
 passi('Creare la regola',
  'Seleziona tutti i dati **senza le intestazioni**, partendo da `A2`.',
  'Vai su **Home**, **Formattazione condizionale**, **Nuova regola**.',
  'Scegli **Utilizza una formula per determinare le celle da formattare**.',
  'Scrivi la formula pensando alla **prima riga selezionata**: `=$D2="Scaduto"`.',
  'Premi **Formato**, scegli il colore nella scheda **Riempimento** e conferma con **OK**.'),
 ricorda('Perché `$D2`? Il `$` tiene fermo lo sguardo sulla colonna D, mentre il numero di riga scorre. Così ogni cella della riga controlla lo stesso stato.'),
 h('Modificare o togliere una regola'),
 p('**Formattazione condizionale**, **Gestisci regole**. In alto scegli **Questo foglio di lavoro** per vederle tutte. Le regole in alto hanno la precedenza su quelle in basso.'),
 errori('**Si colorano le righe sbagliate:** la formula parla di una riga diversa dalla prima selezionata. Se la selezione parte dalla riga 2, scrivi `$D2`.',
        '**Si colora una sola cella per riga, magari quella sbagliata:** manca il `$` davanti alla lettera della colonna.',
        '**Si colora tutto o niente:** c’è un `$` di troppo davanti al numero di riga.'),
]
