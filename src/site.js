(()=>{'use strict';
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
/* intro: once per session, skippable, never under reduced motion */
const boot=$('.boot');
if(boot){let seen=false;try{seen=sessionStorage.getItem('al_rise')}catch(e){}
 if(RM||seen){boot.remove()}else{try{sessionStorage.setItem('al_rise','1')}catch(e){}
  boot.hidden=false;let done=false;const end=()=>{if(done)return;done=true;boot.classList.add('out');setTimeout(()=>boot.remove(),460);removeEventListener('keydown',end)};
  boot.addEventListener('click',end);addEventListener('keydown',end);setTimeout(end,2100)}}
/* red-tape scroll meter + mobile bar */
const root=document.documentElement,mbar=$('.mbar');
const onScroll=()=>{const h=root.scrollHeight-innerHeight;root.style.setProperty('--sp',h>0?(scrollY/h).toFixed(4):0);if(mbar)mbar.classList.toggle('show',scrollY>420)};
addEventListener('scroll',onScroll,{passive:true});onScroll();
/* mobile menu */
const bg=$('.burger'),mm=$('#mmenu');
if(bg&&mm){const set=o=>{bg.setAttribute('aria-expanded',o);bg.setAttribute('aria-label',o?'Close menu':'Open menu');mm.classList.toggle('open',o);mm.setAttribute('aria-hidden',!o);document.body.style.overflow=o?'hidden':''};
 bg.addEventListener('click',()=>set(bg.getAttribute('aria-expanded')!=='true'));addEventListener('keydown',e=>{if(e.key==='Escape')set(false)});$$('a',mm).forEach(a=>a.addEventListener('click',()=>set(false)))}
/* demo pill */
const demo=$('.demo');if(demo){$('button',demo).addEventListener('click',()=>demo.remove())}
/* reveals */
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('vis');io.unobserve(e.target);if(e.target.classList.contains('stamper'))roll(e.target);if(e.target.classList.contains('tx'))type(e.target)}}),{rootMargin:'0px 0px -8% 0px'});
$$('.rv,.split').forEach(el=>RM?el.classList.add('vis'):io.observe(el));
/* clerk's date-stamp bands roll to the real value */
function roll(st){$$('.band',st).forEach((b,i)=>{const d=+b.dataset.d,r=$('.reel',b);if(RM){r.style.transform=`translateY(-${d}em)`;return}r.style.transitionDelay=(i*120)+'ms';requestAnimationFrame(()=>r.style.transform=`translateY(-${d}em)`)})}
if(RM)$$('.stamper').forEach(roll);
/* typewriter transcripts (full text kept in aria-label, exact restore) */
function type(fig){const p=$('.tw',fig);if(!p||RM||p.dataset.done)return;const full=p.getAttribute('aria-label');p.dataset.done=1;p.style.minHeight=p.offsetHeight+'px';const n=70;let k=0;p.textContent='';
 const t=setInterval(()=>{k++;p.textContent=full.slice(0,Math.ceil(full.length*k/n));if(k>=n){clearInterval(t);p.textContent=full;p.style.minHeight=''}},18)}
/* accessible tabs (docket + binder) */
function tabs(list,onSel){const bt=$$('[role=tab]',list);const sel=(i,focus)=>{bt.forEach((b,j)=>{const on=i===j;b.setAttribute('aria-selected',on);b.tabIndex=on?0:-1;const p=document.getElementById(b.getAttribute('aria-controls'));if(p){p.hidden=!on;if(on)$$('img[loading=lazy]',p).forEach(im=>im.loading='eager')}});if(focus)bt[i].focus();onSel&&onSel(i)};
 bt.forEach((b,i)=>{b.addEventListener('click',()=>sel(i));b.addEventListener('keydown',e=>{let k=null;if(e.key==='ArrowRight')k=(i+1)%bt.length;if(e.key==='ArrowLeft')k=(i-1+bt.length)%bt.length;if(e.key==='Home')k=0;if(e.key==='End')k=bt.length-1;if(k!==null){e.preventDefault();sel(k,true);if(list.scrollBy)bt[k].scrollIntoView({block:'nearest',inline:'nearest'})}})});return sel}
