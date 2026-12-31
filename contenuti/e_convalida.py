from pezzi import *
id = 'convalida'
menu = 'Convalida dati'
titolo = 'Convalida dati'
idea = 'Decidi che cosa si può scrivere in una cella, prima che qualcuno sbagli.'
indice = [('Convalida dati','limita i valori ammessi e crea menu a tendina')]
MENU = '''<div class="menuino" aria-hidden="true"><p class="cella">In attesa<span>▾</span></p><ul><li>Pagato</li><li class="on">In attesa</li><li>Scaduto</li></ul></div>'''
corpo = [
 p('È utile soprattutto quando **più persone** compilano lo stesso file: tutti scrivono gli stessi valori, e filtri e formule li trovano.'),
 dove(('Per creare o modificare','Dati > Strumenti dati > Convalida dati')),
 h('Il menu a tendina'),
 due(passi('Creare un menu',
  'Seleziona le celle da compilare.',
  'Vai su **Dati**, **Convalida dati**, scheda **Impostazioni**.',
  'In **Consenti** scegli **Elenco**.',
  'In **Origine** scrivi le voci separate da punto e virgola, `Pagato;In attesa;Scaduto`, oppure seleziona le celle che le contengono.',
  'Premi **OK**.'), MENU),
 ricorda('Se le voci possono cambiare, scrivile in un foglio a parte e usa quelle celle come origine: `=Elenchi!$A$2:$A$4`. Correggi una voce lì e il menu si aggiorna.'),
 h('Che cosa puoi consentire'),
 tabella(['Consenti','Che cosa accetta','Esempio'],
  ['Elenco','solo le voci previste','Pagato, In attesa, Scaduto'],
  ['Numero intero','numeri senza decimali, entro un limite','da 1 a 30 partecipanti'],
  ['Decimale','numeri anche con la virgola','importo maggiore o uguale a 0'],
  ['Data','solo date vere, in un periodo','dal 01/01/2020 in poi'],
  ['Lunghezza testo','un certo numero di caratteri','codice fiscale: uguale a 16'],
  ['Personalizzato','quello che decidi con una formula','`=CONTA.SE($A$2:$A$100;A2)=1` impedisce i doppioni']),
 h('I messaggi per chi compila'),
 tabella(['Scheda','A che cosa serve'],
  ['Messaggio di input','un suggerimento che compare quando si seleziona la cella'],
  ['Messaggio di errore','il testo che compare quando il valore non è valido']),
 p('Nel messaggio di errore scegli anche lo **stile**: solo **Interruzione** blocca davvero. **Avviso** e **Informazione** segnalano il problema, ma lasciano proseguire.'),
 h('Il caso delle date'),
 p('Per Excel una data è un numero, e il formato è solo il modo di mostrarla. La convalida controlla che sia **una data**, non come è stata digitata. Per averle tutte uguali servono quindi due cose insieme:'),
 passi('Date sempre nello stesso formato',
  'Imposta l’aspetto: [[Ctrl]] + [[1]], **Personalizzato**, `gg/mm/aaaa`.',
  'Imposta la convalida: **Consenti: Data**, maggiore o uguale a `01/01/2020`, con stile **Interruzione**.'),
 p('Chi scrive `5/3/26` vedrà comparire 05/03/2026. Chi scrive “da definire” riceverà un errore.'),
 errori('**Un valore sbagliato c’è lo stesso:** la convalida controlla quello che si digita, non quello che si **incolla** né i dati che c’erano già. Per trovarli usa **Dati**, **Convalida dati**, **Cerchia dati non validi**.',
        '**Il menu non ha tutte le voci:** l’origine non comprende le celle aggiunte dopo.',
        '**Per togliere la regola:** seleziona le celle, apri **Convalida dati** e premi **Cancella tutto**.'),
]
