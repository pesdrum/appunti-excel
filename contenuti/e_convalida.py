from pezzi import *
id = 'convalida'
menu = 'Convalida dati'
titolo = 'Convalida dati'
idea = 'Definisce quali valori sono ammessi in una cella e come reagire a quelli non validi.'
indice = [('Convalida dati','limita i valori ammessi e crea menu a tendina')]
MENU = '''<div class="menuino" aria-hidden="true"><p class="cella">In attesa<span>▾</span></p><ul><li>Pagato</li><li class="on">In attesa</li><li>Scaduto</li></ul></div>'''
corpo = [
 p('La convalida associa a una cella una **regola di immissione**. Excel la verifica quando si conferma un valore digitato e, se la regola non è rispettata, mostra un messaggio. Serve soprattutto nei file compilati da più persone: valori scritti in modo uniforme sono la condizione perché filtri, CONTA.SE e SOMMA.SE diano risultati corretti.'),
 dove(('Creare o modificare','Dati > Strumenti dati > Convalida dati'),('Trovare i valori non validi','Dati > Strumenti dati > Convalida dati > Cerchia dati non validi')),
 h('Tipi di convalida'),
 tabella(['Consenti','Valori accettati','Esempio'],
  ['Elenco','solo le voci indicate in Origine, con menu a tendina','Pagato, In attesa, Scaduto'],
  ['Numero intero','numeri senza decimali, entro i limiti indicati','tra 1 e 30'],
  ['Decimale','numeri con o senza decimali','maggiore o uguale a 0'],
  ['Data, Ora','date o orari, entro i limiti indicati','maggiore o uguale a 01/01/2020'],
  ['Lunghezza testo','contenuti con un certo numero di caratteri','uguale a 16, per un codice fiscale'],
  ['Personalizzato','valori per cui una formula restituisce VERO','`=CONTA.SE($A$2:$A$100;A2)=1`']),
 p('**Ignora celle vuote**, attivo in partenza, consente di lasciare vuota la cella. I limiti possono essere anche riferimenti a celle o formule, per esempio `=OGGI()`.'),
 h('Elenco: il menu a tendina'),
 due(passi('Creare un menu',
  'Seleziona le celle da compilare.',
  'Apri **Convalida dati**, scheda **Impostazioni**.',
  'In **Consenti** scegli **Elenco**.',
  'In **Origine** scrivi le voci separate da punto e virgola, `Pagato;In attesa;Scaduto`, oppure indica l’intervallo che le contiene.',
  'Conferma con **OK**.'), MENU),
 tabella(['Origine','Quando conviene'],
  ['Voci scritte a mano','poche voci che non cambiano: per modificarle bisogna riaprire la regola'],
  ['Intervallo: `=Elenchi!$A$2:$A$4`','voci condivise da più menu: si correggono una volta sola. Le voci aggiunte sotto A4 restano escluse'],
  ['Colonna di una tabella','elenchi che crescono: se l’origine è l’intera colonna di una tabella creata con [[Ctrl]] + [[T]], le voci nuove entrano nel menu']),
 ricorda('L’intervallo di origine va scritto con riferimenti **assoluti**. Con riferimenti relativi scorre insieme alle celle convalidate, e i menu più in basso perdono le prime voci.'),
 h('Personalizzato: una formula come regola'),
 p('La formula si scrive per la **cella attiva** della selezione, come nella formattazione condizionale, e il valore è accettato se il risultato è VERO. Con `=CONTA.SE($A$2:$A$100;A2)=1`, applicata ad `A2:A100`, un codice già presente nella colonna viene rifiutato: il conteggio sarebbe 2.'),
 h('Messaggi e livello di blocco'),
 p('La scheda **Messaggio di input** mostra un’istruzione quando si seleziona la cella. La scheda **Messaggio di errore** stabilisce che cosa succede con un valore non valido:'),
 tabella(['Stile','Effetto'],
  ['Interruzione','il valore è rifiutato: si può solo riprovare o annullare'],
  ['Avviso','Excel chiede conferma, e chi compila può proseguire'],
  ['Informazione','Excel segnala il problema, e basta premere OK per proseguire']),
 h('Le date: valore e formato'),
 p('Excel memorizza una data come **numero seriale**, cioè i giorni contati a partire dal 1° gennaio 1900: 05/03/2026 è 46086. Il formato stabilisce solo come viene mostrato. La convalida controlla il **valore**, non come è stato digitato: `5/3/26` e `05/03/2026` sono la stessa data. Per avere una colonna uniforme servono due impostazioni:'),
 passi('Una colonna di sole date, nello stesso formato',
  '**Formato:** [[Ctrl]] + [[1]], scheda **Numero**, **Personalizzato**, tipo `gg/mm/aaaa`.',
  '**Convalida:** **Consenti: Data**, maggiore o uguale a `01/01/2020`, stile **Interruzione**.'),
 p('Un testo come “da definire” viene rifiutato. Una data minima realistica esclude anche i numeri digitati per errore: 5, per Excel, sarebbe il 5 gennaio 1900.'),
 errori('**C’è un valore non valido:** la convalida agisce solo su ciò che si digita. Non controlla i dati già presenti né quelli **incollati**, e un normale incolla sostituisce anche la regola della cella. **Cerchia dati non validi** li evidenzia.',
        '**Il menu è incompleto:** l’intervallo di origine non comprende le voci aggiunte dopo.',
        '**Per eliminare la regola:** seleziona le celle, apri **Convalida dati** e premi **Cancella tutto**.'),
]
