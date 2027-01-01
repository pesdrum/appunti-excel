"""Che cosa dice la voce. Una lista per animazione, una per passo, una riga per frase.
Nel copione (docs/scene.js) k.frase(n) aspetta che cominci la frase n di quel passo.
Numeri, celle e simboli si scrivono come si pronunciano."""
TESTI = {
'se-semplice': [
 ['Ecco i punteggi di una prova: vogliamo sapere chi l’ha superata!', 'Per prima cosa, selezioniamo la cella in cui deve comparire l’esito: ci due.'],
 ['Apriamo la scheda Formule.', 'Qui, nella libreria di funzioni, premiamo Logiche.', 'E dall’elenco scegliamo la funzione se.'],
 ['Il primo argomento è il test: bi due maggiore o uguale a sessanta.', 'Excel confronta il punteggio con la soglia, e risponde vero oppure falso.'],
 ['Se il test è vero, il risultato sarà: superato.', 'Se invece è falso, sarà: non superato.', 'Attenzione: i testi vanno sempre tra virgolette.'],
 ['Confermiamo la formula.', 'Ed ecco il risultato! Nella barra della formula, invece, leggiamo la formula completa.'],
 ['Ora trasciniamo il quadratino verso il basso, per copiare la formula nelle altre righe.', 'Carla ha esattamente sessanta punti, e risulta superato: maggiore o uguale comprende anche la soglia.'],
],
'se-annidato': [
 ['Quando gli esiti sono tre, inseriamo una seconda funzione se dentro la prima.', 'Prende il posto dell’ultimo argomento, quello che vale quando il test è falso.', 'Per il punteggio di Anna il risultato è ottimo. Vediamo perché.'],
 ['Entriamo nella formula con il punteggio di Anna: ottantadue.', 'È maggiore o uguale a ottanta? Sì, il test è vero.', 'Excel restituisce ottimo, e si ferma. Il secondo test non viene nemmeno valutato!'],
 ['Passiamo a Carla, che ha sessanta punti.', 'Il primo test è falso, quindi si passa al secondo.', 'Sessanta è maggiore o uguale a sessanta: il test è vero.', 'Il giudizio è sufficiente.'],
 ['E Dario? Ha quarantacinque punti.', 'Il primo test è falso.', 'Anche il secondo test è falso.', 'Resta l’ultimo valore, che raccoglie tutti gli altri casi: insufficiente.'],
],
'convalida-elenco': [
 ['In questa tabella, lo stato di ogni pagamento va scelto da un elenco.', 'Selezioniamo le celle da compilare, da bi due a bi quattro.'],
 ['Apriamo la scheda Dati.', 'Nel gruppo strumenti dati, premiamo Convalida dati.'],
 ['Si apre la finestra con le impostazioni. Apriamo la casella Consenti.', 'Tra le possibilità scegliamo Elenco.'],
 ['Nella casella Origine scriviamo le voci, separate dal punto e virgola: pagato, in attesa, scaduto.', 'Poi confermiamo.'],
 ['Accanto alla cella compare una freccia: apriamo il menu.', 'E scegliamo la voce che ci serve.'],
 ['Che cosa succede se scriviamo una parola che non è nell’elenco, per esempio pagata?', 'Excel la rifiuta, e mostra un messaggio.', 'Con Riprova possiamo correggere. Con Annulla la cella torna com’era.'],
 ['I messaggi si possono personalizzare. Selezioniamo di nuovo le celle, e riapriamo Convalida dati.', 'Nella scheda Messaggio di input scriviamo un suggerimento per chi compila: un titolo, e una breve istruzione.'],
 ['Nella scheda Messaggio di errore, invece, decidiamo che cosa compare quando il valore non è valido.', 'Scriviamo un testo chiaro, che spieghi come rimediare.', 'Poi confermiamo.'],
 ['Ecco il risultato: appena selezioniamo la cella, compare il nostro suggerimento.', 'E se il valore è sbagliato, Excel mostra il messaggio che abbiamo scritto noi!'],
],
'convalida-nome': [
 ['Se le voci possono cambiare, conviene tenerle in un foglio a parte.', 'Apriamo il foglio Elenchi.', 'Selezioniamo le voci, senza l’intestazione.'],
 ['Nella casella nome, in alto a sinistra, scriviamo un nome: elenco stati, tutto attaccato.', 'Premiamo Invio: da questo momento, il nome indica queste tre celle.'],
 ['Torniamo al foglio Pagamenti.', 'Selezioniamo le celle da compilare.', 'Apriamo di nuovo la scheda Dati.', 'Premiamo Convalida dati.'],
 ['In Consenti scegliamo Elenco.', 'In Origine scriviamo il segno di uguale, seguito dal nome.', 'Senza il segno di uguale, il menu non funzionerebbe.', 'Poi confermiamo.'],
 ['Ecco il menu: le voci sono quelle del foglio Elenchi.', 'Per questo cliente scegliamo: scaduto.'],
 ['Ora correggiamo una voce nel foglio Elenchi: scaduto diventa insoluto.', 'Torniamo al foglio Pagamenti, e apriamo il menu.', 'La voce è già aggiornata. I valori inseriti prima, invece, non cambiano.'],
],
}