$$('.dk-tabs').forEach(l=>tabs(l));
/* exhibit binder: page-turn, exhibit sticker, RECEIVED stamp, auto-advance */
$$('.binder').forEach(b=>{const pages=$$('.bpage',b),cap=$('.b-cap',b),stk=$('.b-sticker b',b),stamp=$('.b-stamp',b);let cur=0,timer=null,hover=false,vis=false;
 const show=i=>{pages.forEach((p,j)=>{p.classList.toggle('on',i===j)});const p=pages[i];if(!RM){p.classList.remove('in');void p.offsetWidth;p.classList.add('in');stamp.classList.remove('thump');void stamp.offsetWidth;stamp.classList.add('thump')}
  const L=String.fromCharCode(65+i);stk.textContent=L;cap.textContent=`Exhibit ${L} of ${pages.length}`;cur=i};
 const sel=tabs($('.b-tabs',b),show);
 const stop=()=>{if(timer){clearInterval(timer);timer=null}};$('.b-next',b).addEventListener('click',()=>{stop();sel((cur+1)%pages.length)});$('.b-prev',b).addEventListener('click',()=>{stop();sel((cur-1+pages.length)%pages.length)});$$('[role=tab]',b).forEach(t=>t.addEventListener('click',stop));b.addEventListener('pointerdown',stop);
 setTimeout(()=>pages.forEach(p=>$$('img',p).forEach(im=>im.loading='eager')),1500);
 if(!RM){b.addEventListener('mouseenter',()=>hover=true);b.addEventListener('mouseleave',()=>hover=false);b.addEventListener('focusin',()=>hover=true);b.addEventListener('focusout',()=>hover=false);
  new IntersectionObserver(es=>vis=es[0].isIntersecting).observe(b);timer=setInterval(()=>{if(!hover&&vis&&!document.hidden){const tb=$$('[role=tab]',b);const k=(cur+1)%pages.length;tb.forEach((t,j)=>{t.setAttribute('aria-selected',j===k);t.tabIndex=j===k?0:-1;document.getElementById(t.getAttribute('aria-controls')).hidden=j!==k});show(k)}},5200)}
 let x0=null;$('.b-pages',b).addEventListener('pointerdown',e=>x0=e.clientX);$('.b-pages',b).addEventListener('pointerup',e=>{if(x0===null)return;const dx=e.clientX-x0;if(Math.abs(dx)>40)sel(dx<0?(cur+1)%pages.length:(cur-1+pages.length)%pages.length);x0=null});
});
/* docket entries: red tape draws, entries stay stamped */
const proc=$('.proc');if(proc){const items=$$('li',proc);const up=()=>{const r=proc.getBoundingClientRect();const q=Math.min(1,Math.max(0,(innerHeight*.75-r.top)/r.height));proc.style.setProperty('--q',RM?1:q.toFixed(3));items.forEach((li,i)=>{if(RM||q>=(i)/(items.length)-.001)li.classList.add('on')})};addEventListener('scroll',up,{passive:true});up()}
/* live office status, America/New_York, Mon–Fri 8:30–17:30 */
function status(){const f=new Intl.DateTimeFormat('en-US',{timeZone:'America/New_York',weekday:'short',hour:'numeric',minute:'numeric',hour12:false}).formatToParts(new Date());const g=t=>f.find(p=>p.type===t).value;
 const wd=['Sun','Mon','Tue','Wed','Thu','Fri','Sat'].indexOf(g('weekday'));const m=(+g('hour')%24)*60+(+g('minute'));const open=wd>=1&&wd<=5&&m>=510&&m<1050;
 let txt;if(open){txt=`Office open now · until 5:30 PM`}else{let nd;if(wd>=1&&wd<=5&&m<510)nd='today';else if(wd>=1&&wd<=4)nd='tomorrow';else nd='Monday';txt=`Office closed · opens ${nd} at 8:30 AM`}
 $$('.status').forEach(s=>{s.classList.toggle('open',open);s.classList.toggle('closed',!open);$('b',s).textContent=txt})}
status();setInterval(status,60000);
/* intake sheet (demo: nothing is sent) */
const form=$('#intake');if(form){form.addEventListener('submit',e=>{e.preventDefault();const d=new FormData(form);const v=k=>(d.get(k)||'').toString().trim();
 const body=[`MATTER:      ${v('matter')}`,`COUNTY:      ${v('county')}`,`CONSULT:     ${v('consult')}`,`NAME:        ${v('fname')||'—'}`,`PHONE:       ${v('fphone')||'—'}`,`COURT DATE:  ${v('fdate')||'none given'}`,`NOTE:        ${v('fmsg')||'—'}`].join('\n');
 const t=$('.ticket',form);$('.t-body',t).textContent=body;t.hidden=false;t.scrollIntoView({behavior:RM?'auto':'smooth',block:'nearest'})});form._build=()=>form.requestSubmit()}
