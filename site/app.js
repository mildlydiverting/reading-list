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
 check:'<path d="M20 6 9 17l-5-5"/>',
 x:'<path d="M18 6 6 18"/><path d="m6 6 12 12"/>'
};
const icon=k=>`<svg class="i" viewBox="0 0 24 24" aria-hidden="true">${P[k]||P.website}</svg>`;
const CATS=['Read','Watch & listen','People','Resources'];
const STEP=40;
let data=[],venues=[],byId={},cat='',shown=STEP;
// Topics: a topic also matches the topics inside it (its narrower topics).
let topics=[],topicById={},kids={};
const FACETS=[['subject','Subjects'],['lens','Lens'],['form','Form'],['use','Use']];
const TOP=12;   // subjects shown before "Show all"
let allSubjects=false;
const under=id=>{const s=new Set([id]);for(const k of kids[id]||[])for(const x of under(k))s.add(x);return s};
// Filter state. Any ticked Type or Source will do; every chosen topic must match.
const F={types:new Set(),srcs:new Set(),topics:new Set(),detail:false};
const nFilters=()=>F.types.size+F.srcs.size+F.topics.size+(F.detail?1:0);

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

// Label for a work's own link: a friendly name for well-known sites, otherwise the domain.
const SITES={'wikipedia.org':'Wikipedia','youtube.com':'YouTube','youtu.be':'YouTube','vimeo.com':'Vimeo','bbc.co.uk':'BBC','podcasts.apple.com':'Apple Podcasts','apps.apple.com':'App Store','archive.org':'Internet Archive','instagram.com':'Instagram','criterionchannel.com':'Criterion Channel','jstor.org':'JSTOR','tate.org.uk':'Tate','moma.org':'MoMA','art21.org':'Art21'};
const siteName=u=>{
  let h;
  try{h=new URL(u).hostname.replace(/^www\./,'')}catch{return 'Website'}
  const k=Object.keys(SITES).find(d=>h===d||h.endsWith('.'+d));
  return k?SITES[k]:h;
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
  const links=[[w.bookshop,'Bookshop.org*'],[w.amazon,'Amazon UK*'],[w.ol,'Open Library'],[doi,'DOI'],[w.wikipedia,'Wikipedia'],[w.url,w.url&&siteName(w.url)]].filter((l,i,a)=>l[0]&&a.findIndex(x=>x[0]===l[0])===i);
  if(links.length) body+=`<div class="btns">${links.map(([h,t])=>`<a class="btn" href="${esc(h)}" target="_blank" rel="noopener">${esc(t)} ${icon('out')}<span class="sr-only"> (opens in a new tab)</span></a>`).join('')}</div>`;
  const tbtn=w.tids.filter(i=>topicById[i]).map(i=>`<button type="button" class="tag" data-topic="${esc(i)}" aria-pressed="${F.topics.has(i)}" title="Filter the list by ${esc(topicById[i].label)}">${esc(topicById[i].label)}</button>`);
  const tags=[...new Set([...(w.lcsh||[]).map(x=>x.replace(/ -- /g,' – ')),...(w.bisac||[])])];
  if(tbtn.length||tags.length) body+=`<details class="subjects"><summary><h3>Subjects</h3><span class="more">See all ${icon('down')}</span></summary><div class="tags">${tbtn.join('')}${tags.map(x=>`<span class="tag">${esc(x)}</span>`).join('')}</div></details>`;
  const recs=w.recs.map(r=>`<li>${esc(r.ctx||'Listed.')}<br><span class="who">${r.who?esc(person(r.who,r.platform))+(r.also.length?` (also ${esc(r.also.map(n=>person(n,r.platform)).join(', '))})`:'')+' in ':''}<a href="${esc(r.url)}">${esc(r.thread)}</a>${r.section?`, under “${esc(r.section)}”`:''}, ${esc((r.date||'').slice(0,4))}${r.scored?'':' (not scored)'}</span></li>`).join('');
  if(recs) body+=`<details class="recs"><summary>${summary(w)}</summary><ul>${recs}</ul></details>`;
  const pic=w.img?`<img src="${esc(w.img)}" alt="${w.kind==='book'?'Cover of ':''}${esc(w.title)}" loading="lazy" width="96">`
    :`<div class="ph${['book','article','series'].includes(w.kind)?'':' sq'}" title="${esc(w.type)}">${icon(w.kind)}</div>`;
  return `<li class="item" id="${esc(w.id)}"><div class="side">${pic}${w.score||w.recs.some(r=>r.scored)?`<div class="score"><span class="eyebrow">Score</span><b>${w.score}</b></div>`:'<div class="score none"><span class="eyebrow">Not scored</span><b>–</b></div>'}</div><div class="body"><h2>${esc(w.title)}</h2><p class="meta">${who?`<b>${who}</b>`:''}${w.cit?`<span class="cit"><span class="cit-text">${ital(w.cit)}</span> <button type="button" class="copy" data-copy="${esc(w.id)}" aria-label="Copy citation" title="Copy citation">${icon('copy')}</button></span>`:''}</p>${body}</div></li>`;
};

