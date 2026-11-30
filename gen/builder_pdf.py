"""In-browser PDF maker for 'Build a paper' (uses jsPDF).  Every question is an image at true exam size:
real OCR parts are the crops with OCR's question numbers painted out (past/nonum/), our questions are
pre-rendered by gen/qimages.py.  Questions are numbered 01, 02 ... in the left margin, split across
pages only at blank rows, with a cover, page numbers and 'Turn over' like an exam paper.  The mark
scheme is a separate landscape PDF, as OCR prints them."""

JSPDF = '<script src="https://cdnjs.cloudflare.com/ajax/libs/jspdf/2.5.1/jspdf.umd.min.js"></script>'

JS = r"""
(function(){
const PT = 25.4/72;                       // mm per point
const img_cache = {};
function loadImg(url){
  if(img_cache[url])return img_cache[url];
  return img_cache[url]=new Promise((res,rej)=>{const im=new Image();im.onload=()=>{
      try{const c=document.createElement('canvas');c.width=im.naturalWidth;c.height=im.naturalHeight;const g=c.getContext('2d');g.fillStyle='#fff';g.fillRect(0,0,c.width,c.height);g.drawImage(im,0,0);
        const d=g.getImageData(0,0,c.width,c.height).data;const white=new Uint8Array(c.height);
        for(let y=0;y<c.height;y++){let ok=1;for(let x=0;x<c.width;x+=2){if(d[(y*c.width+x)*4]<235){ok=0;break}}white[y]=ok}
        res({c,white,w:c.width,h:c.height})}catch(e){rej(e)}};
    im.onerror=()=>rej(new Error('could not load '+url));im.src=url});
}
function sliceData(src,y0,y1){const c=document.createElement('canvas');c.width=src.w;c.height=y1-y0;c.getContext('2d').drawImage(src.c,0,y0,src.w,y1-y0,0,0,src.w,y1-y0);return c.toDataURL('image/png')}
// ------------------------------------------------------------------ question paper
async function paperPDF(P){
  const {jsPDF}=window.jspdf; const doc=new jsPDF({unit:'mm',format:'a4',compress:true});
  const TOP=17, BOT=279, X=30*PT;
  const tot=P.real.concat(P.gen).reduce((s,x)=>s+x.mk,0), mins=Math.round(tot*1.35);
  // ---- cover
  doc.setFont('helvetica','bold');doc.setFontSize(22);doc.text('Practice paper',16,30);
  doc.setFontSize(15);doc.text('A Level Chemistry A',16,40);
  doc.setFont('helvetica','normal');doc.setFontSize(12);
  const topicLine=doc.splitTextToSize('Topics: '+P.topics.join(', '),178);doc.text(topicLine,16,49);
  let y=49+topicLine.length*5.5+3;
  doc.setFont('helvetica','bold');doc.setFontSize(11);doc.text(`Time allowed: ${mins} minutes`,16,y);y+=8;
  doc.setLineWidth(0.3);doc.rect(16,y,88,34);doc.setFontSize(10);doc.text('You must have:',19,y+6);doc.setFont('helvetica','normal');doc.text('• the Data Sheet for Chemistry A',19,y+11);
  doc.setFont('helvetica','bold');doc.text('You can use:',19,y+19);doc.setFont('helvetica','normal');doc.text(['• a scientific or graphical calculator','• an HB pencil'],19,y+24);y+=42;
  doc.roundedRect(16,y,178,38,3,3);doc.setFontSize(10.5);doc.text('Please write clearly in black ink.',19,y+7);
  doc.text('Centre number',19,y+18);for(let i=0;i<5;i++)doc.rect(46+i*8,y+12.5,8,8);doc.text('Candidate number',110,y+18);for(let i=0;i<4;i++)doc.rect(158+i*8,y+12.5,8,8);
  doc.text('First name(s)',19,y+28);doc.line(46,y+28.5,190,y+28.5);doc.text('Last name',19,y+35);doc.line(46,y+35.5,190,y+35.5);y+=47;
  const info=[['INSTRUCTIONS',['Use black ink. You can use an HB pencil, but only for graphs and diagrams.','Write your answer to each question in the space provided.','Answer all the questions.',
      'Where appropriate, your answer should be supported with working. Marks might be given for using a correct method, even if your answer is wrong.']],
    ['INFORMATION',[`The total mark for this paper is ${tot}.`,'The marks for each question are shown in brackets [ ].','Quality of extended response will be assessed in questions marked with an asterisk (*).','This document has ## pages.']],
    ['ADVICE',['Read each question carefully before you start your answer.']]];
  let pagesLine=null;
  for(const [h,lines] of info){doc.setFont('helvetica','bold');doc.text(h,16,y);y+=5.5;doc.setFont('helvetica','normal');
    for(const l of lines){if(l.includes('##')){pagesLine={y,text:l};y+=5;continue}const w=doc.splitTextToSize('• '+l,176);doc.text(w,16,y);y+=w.length*5}y+=3}
  doc.setFontSize(7.5);doc.setTextColor(90);doc.text(`Made with the H432 revision site paper builder (set ${P.seed}). Real questions are from OCR A Level Chemistry A papers, June 2017 - June 2025, © OCR; practice questions are original.`,16,272,{maxWidth:178});doc.setTextColor(0);
  // ---- questions
  let n=1;
  async function place(it){
    const src=await loadImg(it.img);
    const k=PT/1.5;                         // mm per pixel for question images (rendered at zoom 1.5 from points)
    const label=String(n).padStart(2,'0')+(it.star?'*':'');n++;
    let y0=0, first=true;
    const hmm=src.h*k;
    // keep a question together when it would fit on a fresh page: always for multiple choice and short items
    if(hmm>BOT-y && hmm<=BOT-TOP && (it.k==='m'||it.mcq||hmm<0.55*(BOT-TOP)||(BOT-y)<0.25*(BOT-TOP))){doc.addPage();y=TOP}
    if((BOT-y)<20){doc.addPage();y=TOP}
    while(y0<src.h){
      const roomPx=Math.floor((BOT-y)/k);
      let y1=Math.min(src.h,y0+roomPx);
      if(y1<src.h){                            // cut at the last blank row that fits
        let c=y1;while(c>y0+40&&!src.white[c])c--;
        if(c<=y0+40){ if(y>TOP+2){doc.addPage();y=TOP;continue} } else y1=c;
      }
      doc.addImage(sliceData(src,y0,y1),'PNG',X,y,src.w*k,(y1-y0)*k,undefined,'FAST');
      if(first){doc.setFont('helvetica','bold');doc.setFontSize(11);doc.text(label,X+(it.k==='past'?6.6:4.9),y+5.1);first=false}
      y+=(y1-y0)*k;y0=y1;
      if(y0<src.h){doc.addPage();y=TOP}
    }
    y+=4;
  }
  async function section(title,sub,items){
    if(!items.length)return;
    doc.addPage();y=TOP+2;doc.setFont('helvetica','bold');doc.setFontSize(12);doc.text(title,105,y,{align:'center'});
    doc.setFont('helvetica','normal');doc.setFontSize(9.5);doc.text(sub,105,y+5,{align:'center'});y+=12;
    for(const it of items){await place(it);P.progress(n-1)}
  }
  await section(`SECTION A`,P.real.length?'Real OCR questions':'Practice questions',P.real.length?P.real:P.gen);
  if(P.real.length)await section('SECTION B','Practice questions',P.gen);
  if(BOT-y<12){doc.addPage();y=TOP}
  doc.setFont('helvetica','bold');doc.setFontSize(11);doc.text('END OF QUESTION PAPER',105,y+6,{align:'center'});
  // additional answer space
  doc.addPage();doc.setFont('helvetica','bold');doc.text('ADDITIONAL ANSWER SPACE',105,TOP+2,{align:'center'});doc.setFont('helvetica','normal');doc.setFontSize(9.5);
  doc.text('If you need extra space use this lined page. The question numbers must be clearly shown in the margin.',105,TOP+8,{align:'center'});
  doc.setDrawColor(150);for(let yy=TOP+18;yy<BOT;yy+=8.2)doc.line(15,yy,195,yy);doc.line(31,TOP+12,31,BOT);doc.setDrawColor(0);
  // ---- page furniture
  const N=doc.getNumberOfPages();
  for(let p=1;p<=N;p++){doc.setPage(p);doc.setFontSize(7);doc.setTextColor(90);doc.setFont('helvetica','normal');
    doc.text(`H432 practice paper · set ${P.seed} · not an OCR publication`,15,290);doc.setTextColor(0);
    if(p>1){doc.setFont('helvetica','bold');doc.setFontSize(10.5);doc.text(String(p),105,10,{align:'center'})}
    if(p<N){doc.setFont('helvetica','bold');doc.setFontSize(10.5);doc.text('Turn over',195,289,{align:'right'})}}
  doc.setPage(1);doc.setFont('helvetica','normal');doc.setFontSize(10.5);
  if(pagesLine)doc.text(pagesLine.text.replace('##',String(N)).replace(/^/,'• '),16,pagesLine.y);
  return doc;
}
// ------------------------------------------------------------------ mark scheme (landscape)
async function msPDF(P){
  const {jsPDF}=window.jspdf; const doc=new jsPDF({unit:'mm',format:'a4',orientation:'landscape',compress:true});
  const TOP=16, BOT=198, X=40*PT, k=PT/1.25;
  const all=P.real.concat(P.gen);const tot=all.reduce((s,x)=>s+x.mk,0);
  doc.setFont('helvetica','bold');doc.setFontSize(18);doc.text('Mark scheme',15,22);
  doc.setFont('helvetica','normal');doc.setFontSize(11);doc.text(doc.splitTextToSize(`Practice paper set ${P.seed} · ${tot} marks · topics: ${P.topics.join(', ')}`,265),15,30);
  let y=42;
  // multiple-choice answers first, as a table
  const mc=[];all.forEach((it,i)=>{if(it.k==='m'||it.mcq)mc.push([String(i+1).padStart(2,'0'),it.ans==='void'?'any (voided by OCR)':(it.ans||'?')])});
  if(mc.length){doc.setFont('helvetica','bold');doc.setFontSize(11);doc.text('Multiple-choice questions',15,y);y+=4;doc.setFontSize(10);
    doc.setLineWidth(0.25);doc.rect(15,y,60,7);doc.text('Question',18,y+5);doc.text('Answer',48,y+5);y+=7;doc.setFont('helvetica','normal');
    for(const [q,a] of mc){if(y>BOT-7){doc.addPage();y=TOP}doc.rect(15,y,60,7);doc.text(q,18,y+5);doc.setFont('helvetica','bold');doc.text(a,48,y+5);doc.setFont('helvetica','normal');y+=7}
    y+=8}
  for(let i=0;i<all.length;i++){const it=all[i];if(it.k==='m'||it.mcq)continue;
    const label='Question '+String(i+1).padStart(2,'0')+(it.k==='past'?`   (OCR ${it.n})`:'');
    if(!it.msi){if(y>BOT-10){doc.addPage();y=TOP}doc.setFont('helvetica','bold');doc.setFontSize(11);doc.text(label+' – see the OCR mark scheme',15,y);y+=8;continue}
    const src=await loadImg(it.msi);
    if(y>BOT-25){doc.addPage();y=TOP}
    doc.setFont('helvetica','bold');doc.setFontSize(11);doc.text(label,15,y);y+=2;
    let y0=0;
    while(y0<src.h){const roomPx=Math.floor((BOT-y)/k);let y1=Math.min(src.h,y0+roomPx);
      if(y1<src.h){let c=y1;while(c>y0+30&&!src.white[c])c--;if(c>y0+30)y1=c}
      doc.addImage(sliceData(src,y0,y1),'PNG',X,y,src.w*k,(y1-y0)*k,undefined,'FAST');y+=(y1-y0)*k;y0=y1;
      if(y0<src.h){doc.addPage();y=TOP}}
    y+=7;P.progress(i+1)}
  const N=doc.getNumberOfPages();
  for(let p=1;p<=N;p++){doc.setPage(p);doc.setFontSize(7);doc.setTextColor(90);doc.setFont('helvetica','normal');doc.text(`H432 practice paper set ${P.seed} · mark scheme · page ${p} of ${N}`,15,205);doc.setTextColor(0)}
  return doc;
}
window.BP_PDF={paperPDF,msPDF};
})();
"""