/* easter egg: type "objection" */
let buf='';addEventListener('keydown',e=>{if(e.target.closest&&e.target.closest('input,textarea'))return;buf=(buf+(e.key||'').toLowerCase()).slice(-9);if(buf==='objection'){buf='';const d=document.createElement('div');d.className='egg';d.setAttribute('role','status');d.innerHTML='<b>Overruled.</b>Call the office · <a href="tel:+19042845618">(904) 284-5618</a>';document.body.appendChild(d);setTimeout(()=>d.remove(),4000)}});
/* WEB-17: practice dropdown (hover/focus via CSS; click, Esc and outside click via JS) */
$$('.dd').forEach(dd=>{const b=$('.dd-btn',dd);const set=o=>{dd.classList.toggle('open',o);b.setAttribute('aria-expanded',o);if(o)dd.classList.remove('shut')};
 b.addEventListener('click',e=>{e.stopPropagation();const o=!dd.classList.contains('open');set(o);if(!o)dd.classList.add('shut')});
 dd.addEventListener('mouseenter',()=>{dd.classList.remove('shut');b.setAttribute('aria-expanded','true')});
 dd.addEventListener('mouseleave',()=>{if(!dd.contains(document.activeElement))dd.classList.remove('shut');if(!dd.classList.contains('open'))b.setAttribute('aria-expanded','false')});
 let escF=false;dd.addEventListener('focusin',e=>{if(escF){escF=false;return}if(e.target.matches(':focus-visible')){dd.classList.remove('shut');b.setAttribute('aria-expanded','true')}});dd.addEventListener('focusout',e=>{if(!dd.contains(e.relatedTarget)){dd.classList.remove('shut');set(false)}});
 addEventListener('keydown',e=>{if(e.key==='Escape'&&(dd.classList.contains('open')||dd.contains(document.activeElement)||dd.matches(':hover'))){set(false);dd.classList.add('shut');b.setAttribute('aria-expanded','false');if(dd.contains(document.activeElement)&&document.activeElement!==b){escF=true;b.focus()}}});
 document.addEventListener('click',e=>{if(!dd.contains(e.target)&&dd.classList.contains('open'))set(false)})});
/* mobile menu accordion */
$$('.acc').forEach(a=>{const p=document.getElementById(a.getAttribute('aria-controls'));a.addEventListener('click',()=>{const o=a.getAttribute('aria-expanded')!=='true';a.setAttribute('aria-expanded',o);p.hidden=!o})});
/* current page in the "in this file" list */
$$('.ar-file a').forEach(a=>{if(a.href===location.href.split('#')[0])a.setAttribute('aria-current','page')});
/* on-this-page highlight */
const tocL=$$('.ar-toc a');if(tocL.length&&'IntersectionObserver' in window){const map=new Map(tocL.map(a=>[decodeURIComponent(a.hash.slice(1)),a]));const tio=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){tocL.forEach(x=>x.classList.remove('on'));const a=map.get(e.target.id);if(a)a.classList.add('on')}}),{rootMargin:'-20% 0px -70% 0px'});map.forEach((a,id)=>{const h=document.getElementById(id);if(h)tio.observe(h)})}
/* legal library: card-catalog search with highlights */
const lq=$('#libq');if(lq){const lis=$$('.catalog li'),drs=$$('.drawer'),cnt=$('.lib-count'),empty=$('.lib-empty'),chips=$$('.lib-chips button');lis.forEach(li=>{const a=$('a',li);a.dataset.t=a.textContent});
 const esc=s=>s.replace(/[.*+?^${}()|[\]\\]/g,'\\$&');
 const run=()=>{const q=lq.value.trim().toLowerCase();let n=0;lis.forEach(li=>{const a=$('a',li);const hit=!q||li.dataset.q.includes(q);li.hidden=!hit;if(hit)n++;a.innerHTML='';const t=a.dataset.t;if(q&&hit){const re=new RegExp('('+esc(q)+')','ig');a.innerHTML=t.replace(/[&<>]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;'}[c])).replace(re,'<mark>$1</mark>')}else a.textContent=t});
  drs.forEach(d=>{const vis=$$('li',d).filter(li=>!li.hidden).length,any=vis>0;const dn=$('.dr-n',d);if(dn){dn.dataset.n=dn.dataset.n||dn.textContent;dn.textContent=q?vis+' of '+dn.dataset.n:dn.dataset.n};d.classList.toggle('none',!any);$$('.cat-sub',d).forEach(cs=>cs.hidden=!$$('li',cs).some(li=>!li.hidden))});cnt.textContent=n+(n===1?' card':' cards');empty.hidden=n>0;chips.forEach(c=>c.setAttribute('aria-pressed',c.dataset.q.toLowerCase()===q))};
 lq.addEventListener('input',run);chips.forEach(c=>c.addEventListener('click',()=>{lq.value=lq.value.toLowerCase()===c.dataset.q.toLowerCase()?'':c.dataset.q;run();lq.focus()}));
 const u=new URLSearchParams(location.search).get('q');if(u){lq.value=u;run()}}
})();