const focusId=()=>{const h=decodeURIComponent(location.hash.slice(1));return byId[h]?h:''};

// Search text and query are folded alike: no capitals, accents or curly apostrophes.
const LETTERS={'ø':'o','æ':'ae','œ':'oe','ł':'l','ß':'ss','’':"'",'‘':"'"};
const fold=s=>s.toLowerCase().normalize('NFD').replace(/\p{M}/gu,'').replace(/[øæœłß’‘]/g,c=>LETTERS[c]);
const searchTerms=()=>fold($('q').value).split(/\s+/).filter(Boolean);

// Does a work pass the current tab, search and filters? `skip` leaves one filter out,
// so that filter's own options can show how many entries each would give.
const passes=(w,skip,ts,tm)=>(!cat||w.cat===cat)
  &&(skip==='types'||!F.types.size||F.types.has(w.type))
  &&(skip==='srcs'||!F.srcs.size||w.venues.some(v=>F.srcs.has(v)))
  &&(!F.detail||w.desc)
  &&ts.every(s=>w.tids.some(i=>s.has(i)))
  &&tm.every(x=>w._s.includes(x));

const chip=(kind,val,label,n,title)=>`<button type="button" class="chip" data-kind="${kind}" data-val="${esc(val)}" aria-pressed="${F[kind].has(val)}"${title?` title="${esc(title)}"`:''}>${esc(label)}<span class="n">${n}</span></button>`;
const NONE='<span class="none">None for this selection</span>';

const renderPanel=rows=>{
  const ts=[...F.topics].map(under), tm=searchTerms();
  const tally=(skip,keys)=>{const c={};for(const w of data) if(passes(w,skip,ts,tm)) for(const k of keys(w)) c[k]=(c[k]||0)+1;return c};
  const tc=tally('types',w=>[w.type]);
  const types=[...new Set(data.filter(w=>!cat||w.cat===cat).map(w=>w.type))].sort();
  $('fType').innerHTML=types.filter(t=>tc[t]||F.types.has(t)).map(t=>chip('types',t,t,tc[t]||0)).join('')||NONE;
  const vc=tally('srcs',w=>w.venues);
  $('fSrc').innerHTML=venues.filter(v=>vc[v.id]||F.srcs.has(v.id)).map(v=>chip('srcs',v.id,v.name,vc[v.id]||0)).join('')||NONE;
  // Topic counts are within the current results, so each shows how far it would narrow them.
  const count=id=>{const s=under(id);let n=0;for(const w of rows) if(w.tids.some(i=>s.has(i))) n++;return n};
  $('fTopics').innerHTML=FACETS.map(([f,name])=>{
    let list=topics.filter(x=>x.facet===f).map(x=>({x,n:count(x.id)})).filter(o=>o.n||F.topics.has(o.x.id));
    let more='';
    if(f==='subject'&&list.length>TOP){
      const total=list.length;
      if(!allSubjects){const top=list.slice().sort((a,b)=>b.n-a.n).slice(0,TOP);list=list.filter(o=>top.includes(o)||F.topics.has(o.x.id)).sort((a,b)=>b.n-a.n)}
      more=`<button type="button" class="linkbtn" data-act="subjects" aria-expanded="${allSubjects}">${allSubjects?'Show fewer':'Show all '+total} ${icon('down')}</button>`;
    }
    const title=x=>kids[x.id]?'Includes '+listNames(kids[x.id].map(k=>topicById[k].label)):'';
    const chips=list.map(({x,n})=>chip('topics',x.id,x.label,n,title(x))).join('');
    return `<div class="facet"><h4>${name}</h4><div class="chips">${chips||NONE}${more}</div></div>`;
  }).join('');
};

const renderActive=()=>{
  const vname=id=>venues.find(v=>v.id===id)?.name||id;
  const pills=[...[...F.types].map(v=>['types',v,v]),...[...F.srcs].map(v=>['srcs',v,vname(v)]),
    ...(F.detail?[['detail','','Full details only']]:[]),...[...F.topics].map(v=>['topics',v,topicById[v]?.label||v])];
  const any=pills.length||$('q').value.trim();
  $('active').hidden=!any;
  $('active').innerHTML=any?pills.map(([k,v,l])=>`<button type="button" class="pill" data-kind="${k}" data-val="${esc(v)}" aria-label="Remove filter: ${esc(l)}">${esc(l)} ${icon('x')}</button>`).join('')+'<button type="button" class="clear" data-act="clear">Clear all</button>':'';
  const n=nFilters();
  $('badge').hidden=!n; $('badge').textContent=n;
  $('fbtn').setAttribute('aria-label',n?`Filters, ${plural(n,'filter')} on`:'Filters');
};

