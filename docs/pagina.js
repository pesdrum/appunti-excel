{
const sez=[...document.querySelectorAll('main>section')], voci=[...document.querySelectorAll('nav a')];
function mostra(){
  const id=location.hash.slice(1), s=sez.find(x=>x.id===id)||sez[0];
  sez.forEach(x=>x.hidden=x!==s);
  voci.forEach(a=>{const q=a.hash==='#'+s.id; q?a.setAttribute('aria-current','page'):a.removeAttribute('aria-current'); if(q)a.parentNode.scrollLeft=a.offsetLeft-60});
  document.title=(s===sez[0]?'':s.dataset.menu+' · ')+'Appunti di Excel';
  scrollTo(0,0);
}
addEventListener('hashchange',mostra); mostra();

// Prova del dollaro: la formula di B2 copiata nelle celle vicine
const pd=document.getElementById('prova-dollaro');
if(pd){
  const tipi=[['E1',0,0,'Il riferimento è relativo: cambiano la colonna e la riga.'],['$E$1',1,1,'Il riferimento è assoluto: punta sempre a E1.'],['E$1',0,1,'La riga 1 è bloccata, la colonna cambia copiando a destra.'],['$E1',1,0,'La colonna E è bloccata, la riga cambia copiando in basso.']];
  const box=pd.querySelector('.scelte'), t=pd.querySelector('table'), es=pd.querySelector('.esito');
  const disegna=k=>{
    const [n,c,r,txt]=tipi[k];
    [...box.children].forEach((b,i)=>b.setAttribute('aria-pressed',i===k));
    t.innerHTML='<tr><th></th><th>A</th><th>B</th><th>C</th></tr>'+[0,1,2].map(y=>`<tr><th>${y+1}</th>`+[0,1,2].map(x=>`<td class="${x+y?'':'da'}">=${c?'$':''}${'EFG'[c?0:x]}${r?'$':''}${r?1:1+y}</td>`).join('')+'</tr>').join('');
    es.textContent='Scrivi ='+n+' in A1 e copiala a destra e in basso. '+txt;
  };
  tipi.forEach((q,i)=>{const b=document.createElement('button');b.type='button';b.textContent=q[0];b.onclick=()=>disegna(i);box.append(b)});
  disegna(1);
}

// Prova del SE annidato
const ps=document.getElementById('prova-se');
if(ps){
  const inp=ps.querySelector('input'), li=[...ps.querySelectorAll('li')], es=ps.querySelector('.esito');
  const calcola=()=>{
    if(inp.value===''){li.forEach(l=>l.className='');es.textContent='Scrivi un numero.';return}
    const v=+inp.value, i=li.findIndex(l=>!l.dataset.min||v>=+l.dataset.min);
    li.forEach((l,j)=>l.className=j===i?'si':j>i?'dopo':'');
    es.textContent=['Il primo test è VERO: Excel restituisce “Ottimo” e non valuta il secondo.','Il primo test è FALSO, il secondo è VERO.','Entrambi i test sono FALSI: Excel restituisce l’ultimo valore.'][i];
  };
  inp.addEventListener('input',calcola); calcola();
}
}
