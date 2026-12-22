/* Adapte les deux pages à une structure et à son territoire, d'après territoire.json.
   Si « structure » est vide, rien ne change : c'est la page nationale. Mode d'emploi : POUR_UN_TERRITOIRE.md */
window.COMMUN='https://sandrineanne.github.io/Assistant-des-secretaires-de-mairies/';
window.TERRITOIRE=fetch('territoire.json',{cache:'no-cache'}).then(r=>r.ok?r.json():{}).catch(()=>({})).then(t=>{
 const L=x=>(Array.isArray(x)?x:x?[x]:[]).map(String),$$=s=>[...document.querySelectorAll(s)],actif=!!t.structure;
 t={...t,actif,departements:L(t.departements),intercommunalites:L(t.intercommunalites),communes:L(t.communes),services:L(t.services).filter(Boolean),mairies:Array.isArray(t.mairies)?t.mairies:[]};
 t.base=actif&&t.source==='commun'?window.COMMUN:'';t.page=t.page?t.page.replace(/#.*$/,''):location.href.replace(/#.*$/,'').replace(/[^/]*$/,'');
 if(!actif)return t;
 document.documentElement.classList.add('chez-vous','c-'+(t.couleur||'ocre'));
 $$('[data-national]').forEach(e=>e.hidden=true);
 $$('.marque').forEach(m=>{const s=document.createElement('span');s.className='avec';if(t.logo){const i=document.createElement('img');i.src=t.logo;i.alt=t.structure;s.append(i)}else s.textContent=t.structure;m.after(s)});
 $$('[data-aide]').forEach(d=>{const b=document.createElement('b'),p=document.createElement('p');b.textContent=t.structure;p.append(b);d.replaceChildren(p,...[t.aide||'',...t.services.map(x=>x.replace(/^- /,''))].filter(Boolean).map(x=>{const q=document.createElement('p');q.textContent=x;return q}))});
 $$('[data-origine]').forEach(o=>{const a=document.createElement('a');a.href=window.COMMUN;a.textContent='l’assistant des secrétaires de mairie';o.replaceChildren(`Page proposée par ${t.structure}, à partir du commun publié par le Conseil départemental du Loiret : `,a,'. ');o.hidden=false});
 const ph=t.mairies.filter(m=>m.credit);if(ph.length)$$('[data-photos]').forEach(e=>e.textContent=' Photos des mairies : '+ph.map(m=>`${m.nom||''} (${m.credit})`).join(' ; ')+'.');
 return t});
