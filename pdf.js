// Stampa in PDF ogni argomento e il fascicolo completo. Lo chiama build.py
const {chromium}=require('playwright');
(async()=>{
 const [,,dir,...arg]=process.argv, b=await chromium.launch(), p=await b.newPage();
 const stampa=async(nome,titolo)=>p.pdf({path:`${dir}/pdf/${nome}.pdf`,preferCSSPageSize:true,printBackground:true,tagged:true,displayHeaderFooter:true,headerTemplate:'<span></span>',
  footerTemplate:`<div style="font:8px Arial;color:#595959;width:100%;padding:0 14mm;display:flex;justify-content:space-between"><span>Appunti di Excel · ${titolo}</span><span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>`});
 const pronta=async()=>{await p.waitForFunction(()=>window.animazioniPronte);await p.evaluate(async()=>{await document.fonts.ready;fotogrammi();await Promise.all([...document.images].map(i=>i.decode()))})};
 for(const a of arg){const [id,t]=a.split('|');await p.goto(`file://${dir}/index.html#${id}`);await p.reload();await pronta();await stampa('Excel_'+id,t)}
 await p.evaluate(()=>document.body.classList.add('tutto'));await stampa('Excel_appunti_completi','tutti gli argomenti');
 await b.close();
})();