// Keep chosen topics in the address, so a filtered view can be shared: ?topic=queer,criticism
const syncURL=()=>{
  const u=new URL(location.href);
  u.searchParams.delete('topic');
  const rest=u.searchParams.toString(), tp=F.topics.size?'topic='+[...F.topics].map(encodeURIComponent).join(','):'';
  const qs=[rest,tp].filter(Boolean).join('&');
  history.replaceState(null,'',u.pathname+(qs?'?'+qs:'')+u.hash);
};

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
    const ts=[...F.topics].map(under), tm=searchTerms();
    rows=data.filter(w=>passes(w,'',ts,tm));
  }
  $('count').textContent=f?'':`${plural(rows.length,'entry','entries')}${cat?' in '+cat:''} of ${data.length}`;
  $('empty').hidden=rows.length>0;
  const vis=f?rows:rows.slice(0,shown);
  $('list').innerHTML=vis.map(card).join('');
  const left=rows.length-vis.length;
  $('more').hidden=left<=0;
  if(left>0) $('moreBtn').textContent=`Show ${Math.min(STEP,left)} more of ${left}`;
  renderActive();
  if(!$('panel').hidden) renderPanel(f?data.filter(w=>passes(w,'',[...F.topics].map(under),searchTerms())):rows);
  syncURL();
};

const setCat=c=>{
  cat=c;shown=STEP;
  for(const b of $('cats').children) b.setAttribute('aria-pressed',b.dataset.c===c);
  // Drop chosen types that this tab doesn't have.
  const types=new Set(data.filter(w=>!c||w.cat===c).map(w=>w.type));
  for(const t of [...F.types]) if(!types.has(t)) F.types.delete(t);
  render();
};

const clearAll=()=>{
  F.types.clear();F.srcs.clear();F.topics.clear();F.detail=false;
  $('detail').checked=false;$('q').value='';shown=STEP;render();
};
const toggle=(kind,val)=>{
  if(kind==='detail'){F.detail=!F.detail;$('detail').checked=F.detail}
  else F[kind].has(val)?F[kind].delete(val):F[kind].add(val);
  shown=STEP;render();
};

fetch('data.json').then(r=>r.json()).then(j=>{
  venues=j.venues||[];
  topics=j.topics||[];
  for(const x of topics){topicById[x.id]=x;if(x.broader)(kids[x.broader]=kids[x.broader]||[]).push(x.id)}
  topics.sort((a,b)=>a.label.localeCompare(b.label));
  data=(j.works||j).map(w=>({...w,tids:w.tids||[],series:w.series||[],members:w.members||[],venues:w.venues||[],_s:fold([w.title,w.creator,w.type,...(w.bisac||[]),...(w.lcsh||[]),...(w.topics||[]),w.desc,w.why,...(w.series||[]).map(s=>s.title),...w.recs.flatMap(r=>[r.ctx,r.who,...r.also,r.thread])].join(' '))}));
  for(const w of data) byId[w.id]=w;
  // Fill the counts marked data-count in the page's own text.
  const counts={lists:new Set(data.flatMap(w=>w.recs.map(r=>r.url))).size, sources:venues.length, entries:data.length};
  document.querySelectorAll('[data-count]').forEach(el=>{if(el.dataset.count in counts) el.textContent=counts[el.dataset.count]});
  const n=c=>data.filter(w=>!c||w.cat===c).length;
  $('cats').innerHTML=['',...CATS].map(c=>`<button type="button" data-c="${esc(c)}" aria-pressed="false">${esc(c||'All')}<span>${n(c)}</span></button>`).join('');
  // Topics from the address: ?topic=queer or ?topic=queer,criticism
  for(const id of (new URLSearchParams(location.search).get('topic')||'').split(',')) if(topicById[id]) F.topics.add(id);
  setCat('');
  if(focusId()) $(focusId())?.scrollIntoView();
}).catch(()=>{$('count').textContent='The list could not be loaded.'});

$('cats').addEventListener('click',e=>{const b=e.target.closest('button');if(b){if(focusId())history.replaceState(null,'',location.pathname+location.search);setCat(b.dataset.c)}});
$('q').addEventListener('input',()=>{shown=STEP;render()});
$('detail').addEventListener('change',()=>{F.detail=$('detail').checked;shown=STEP;render()});
$('fbtn').addEventListener('click',()=>{
  const open=$('panel').hidden;
  $('panel').hidden=!open; $('fbtn').setAttribute('aria-expanded',open);
  render();
});
// Options in the panel, and the pills above the results.
for(const box of [$('panel'),$('active')]) box.addEventListener('click',e=>{
  const b=e.target.closest('button'); if(!b) return;
  if(b.dataset.act==='clear') return clearAll();
  if(b.dataset.act==='subjects'){allSubjects=!allSubjects;return render()}
  if(b.dataset.kind) toggle(b.dataset.kind,b.dataset.val);
});
$('moreBtn').addEventListener('click',()=>{shown+=STEP;render()});
// Copy a citation: plain text, and HTML with the italics, so it pastes well into documents.
$('list').addEventListener('click',async e=>{
  // A topic tag adds that topic to the filters (or takes it off again).
  const tb=e.target.closest('button[data-topic]');
  if(tb){
    const id=tb.dataset.topic;
    F.topics.has(id)?F.topics.delete(id):F.topics.add(id);
    if(focusId()) history.replaceState(null,'',location.pathname+location.search);
    shown=STEP;render();
    document.querySelector('.controls').scrollIntoView({block:'start'});
    return;
  }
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
