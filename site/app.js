// Behaviour for the reading list page. Reads data.json, written by scripts/build.py.
{
const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const ital=s=>esc(s).replace(/\*(.+?)\*/g,'<em>$1</em>');
const plural=(n,w,p)=>`${n} ${n===1?w:(p||w+'s')}`;
const $=id=>document.getElementById(id);
// Lucide icons (lucide.dev), inline on currentColor
const P={
 book:'<path d="M4 19.5v-15A2.5 2.5 0 0 1 6.5 2H19a1 1 0 0 1 1 1v18a1 1 0 0 1-1 1H6.5a1 1 0 0 1 0-5H20"/>',
 article:'<path d="M15 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7Z"/><path d="M14 2v4a2 2 0 0 0 2 2h4"/><path d="M16 13H8"/><path d="M16 17H8"/><path d="M10 9H8"/>',
 series:'<path d="m16 6 4 14"/><path d="M12 6v14"/><path d="M8 8v12"/><path d="M4 4v16"/>',
 film:'<rect width="18" height="18" x="3" y="3" rx="2"/><path d="M7 3v18"/><path d="M3 7.5h4"/><path d="M3 12h18"/><path d="M3 16.5h4"/><path d="M17 3v18"/><path d="M17 7.5h4"/><path d="M17 16.5h4"/>',
 podcast:'<path d="M12 19v3"/><path d="M19 10v2a7 7 0 0 1-14 0v-2"/><rect x="9" y="2" width="6" height="13" rx="3"/>',
 movement:'<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/>',
 artist:'<circle cx="12" cy="8" r="5"/><path d="M20 21a8 8 0 0 0-16 0"/>',
 writer:'<path d="M12 20h9"/><path d="M16.376 3.622a1 1 0 0 1 3.002 3.002L7.368 18.635a2 2 0 0 1-.855.506l-2.872.838a.5.5 0 0 1-.62-.62l.838-2.872a2 2 0 0 1 .506-.854z"/>',
 website:'<circle cx="12" cy="12" r="10"/><path d="M12 2a14.5 14.5 0 0 0 0 20 14.5 14.5 0 0 0 0-20"/><path d="M2 12h20"/>',
 organisation:'<path d="M3 22h18"/><path d="M6 18v-7"/><path d="M10 18v-7"/><path d="M14 18v-7"/><path d="M18 18v-7"/><path d="M12 2 20 7H4z"/>',
 out:'<path d="M7 7h10v10"/><path d="M7 17 17 7"/>',
 down:'<path d="m6 9 6 6 6-6"/>',
 copy:'<rect width="14" height="14" x="8" y="8" rx="2" ry="2"/><path d="M4 16c-1.1 0-2-.9-2-2V4c0-1.1.9-2 2-2h10c1.1 0 2 .9 2 2"/>',
 check:'<path d="M20 6 9 17l-5-5"/>'
};
const icon=k=>`<svg class="i" viewBox="0 0 24 24" aria-hidden="true">${P[k]||P.website}</svg>`;
const CATS=['Read','Watch & listen','People','Resources'];
const STEP=40;
let data=[],venues=[],byId={},cat='',shown=STEP;

const person=(n,pf='')=>n==='OP (in question)'?'the person asking':n==='[deleted]'?'a deleted account':pf==='reddit'?'u/'+n:pf==='instagram'?'@'+n:n;
const people=w=>[...new Set(w.recs.flatMap(r=>(r.who?[r.who,...r.also]:[r.thread]).map(n=>r.who?person(n,r.platform):n)))];
const listNames=a=>a.length<2?a.join(''):a.slice(0,-1).join(', ')+' and '+a[a.length-1];
const summary=w=>{
  const ps=people(w);
  const named=ps.length>3?[...ps.slice(0,3),plural(ps.length-3,'other')]:ps;
  const tally=[plural(w.lists,'list'),plural(w.mentions,'mention'),w.agree?plural(w.agree,'agreement'):''].filter(Boolean).join(', ');
  const by=w.recs.some(r=>r.who)?'by':'in';
  return `<span>Appears in ${tally}; ${by} <b>${esc(listNames(named))}</b></span><span class="more">${w.recs.length===1?'See mention':'See all'} ${icon('down')}</span>`;
};

const card=w=>{
  const life=w.born?(w.died?`${w.born}–${w.died}`:`born ${w.born}`):'';
  const who=[w.creator,w.year,w.nationality,life,w.type].filter(Boolean).map(esc).join(' · ');
  let body='';
  if(w.series.length) body+=`<p class="part">Part of ${w.series.map(s=>`<a href="#${esc(s.id)}">${esc(s.title)}</a>`).join(', ')}</p>`;
  if(w.desc) body+=`<p>${ital(w.desc)}</p>`;
  if(w.why) body+=`<p>${ital(w.why)}</p>`;
  if(w.members.length) body+=`<p class="part">On this list from the series:</p><ul class="members">${w.members.map(m=>`<li><a href="#${esc(m.id)}">${esc(m.title)}</a></li>`).join('')}</ul>`;
  const doi=w.doi&&(w.doi.startsWith('http')?w.doi:'https://doi.org/'+w.doi);
  const links=[[w.bookshop,'Bookshop.org*'],[w.amazon,'Amazon UK*'],[w.ol,'Open Library'],[doi,'DOI'],[w.wikipedia,'Wikipedia'],[w.url,'Website']].filter(l=>l[0]);
  if(links.length) body+=`<div class="btns">${links.map(([h,t])=>`<a class="btn" href="${esc(h)}" target="_blank" rel="noopener">${esc(t)} ${icon('out')}<span class="sr-only"> (opens in a new tab)</span></a>`).join('')}</div>`;
  const tags=[...new Set([...(w.topics||[]),...(w.lcsh||[]).map(x=>x.replace(/ -- /g,' – ')),...(w.bisac||[])])];
  if(tags.length) body+=`<div class="subjects"><h3>Subjects</h3><div class="tags">${tags.map(x=>`<span class="tag">${esc(x)}</span>`).join('')}</div></div>`;
  const recs=w.recs.map(r=>`<li>${esc(r.ctx||'Listed.')}<br><span class="who">${r.who?esc(person(r.who,r.platform))+(r.also.length?` (also ${esc(r.also.map(n=>person(n,r.platform)).join(', '))})`:'')+' in ':''}<a href="${esc(r.url)}">${esc(r.thread)}</a>${r.section?`, under “${esc(r.section)}”`:''}, ${esc((r.date||'').slice(0,4))}${r.scored?'':' (not scored)'}</span></li>`).join('');
  if(recs) body+=`<details class="recs"><summary>${summary(w)}</summary><ul>${recs}</ul></details>`;
  const pic=w.img?`<img src="${esc(w.img)}" alt="${w.kind==='book'?'Cover of ':''}${esc(w.title)}" loading="lazy" width="96">`
    :`<div class="ph${['book','article','series'].includes(w.kind)?'':' sq'}" title="${esc(w.type)}">${icon(w.kind)}</div>`;
  return `<li class="item" id="${esc(w.id)}"><div class="side">${pic}${w.score||w.recs.some(r=>r.scored)?`<div class="score"><span class="eyebrow">Score</span><b>${w.score}</b></div>`:'<div class="score none"><span class="eyebrow">Not scored</span><b>–</b></div>'}</div><div class="body"><h2>${esc(w.title)}</h2><p class="meta">${who?`<b>${who}</b>`:''}${w.cit?`<span class="cit"><span class="cit-text">${ital(w.cit)}</span> <button type="button" class="copy" data-copy="${esc(w.id)}" aria-label="Copy citation" title="Copy citation">${icon('copy')}</button></span>`:''}</p>${body}</div></li>`;
};

const focusId=()=>{const h=decodeURIComponent(location.hash.slice(1));return byId[h]?h:''};

const render=()=>{
  const f=focusId();
  let rows;
  if(f){
    const w=byId[f];
    const ids=[f,...w.members.map(m=>m.id),...w.series.map(s=>s.id)];
    rows=ids.map(i=>byId[i]).filter(Boolean);
    $('focus').hidden=false;
    $('focus').innerHTML=`<span>Showing <b>${esc(w.title)}</b>${rows.length>1?' and related entries':''}.</span><button type="button" id="all">Show the whole list</button>`;
    $('all').onclick=()=>{history.replaceState(null,'',location.pathname+location.search);render()};
  }else{
    $('focus').hidden=true;
    $('focus').innerHTML='';
    const terms=fold($('q').value).split(/\s+/).filter(Boolean), t=$('type').value, d=$('detail').checked, src=$('src').value;
    rows=data.filter(w=>(!cat||w.cat===cat)&&(!t||w.type===t)&&(!src||w.venues.includes(src))&&(!d||w.desc)&&terms.every(x=>w._s.includes(x)));
  }
  $('count').textContent=f?'':`${plural(rows.length,'entry','entries')}${cat?' in '+cat:''} of ${data.length}`;
  $('empty').hidden=rows.length>0;
  const vis=f?rows:rows.slice(0,shown);
  $('list').innerHTML=vis.map(card).join('');
  const left=rows.length-vis.length;
  $('more').hidden=left<=0;
  if(left>0) $('moreBtn').textContent=`Show ${Math.min(STEP,left)} more of ${left}`;
};

// Search text and query are folded alike: no capitals, accents or curly apostrophes.
const LETTERS={'ø':'o','æ':'ae','œ':'oe','ł':'l','ß':'ss','’':"'",'‘':"'"};
const fold=s=>s.toLowerCase().normalize('NFD').replace(/\p{M}/gu,'').replace(/[øæœłß’‘]/g,c=>LETTERS[c]);

const setCat=c=>{
  cat=c;shown=STEP;
  for(const b of $('cats').children) b.setAttribute('aria-pressed',b.dataset.c===c);
  const types=[...new Set(data.filter(w=>!c||w.cat===c).map(w=>w.type))].sort();
  const cur=$('type').value;
  $('type').innerHTML='<option value="">All types</option>'+types.map(t=>`<option${t===cur?' selected':''}>${esc(t)}</option>`).join('');
  render();
};

fetch('data.json').then(r=>r.json()).then(j=>{
  venues=j.venues||[];
  data=(j.works||j).map(w=>({...w,series:w.series||[],members:w.members||[],venues:w.venues||[],_s:fold([w.title,w.creator,w.type,...(w.bisac||[]),...(w.lcsh||[]),...(w.topics||[]),w.desc,w.why,...(w.series||[]).map(s=>s.title),...w.recs.flatMap(r=>[r.ctx,r.who,...r.also,r.thread])].join(' '))}));
  for(const w of data) byId[w.id]=w;
  // Fill the counts marked data-count in the page's own text.
  const counts={lists:new Set(data.flatMap(w=>w.recs.map(r=>r.url))).size, sources:venues.length, entries:data.length};
  document.querySelectorAll('[data-count]').forEach(el=>{if(el.dataset.count in counts) el.textContent=counts[el.dataset.count]});
  const cnt=id=>data.filter(w=>w.venues.includes(id)).length;
  $('src').innerHTML='<option value="">All sources</option>'+venues.map(v=>`<option value="${esc(v.id)}">${esc(v.name)} (${cnt(v.id)})</option>`).join('');
  const n=c=>data.filter(w=>!c||w.cat===c).length;
  $('cats').innerHTML=['',...CATS].map(c=>`<button type="button" data-c="${esc(c)}" aria-pressed="false">${esc(c||'All')}<span>${n(c)}</span></button>`).join('');
  setCat('');
  if(focusId()) $(focusId())?.scrollIntoView();
}).catch(()=>{$('count').textContent='The list could not be loaded.'});

$('cats').addEventListener('click',e=>{const b=e.target.closest('button');if(b){if(focusId())history.replaceState(null,'',location.pathname+location.search);setCat(b.dataset.c)}});
$('q').addEventListener('input',()=>{shown=STEP;render()});
$('type').addEventListener('change',()=>{shown=STEP;render()});
$('src').addEventListener('change',()=>{shown=STEP;render()});
$('detail').addEventListener('change',()=>{shown=STEP;render()});
$('moreBtn').addEventListener('click',()=>{shown+=STEP;render()});
// Copy a citation: plain text, and HTML with the italics, so it pastes well into documents.
$('list').addEventListener('click',async e=>{
  const btn=e.target.closest('button.copy'); if(!btn) return;
  const cit=byId[btn.dataset.copy]?.cit||''; if(!cit) return;
  const plain=cit.replace(/\*(.+?)\*/g,'$1'), html=ital(cit);
  try{
    if(window.ClipboardItem) await navigator.clipboard.write([new ClipboardItem({'text/plain':new Blob([plain],{type:'text/plain'}),'text/html':new Blob([html],{type:'text/html'})})]);
    else await navigator.clipboard.writeText(plain);
    btn.innerHTML=icon('check'); btn.setAttribute('aria-label','Citation copied'); btn.classList.add('done');
    setTimeout(()=>{btn.innerHTML=icon('copy');btn.setAttribute('aria-label','Copy citation');btn.classList.remove('done')},2000);
  }catch(err){btn.setAttribute('aria-label','Could not copy');}
});
window.addEventListener('hashchange',()=>{render();const f=focusId();if(f)$(f)?.scrollIntoView()});

// Theme switcher: 'auto' follows the device; light or dark is remembered in this browser.
const showTheme=()=>{
  const cur=document.documentElement.dataset.theme||'auto';
  for(const b of $('theme').children) b.setAttribute('aria-pressed',b.dataset.set===cur);
};
$('theme').addEventListener('click',e=>{
  const b=e.target.closest('button'); if(!b) return;
  const t=b.dataset.set, root=document.documentElement;
  if(t==='auto') delete root.dataset.theme; else root.dataset.theme=t;
  try{t==='auto'?localStorage.removeItem('theme'):localStorage.setItem('theme',t)}catch(e){}
  showTheme();
});
showTheme();
}
