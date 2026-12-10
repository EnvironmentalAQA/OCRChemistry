"""'Build a paper': pick topics and a mark total; the page assembles a paper with a section of real OCR
questions and a section of practice (generated) questions, each hitting its mark total exactly.
Everything runs in the browser from data.js, so any combination works with no rebuild."""
from bank.topics import TOPICS, MODULES
from . import builder_pdf

CSS = """
.bp-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}@media(max-width:900px){.bp-grid{grid-template-columns:1fr 1fr}}@media(max-width:600px){.bp-grid{grid-template-columns:1fr}}
.bp-mod{background:var(--card);border:1px solid var(--line);border-left:5px solid var(--mc);border-radius:12px;padding:10px 12px}
.bp-mod>label{font-weight:700;display:flex;gap:6px;align-items:center;margin-bottom:4px}
.bp-mod .t{display:flex;gap:6px;align-items:flex-start;font-size:.88rem;padding:2px 0;cursor:pointer}.bp-mod .t input{margin-top:3px}
.bp-mod .t .c{font-family:var(--display);font-weight:700;color:var(--mc);min-width:38px}.bp-mod .t .av{color:var(--muted);font-size:.76rem;margin-left:auto;white-space:nowrap}
.bp-opts{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin:14px 0}@media(max-width:900px){.bp-opts{grid-template-columns:1fr 1fr}}
.bp-opts .card{padding:12px 14px}.bp-opts b{display:block;margin-bottom:6px;font-size:.92rem}
.bp-opts input[type=number]{width:90px;font:inherit;padding:5px 8px;border:1px solid var(--line);border-radius:8px;background:var(--input);color:var(--ink)}
.bp-opts .chips button{font:inherit;font-size:.82rem;border:1px solid var(--line);background:var(--soft);color:var(--ink);border-radius:999px;padding:2px 10px;margin:4px 4px 0 0;cursor:pointer}
.bp-opts .chips button.on{background:var(--accent);border-color:var(--accent);color:#fff}
.bp-opts input[type=range]{width:100%}
.bp-sum{display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin:10px 0}
.bp-msg{color:var(--bad);font-weight:600}.bp-dl{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:12px 0}
.bp-sec{font-family:var(--display);font-weight:700;font-size:1.25rem;margin:26px 0 6px;padding-bottom:6px;border-bottom:2px solid var(--line)}
.bp-sec small{font-family:Inter;font-weight:400;color:var(--muted);font-size:.9rem;margin-left:8px}
.bp-q{position:relative}.bp-q>.bp-num{position:absolute;left:-46px;top:16px;font-family:var(--display);font-weight:700;font-size:1.2rem;color:var(--muted)}
@media(max-width:1250px){.bp-q>.bp-num{position:static;display:block;margin:14px 0 -10px}}
#bp-paper .stbtns{display:none}
@media print{#bp-setup,.bp-sum,.timer,.bp-dl{display:none!important}#bp-paper details.ms{display:none}body.print-ms #bp-paper details.ms{display:block}body.print-ms #bp-paper .msimg{display:block}
.bp-q{break-inside:avoid}.bp-q>.bp-num{position:static}}
"""

