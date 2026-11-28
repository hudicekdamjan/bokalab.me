{
const ico={
  web:'<svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round"><rect x="3" y="4" width="18" height="13" rx="2"/><path d="M8 21h8M12 17v4"/></svg>',
  shop:'<svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 4h2l2.4 11h11L21 7H6"/><circle cx="9" cy="20" r="1.4"/><circle cx="18" cy="20" r="1.4"/></svg>',
  app:'<svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round"><rect x="6" y="2" width="12" height="20" rx="3"/><path d="M11 18h2"/></svg>',
  brand:'<svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3l2.6 5.6L20 9.4l-4 4 1 5.6-5-2.8-5 2.8 1-5.6-4-4 5.4-.8z"/></svg>',
  seo:'<svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round"><circle cx="10.5" cy="10.5" r="6.5"/><path d="M20 20l-4.5-4.5"/></svg>',
  care:'<svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z"/></svg>'
};
const bgs=['linear-gradient(135deg,#2EF2FF,#0057FF)','linear-gradient(180deg,#FFE14D,#FF5A1F)','linear-gradient(135deg,#FF3CAC,#784BA0)'];
const svc=[
  ['web','Web sajtovi','Moderni sajtovi za firme, turizam i ugostiteljstvo, brzi i prilagođeni telefonima.',['Prezentacioni sajtovi','Landing stranice','Sajtovi na više jezika']],
  ['shop','Online prodavnice','Prodajte 24 sata dnevno, sa kartičnim plaćanjem i jednostavnim upravljanjem.',['WooCommerce ili custom','Plaćanje karticom','Praćenje porudžbina']],
  ['app','Mobilne aplikacije','Aplikacije za iOS i Android za rezervacije, lojalnost ili interne potrebe.',['iOS i Android iz jednog koda','Push notifikacije','Povezivanje sa sajtom']],
  ['brand','Logo i brending','Vizuelni identitet koji se pamti: logo, boje, fontovi i materijali za štampu.',['Logo u svim formatima','Vizit karte i baneri','Vodič za brend']],
  ['seo','SEO i Google','Da vas klijenti pronađu kad traže vaše usluge u Boki i šire.',['Tehnički SEO','Google Business profil','Analitika i izvještaji']],
  ['care','Održavanje','Ažuriranja, sigurnosne kopije i izmjene sadržaja dok se vi bavite poslom.',['Mjesečni paket','Hosting i domen','Brza podrška']]
];
const card=(s,i)=>`<div class="card"><div class="ic" style="background:${bgs[i%3]}">${ico[s[0]]}</div><h3>${s[1]}</h3><p>${s[2]}</p></div>`;
const sc=document.getElementById('svcCards');if(sc)sc.innerHTML=svc.slice(0,3).map(card).join('');
const sf=document.getElementById('svcFull');if(sf)sf.innerHTML=svc.map((s,i)=>`<div class="card"><div class="ic" style="background:${bgs[i%3]}">${ico[s[0]]}</div><h3>${s[1]}</h3><p>${s[2]}</p><ul>${s[3].map(x=>`<li>${x}</li>`).join('')}</ul></div>`).join('');

const proj=[
  ['Vila Lavanda','Apartmani · Kotor','turizam',['#7B5EA7','#E9D8FF'],['Sajt','Rezervacije']],
  ['Konoba Pod Lozom','Restoran · Perast','ugostiteljstvo',['#8A3B12','#FFD9A8'],['Sajt','Meni online']],
  ['Agro Maslina','Prodavnica ulja · Bar','prodavnica',['#4C6B1F','#E7F2C8'],['Online shop','Plaćanje']],
  ['Jedriličarski klub Bura','Sport · Tivat','aplikacija',['#0057FF','#CFF6FF'],['Aplikacija','Članstvo']],
  ['Boka Tours','Izleti brodom · Herceg Novi','turizam',['#0F7C8C','#C8F3F0'],['Sajt','3 jezika']],
  ['Pekara Zrno','Pekara · Budva','prodavnica',['#B5651D','#FFF0D6'],['Online porudžbine','Dostava']]
];
const mock=(p)=>{const[c,l]=p[3];return `<svg viewBox="0 0 320 200" aria-hidden="true"><rect width="320" height="200" fill="${l}"/><rect width="320" height="22" fill="#fff"/><circle cx="12" cy="11" r="4" fill="#FF5A1F"/><circle cx="24" cy="11" r="4" fill="#FFB627"/><circle cx="36" cy="11" r="4" fill="#2EC4B6"/><rect x="60" y="6" width="140" height="10" rx="5" fill="#E6EAEE"/>
<rect x="16" y="34" width="60" height="8" rx="4" fill="${c}"/><rect x="200" y="34" width="24" height="6" rx="3" fill="${c}" opacity=".5"/><rect x="232" y="34" width="24" height="6" rx="3" fill="${c}" opacity=".5"/><rect x="264" y="34" width="40" height="10" rx="5" fill="${c}"/>
<rect x="16" y="62" width="150" height="14" rx="4" fill="${c}"/><rect x="16" y="82" width="120" height="14" rx="4" fill="${c}"/><rect x="16" y="106" width="130" height="6" rx="3" fill="${c}" opacity=".45"/><rect x="16" y="118" width="100" height="6" rx="3" fill="${c}" opacity=".45"/><rect x="16" y="136" width="64" height="18" rx="9" fill="${c}"/>
<rect x="182" y="56" width="122" height="104" rx="10" fill="${c}"/><circle cx="270" cy="86" r="14" fill="#FFB627"/><path d="M182 140 L220 100 L248 126 L270 108 L304 140 V150 Q304 160 294 160 H192 Q182 160 182 150 Z" fill="#fff" opacity=".35"/>
<rect x="16" y="172" width="88" height="20" rx="6" fill="#fff"/><rect x="116" y="172" width="88" height="20" rx="6" fill="#fff"/><rect x="216" y="172" width="88" height="20" rx="6" fill="#fff"/></svg>`};
const pc=p=>`<a class="proj" href="kontakt.html"><span class="m">${mock(p)}</span><div><h3>${p[0]}</h3><small>${p[1]}</small><div class="tags">${p[4].map(t=>`<span>${t}</span>`).join('')}</div></div></a>`;
const fe=document.getElementById('featured');if(fe)fe.innerHTML=proj.slice(0,3).map(pc).join('');
const cats=[['sve','Sve'],['turizam','Turizam'],['ugostiteljstvo','Ugostiteljstvo'],['prodavnica','Online prodaja'],['aplikacija','Aplikacije']];
let cur='sve';
const filt=document.getElementById('filt'),all=document.getElementById('allWork');
const drawWork=()=>{filt.innerHTML=cats.map(c=>`<button type="button" data-c="${c[0]}" class="${c[0]===cur?'on':''}">${c[1]}</button>`).join('');all.innerHTML=proj.filter(p=>cur==='sve'||p[2]===cur).map(pc).join('')};
if(filt){filt.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;cur=b.dataset.c;drawWork()});
drawWork();}