JS = r"""
(function(){
const D = window.QDATA.items;
const byId = {}; D.forEach(it => byId[it.id] = it);
const $ = s => document.querySelector(s), $$ = s => [...document.querySelectorAll(s)];
// ---------------------------------------------------------------- seeded random
function rng(seed){let a=seed>>>0||1;return ()=>{a|=0;a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
function shuffle(arr,r){const a=arr.slice();for(let i=a.length-1;i>0;i--){const j=Math.floor(r()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a}
// ---------------------------------------------------------------- settings
const st = {mix:50, mcq:true, dmin:1, dmax:5};
function chosen(){return $$('#bp-topics input.tp:checked').map(i=>i.value)}
function avail(){
  const T = new Set(chosen());
  let real=0, gen=0;
  D.forEach(it=>{if(!it.t.some(t=>T.has(t)))return; if(it.d<st.dmin||it.d>st.dmax)return;
    if(!st.mcq&&(it.k==='m'||it.mcq))return; if(it.k==='past')real+=it.mk; else gen+=it.mk});
  return {real,gen};
}
function refresh(){
  // module boxes reflect their topics
  $$('.bp-mod').forEach(m=>{const tps=[...m.querySelectorAll('input.tp')];const n=tps.filter(i=>i.checked).length;const mb=m.querySelector('input.md');mb.checked=n===tps.length;mb.indeterminate=n>0&&n<tps.length});
  const a=avail(), n=chosen().length;
  $('#bp-avail').textContent = n ? `${n} topic${n>1?'s':''} · available: ${a.real} marks of real OCR questions, ${a.gen} marks of practice questions` : 'Choose at least one topic.';
  $('#bp-mixlab').textContent = st.mix===100?'Real OCR questions only':st.mix===0?'Practice questions only':`${st.mix}% real OCR · ${100-st.mix}% practice`;
  $('#bp-time').textContent = Math.round((+$('#bp-marks').value||0)*1.35)+' minutes (OCR pace: 100 marks in 2 h 15 min)';
}
// per-topic availability labels
$$('#bp-topics input.tp').forEach(i=>{let r=0,g=0;D.forEach(it=>{if(!it.t.includes(i.value))return;if(it.k==='past')r+=it.mk;else g+=it.mk});
  i.closest('label').querySelector('.av').textContent=`${r} / ${g}`});
$$('#bp-topics input.md').forEach(mb=>mb.addEventListener('change',()=>{mb.closest('.bp-mod').querySelectorAll('input.tp').forEach(i=>i.checked=mb.checked);refresh()}));
$$('#bp-topics input.tp').forEach(i=>i.addEventListener('change',refresh));
$('#bp-all').onclick=()=>{$$('#bp-topics input.tp').forEach(i=>i.checked=true);refresh()};
$('#bp-none').onclick=()=>{$$('#bp-topics input.tp').forEach(i=>i.checked=false);refresh()};
$$('[data-paper]').forEach(b=>b.onclick=()=>{const mods=b.dataset.paper.split(',');$$('#bp-topics input.tp').forEach(i=>i.checked=mods.includes(i.dataset.mod));refresh()});
$$('#bp-markchips button').forEach(b=>b.onclick=()=>{$('#bp-marks').value=b.dataset.m;$$('#bp-markchips button').forEach(x=>x.classList.toggle('on',x===b));refresh()});
$('#bp-marks').addEventListener('input',()=>{$$('#bp-markchips button').forEach(x=>x.classList.toggle('on',x.dataset.m===$('#bp-marks').value));refresh()});
$('#bp-mix').addEventListener('input',e=>{st.mix=+e.target.value;refresh()});
$$('#bp-mixchips button').forEach(b=>b.onclick=()=>{st.mix=+b.dataset.v;$('#bp-mix').value=st.mix;refresh()});
$('#bp-mcq').addEventListener('change',e=>{st.mcq=e.target.checked;refresh()});
$('#bp-old').addEventListener('change',e=>{st.old=+e.target.value;refresh()});
$('#bp-dmin').addEventListener('change',e=>{st.dmin=+e.target.value;if(st.dmin>st.dmax){st.dmax=st.dmin;$('#bp-dmax').value=st.dmax}refresh()});
$('#bp-dmax').addEventListener('change',e=>{st.dmax=+e.target.value;if(st.dmax<st.dmin){st.dmin=st.dmax;$('#bp-dmin').value=st.dmin}refresh()});
// ---------------------------------------------------------------- assembly
function code(t){return (window.TOPIC_CODES[t]||'9').split('.').map(x=>String(x).padStart(2,'0')).join('.')}
function pick(pool, target, T, r, maxMcqShare){
  if(target<=0||!pool.length)return [];
  // interleave topics so every chosen topic is represented early
  const groups={};pool.forEach(it=>{const t=it.t.find(x=>T.has(x));(groups[t]=groups[t]||[]).push(it)});
  let best=null;
  for(let attempt=0;attempt<400;attempt++){
    const qs=Object.values(groups).map(g=>shuffle(g,r));const order=[];
    let k=0;while(qs.some(q=>q.length)){const q=qs[k%qs.length];if(q.length)order.push(q.shift());k++}
    if(attempt>0)for(let i=0;i<order.length;i++){if(r()<0.25){const j=Math.floor(r()*order.length);[order[i],order[j]]=[order[j],order[i]]}}
    const sel=[],used=new Set();let left=target,mcq=0;
    for(const it of order){const isM=it.k==='m'||it.mcq;if(it.mk>left||used.has(it.id))continue;
      if(isM&&mcq+1>Math.max(1,Math.floor(target*maxMcqShare)))continue;
      if(it.lor&&sel.filter(x=>x.lor).length>=Math.max(1,Math.round(target/50)))continue;
      sel.push(it);used.add(it.id);left-=it.mk;if(isM)mcq++;if(!left)break}
    if(left>0){const cap=Math.max(1,Math.floor(target*maxMcqShare));
      const fill=order.find(it=>!used.has(it.id)&&it.mk===left&&!(it.k==='m'||it.mcq))||(mcq<cap?order.find(it=>!used.has(it.id)&&it.mk===left):null);
      if(fill){sel.push(fill);left=0}}
    if(!best||left<best.left){best={sel,left}}
    if(!left)break;
  }
  return best.sel;
}
function generate(seed){
  const T=new Set(chosen());const N=Math.max(5,Math.min(200,+$('#bp-marks').value||70));
  if(!T.size){$('#bp-msg').textContent='Choose at least one topic first.';return}
  const r=rng(seed);
  const ok=it=>it.t.some(t=>T.has(t))&&it.d>=st.dmin&&it.d<=st.dmax&&(st.mcq||!(it.k==='m'||it.mcq));
  const om=st.old??1;   // old-specification questions: 1 fill gaps, 2 mix, 0 leave out, 3 only
  const realPool=D.filter(it=>it.k==='past'&&ok(it)&&(om===0?!it.o:om===3?!!it.o:true)), genPool=D.filter(it=>it.k!=='past'&&ok(it));
  const sum=a=>a.reduce((s,x)=>s+x.mk,0);
  let rt=Math.round(N*st.mix/100), gt=N-rt;
  if(rt>sum(realPool)){gt+=rt-sum(realPool);rt=sum(realPool)}
  if(gt>sum(genPool)){rt=Math.min(sum(realPool),rt+gt-sum(genPool));gt=sum(genPool)}
  let real, gen=pick(genPool,gt,T,r,0.15);
  if(om===1){real=pick(realPool.filter(it=>!it.o),rt,T,r,0.15);const got=sum(real);
    if(got<rt)real=real.concat(pick(realPool.filter(it=>it.o),rt-got,T,r,0.15))}
  else real=pick(realPool,rt,T,r,0.15);
  // keep parts of the same real question together, in paper order; MCQs first in each section
  const realKey=it=>[(it.mcq?0:1),code(it.t.find(x=>T.has(x))),it.sr,String(it.q).padStart(2,'0'),it.pt].join('|');
  real.sort((a,b)=>realKey(a)<realKey(b)?-1:1);
  const genKey=it=>[(it.k==='m'?0:1),code(it.t.find(x=>T.has(x))),it.id].join('|');
  gen.sort((a,b)=>genKey(a)<genKey(b)?-1:1);
  render(real,gen,N,seed);
  const got=sum(real)+sum(gen);
  $('#bp-msg').textContent=got<N?`Only ${got} marks could be made from these topics and settings (asked for ${N}). Add topics, widen the difficulty range or allow multiple choice.`:'';
  location.hash=new URLSearchParams({t:[...T].join(','),m:N,r:st.mix,q:st.mcq?1:0,o:st.old??1,d:st.dmin+'-'+st.dmax,s:seed}).toString();
}
function itemHtml(it,n){
  const mark=it.k==='m'?'':`<div class="markin">Marks awarded <input type="number" min="0" max="${it.mk}" data-q="${it.id}"> / ${it.mk}</div>`;
  return `<div class="bp-q"><span class="bp-num">${String(n).padStart(2,'0')}</span>${it.h}${mark}</div>`;
}
let timer=null,left=0;
function render(real,gen,N,seed){
  const tot=real.reduce((s,x)=>s+x.mk,0)+gen.reduce((s,x)=>s+x.mk,0);
  const T=chosen().map(t=>window.TOPIC_CODES[t]).sort().join(', ');
  let n=1,h='';
  if(real.length){h+=`<div class="bp-sec">Section A · Real OCR questions<small>${real.reduce((s,x)=>s+x.mk,0)} marks · from OCR papers June 2017 – June 2025</small></div>`;real.forEach(it=>h+=itemHtml(it,n++))}
  if(gen.length){h+=`<div class="bp-sec">Section ${real.length?'B':'A'} · Practice questions<small>${gen.reduce((s,x)=>s+x.mk,0)} marks · written for this site</small></div>`;gen.forEach(it=>h+=itemHtml(it,n++))}
  const mins=Math.round(tot*1.35);
  $('#bp-paper').innerHTML=`<div class="timer"><span class="clock" id="bp-clock"></span><span><button class="btn sm" id="bp-go">Start</button> <button class="btn ghost sm" id="bp-reset">Reset</button></span>
    <span class="score" id="bp-score"></span><span><button class="btn ghost sm" id="bp-reveal">Reveal multiple-choice answers</button> <button class="btn ghost sm" id="bp-print">Print</button>
    <button class="btn ghost sm" id="bp-printms">Print with mark schemes</button> <button class="btn ghost sm" id="bp-link">Copy link</button></span></div>
    <div class="bp-dl"><button class="btn" id="bp-pdf">Download paper PDF</button> <button class="btn ghost" id="bp-mspdf">Download mark scheme PDF</button>
    <span class="small muted" id="bp-pdfmsg">Exam layout: questions numbered 01, 02 … with real OCR questions shown exactly as printed (original numbers removed).</span></div>
    <h2 class="sec" style="margin-top:18px">Your paper · ${tot} marks · ${mins} minutes</h2><p class="muted small">Topics: ${T}. Set ${seed}. Answer in the time, then open each mark scheme and enter your marks.</p>
    <div class="exam" data-id="bp" data-total="${tot}" data-secs="${mins*60}">${h}</div><p class="sechead">END OF PAPER</p>`;
  $$('#bp-paper img[data-src]').forEach(im=>{if(!im.closest('.msimg'))im.src=im.dataset.src});
  window.bindQ($('#bp-paper'));
  window.__bp={real,gen,seed,topics:chosen().map(t=>window.TOPIC_CODES[t]+' '+(window.TOPIC_NAMES[t]||'')).sort()};
  $('#bp-pdf').onclick=()=>download('paper');$('#bp-mspdf').onclick=()=>download('ms');
  // timer
  clearInterval(timer);left=mins*60;const clk=$('#bp-clock');
  const draw=()=>{clk.textContent=`${Math.floor(left/3600)}:${String(Math.floor(left%3600/60)).padStart(2,'0')}:${String(left%60).padStart(2,'0')}`;clk.style.color=left<300?'var(--bad)':''};draw();
  $('#bp-go').onclick=()=>{if(timer){clearInterval(timer);timer=null;$('#bp-go').textContent='Start'}else{timer=setInterval(()=>{left=Math.max(0,left-1);draw();if(!left){clearInterval(timer);timer=null;alert('Time is up.')}},1000);$('#bp-go').textContent='Pause'}};
  $('#bp-reset').onclick=()=>{clearInterval(timer);timer=null;left=mins*60;$('#bp-go').textContent='Start';draw()};
  $('#bp-reveal').onclick=()=>{$$('#bp-paper .mcq').forEach(m=>{m.classList.add('done');m.querySelector(`.opt[data-l="${m.dataset.ans}"]`).classList.add('right');if(m.dataset.chosen&&m.dataset.chosen!==m.dataset.ans)m.querySelector(`.opt[data-l="${m.dataset.chosen}"]`).classList.add('wrong')});
    $$('#bp-paper .past[data-ty~="mcq"] details.ms').forEach(d=>d.open=true);score()};
  $('#bp-print').onclick=()=>{document.body.classList.remove('print-ms');window.print()};
  $('#bp-printms').onclick=()=>{document.body.classList.add('print-ms');$$('#bp-paper details.ms').forEach(d=>d.open=true);$$('#bp-paper .msimg img').forEach(im=>{if(!im.src)im.src=im.dataset.src});setTimeout(()=>window.print(),400)};
  $('#bp-link').onclick=()=>{navigator.clipboard&&navigator.clipboard.writeText(location.href);$('#bp-link').textContent='Link copied'};
  $$('#bp-paper .markin input').forEach(i=>i.addEventListener('input',()=>{if(+i.value>+i.max)i.value=i.max;score()}));
  $$('#bp-paper .mcq .opt').forEach(o=>o.addEventListener('click',()=>setTimeout(score,0)));
  score();$('#bp-paper').scrollIntoView({behavior:'smooth'});
}
async function download(kind){
  const msg=$('#bp-pdfmsg'), btns=[$('#bp-pdf'),$('#bp-mspdf')];
  if(!window.jspdf||!window.BP_PDF){msg.textContent='The PDF maker could not load (it needs an internet connection the first time). Try again when online.';return}
  const B=window.__bp, total=B.real.length+B.gen.length;
  btns.forEach(b=>b.disabled=true);
  try{
    const P=Object.assign({},B,{progress:i=>msg.textContent=`Making ${kind==='paper'?'paper':'mark scheme'} PDF … ${i} / ${total}`});
    const doc=kind==='paper'?await window.BP_PDF.paperPDF(P):await window.BP_PDF.msPDF(P);
    const name=`H432-practice-paper-${B.seed}${kind==='paper'?'':'-mark-scheme'}.pdf`;
    window.__bpLast={kind,doc};
    doc.save(name);msg.textContent=`Saved ${name} (${doc.getNumberOfPages()} pages).`;
  }catch(e){
    msg.textContent=location.protocol==='file:'?'Browsers block PDF-making on pages opened straight from a file. Open the site with "Open site.bat" (in the project folder) and try again.':'Could not make the PDF: '+e.message;
  }finally{btns.forEach(b=>b.disabled=false)}
}
function score(){const ex=$('#bp-paper .exam');if(!ex)return;let s=0;
  $$('#bp-paper .mcq').forEach(m=>{if(m.dataset.chosen&&m.dataset.chosen===m.dataset.ans)s++});
  $$('#bp-paper .markin input').forEach(i=>s+=(+i.value||0));
  $('#bp-score').textContent=`Score: ${s} / ${ex.dataset.total}`}
$('#bp-go-gen').onclick=()=>generate(Math.floor(Math.random()*1e6)+1);
// restore from a shared link
const h=new URLSearchParams(location.hash.slice(1));
if(h.get('t')){const T=new Set(h.get('t').split(','));$$('#bp-topics input.tp').forEach(i=>i.checked=T.has(i.value));
  if(h.get('m'))$('#bp-marks').value=h.get('m');if(h.get('r')){st.mix=+h.get('r');$('#bp-mix').value=st.mix}
  if(h.get('q')){st.mcq=h.get('q')==='1';$('#bp-mcq').checked=st.mcq}
  if(h.get('o')){st.old=+h.get('o');$('#bp-old').value=h.get('o')}
  if(h.get('d')){[st.dmin,st.dmax]=h.get('d').split('-').map(Number);$('#bp-dmin').value=st.dmin;$('#bp-dmax').value=st.dmax}
  refresh();generate(+h.get('s')||1)} else refresh();
})();
"""