/* ===== PODEŠAVANJA KONTAKTA =====
   EMAIL: adresa na koju stižu upiti sa forme (preko besplatnog servisa FormSubmit.co).
          Prvi put kad neko pošalje formu, FormSubmit šalje email za potvrdu na ovu adresu:
          kliknite "Activate" u tom mejlu i od tada sve poruke stižu normalno.
   WHATSAPP: broj u međunarodnom formatu, samo cifre, bez + i razmaka (npr. 38267123456).
          Dok je prazan, WhatsApp dugmad i kontakt su sakriveni. */
const EMAIL='bokalab.me@gmail.com';
const WHATSAPP='';
const FORM_ENDPOINT='https://formsubmit.co/ajax/'+EMAIL;

const waUrl=t=>'https://wa.me/'+WHATSAPP+(t?'?text='+encodeURIComponent(t):'');
const waNice=()=>'+'+WHATSAPP.replace(/^(\d{3})(\d{2})(\d{3})(\d+)$/,'$1 $2 $3 $4');
document.querySelectorAll('[data-wa]').forEach(el=>{
  if(!WHATSAPP){el.hidden=true;return}
  if(el.tagName==='A')el.href=waUrl(el.dataset.wa||'Zdravo BokaLab, zanima me izrada sajta.');
  const n=el.querySelector('[data-wa-num]');if(n)n.textContent=waNice();
});
document.querySelectorAll('[data-mail]').forEach(el=>{el.textContent=EMAIL;if(el.tagName==='A')el.href='mailto:'+EMAIL});

const frm=document.getElementById('frm'),out=document.getElementById('out');
const show=(t,err)=>{out.innerHTML='';const d=document.createElement('div');d.className='ok';if(err)d.style.cssText='background:#3A1E16;border-color:#FF5A1F;color:#FFD3C2';d.textContent=t;out.appendChild(d)};
const read=()=>{const fd=new FormData(frm);return{fd,ime:(fd.get('ime')||'').trim(),mail:(fd.get('email')||'').trim(),
  text:'Ime: '+(fd.get('ime')||'').trim()+'\nEmail: '+(fd.get('email')||'').trim()+'\nTelefon: '+(fd.get('telefon')||'')+'\nBudžet: '+fd.get('budzet')+'\nUsluge: '+fd.getAll('usluge').join(', ')+'\n\n'+(fd.get('poruka')||'')}};
if(frm){
  frm.addEventListener('submit',async e=>{e.preventDefault();
    const {fd,ime,mail}=read();
    if(!ime||!/^\S+@\S+\.\S+$/.test(mail))return show('Unesite ime i ispravnu email adresu.',true);
    fd.set('usluge',fd.getAll('usluge').join(', '));
    fd.append('_subject','Novi upit sa sajta: '+ime);fd.append('_template','table');
    const btn=frm.querySelector('button[type=submit]');btn.disabled=true;btn.textContent='Šaljem...';
    try{const r=await fetch(FORM_ENDPOINT,{method:'POST',body:fd,headers:{Accept:'application/json'}});
      const j=await r.json().catch(()=>({}));
      if(!r.ok||j.success==='false'||j.success===false)throw 0;
      frm.reset();show('Hvala, '+ime+'! Poruka je poslata, javljamo se u roku od jednog radnog dana.');}
    catch(_){show('Slanje nije uspjelo. Pišite nam direktno na '+EMAIL+(WHATSAPP?' ili na WhatsApp '+waNice():'')+'.',true)}
    btn.disabled=false;btn.textContent='Pošalji upit';
  });
  const wb=document.getElementById('waSend');
  if(wb)wb.addEventListener('click',()=>{const {ime,text}=read();
    if(!ime)return show('Unesite bar ime prije slanja na WhatsApp.',true);
    window.open(waUrl('Zdravo BokaLab, šaljem upit sa sajta.\n\n'+text),'_blank','noopener')});
}
}