def page_body(esc, diff, DL):
    import json, os
    src = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "official-papers")
    datas = sorted(n for n in os.listdir(src) if n.startswith("OCR-H432-DATA"))
    DATA_SHEET = "OCR-H432-DATA-NOV21.pdf" if "OCR-H432-DATA-NOV21.pdf" in datas else (datas[-1] if datas else "")
    codes = {t["slug"]: t["code"] for t in TOPICS}
    mods = []
    for m in MODULES:
        ts = "".join(f'<label class="t"><input type="checkbox" class="tp" value="{t["slug"]}" data-mod="{m["n"]}"><span class="c">{t["code"]}</span>'
                     f'<span>{esc(t["name"])}</span><span class="av" title="marks available: real OCR / practice"></span></label>'
                     for t in TOPICS if t["module"] == m["n"])
        mods.append(f'<div class="bp-mod mod-{m["n"]}"><label><input type="checkbox" class="md"> Module {m["n"]}: {esc(m["short"])}</label>{ts}</div>')
    dsel = lambda idn, v: f'<select id="{idn}">' + "".join(f'<option value="{d}"{" selected" if d == v else ""}>{d} – {DL[d]}</option>' for d in range(1, 6)) + "</select>"
    body = f"""<style>{CSS}</style>
<div id="bp-setup">
<h2 class="sec">1 · Choose topics</h2>
<p class="small muted">Tick whole modules or single spec sections. Numbers on the right are the marks available (real OCR / practice).
Quick picks: <button class="btn ghost sm" data-paper="1,2,3,5">Paper 1 content</button> <button class="btn ghost sm" data-paper="1,2,4,6">Paper 2 content</button>
<button class="btn ghost sm" id="bp-all">Everything</button> <button class="btn ghost sm" id="bp-none">Clear</button></p>
<div class="bp-grid" id="bp-topics">{''.join(mods)}</div>
<h2 class="sec">2 · Set up the paper</h2>
<div class="bp-opts">
 <div class="card"><b>Total marks</b><input type="number" id="bp-marks" value="70" min="5" max="200"> marks
   <div class="chips" id="bp-markchips">{''.join(f'<button data-m="{m}" class="{"on" if m == 70 else ""}">{m}</button>' for m in (20, 30, 50, 70, 100))}</div></div>
 <div class="card"><b>Real OCR v practice questions</b><input type="range" id="bp-mix" min="0" max="100" step="10" value="50"><div class="small" id="bp-mixlab"></div>
   <div class="chips" id="bp-mixchips"><button data-v="100">OCR only</button><button data-v="50">Half and half</button><button data-v="0">Practice only</button></div></div>
 <div class="card"><b>Difficulty</b>from {dsel("bp-dmin", 1)}<br>to {dsel("bp-dmax", 5)}</div>
 <div class="card"><b>Options</b><label><input type="checkbox" id="bp-mcq" checked> include multiple choice</label><label style="display:block;margin-top:6px">Old-specification questions <select id="bp-old"><option value="1">Current papers first, old ones fill the gaps</option><option value="2">Mix old and current papers freely</option><option value="0">Leave old-specification questions out</option><option value="3">Old-specification questions only</option></select></label><div class="small muted" style="margin-top:6px">Time: <span id="bp-time"></span></div></div>
</div>
<div class="bp-sum"><button class="btn" id="bp-go-gen">Generate paper</button><span class="small muted" id="bp-avail"></span><span class="bp-msg" id="bp-msg"></span></div>
<p class="small muted">Press Generate again for a different paper on the same settings. The link in your address bar recreates exactly this paper.</p>
<p class="small muted">Real OCR questions are cut into lettered parts. A part after (a) comes with the question up to that point shaded above it, so anything set up earlier
(a compound, a method, a table, an earlier result) is there to read; answer only the part itself. For every question you need the
<a href="official/{DATA_SHEET}" target="_blank">Data Sheet for Chemistry A</a> (periodic table, constants, IR and NMR data), as in the exam.</p>
</div>
<div id="bp-paper"></div>
<script>window.TOPIC_CODES={json.dumps(codes)};window.TOPIC_NAMES={json.dumps({t["slug"]: t["name"].split(" (")[0] for t in TOPICS})};</script>
<script>{builder_pdf.JS}</script>
<script>{JS}</script>"""
    return body
