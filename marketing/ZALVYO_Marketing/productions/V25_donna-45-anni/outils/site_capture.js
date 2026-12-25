const {chromium,devices}=require('playwright');const fs=require('fs');const b64=f=>'data:image/jpeg;base64,'+fs.readFileSync(f).toString('base64');
(async()=>{const b=await chromium.launch();let ok=false;for(let k=0;k<5&&!ok;k++)await Promise.all([0,1,2].map(async()=>{const c=await b.newContext({...devices['iPhone 13'],viewport:{width:390,height:693},locale:'it-CH'});const p=await c.newPage();
await p.goto('https://zalvyo.com/products/rituale-coreano-alle-12-erberituale-coreano-alle-12-erbe',{waitUntil:'domcontentloaded'});await p.waitForTimeout(6000);
const good=await p.evaluate(()=>/Programma Intensivo/.test(document.body.innerText));if(!good||ok){await c.close();return}ok=true;
await p.evaluate(({hero,th})=>{const $=(s,r=document)=>[...r.querySelectorAll(s)];
 const main=$('product-info,.product__info-container')[0];
 // enlever fenetres flottantes
 $('body *').forEach(e=>{if(getComputedStyle(e).position=='fixed'&&!e.contains(main))e.remove()});$('body > *').forEach(e=>{if(!e.contains(main)&&!e.querySelector('sticky-header'))e.remove()});
 const mg=$('media-gallery')[0];mg.innerHTML=`<div style="margin:0 -15px;width:390px"><img src="${hero}" style="width:390px;height:390px;display:block;object-fit:cover"><div style="display:flex;gap:8px;padding:10px 15px 4px">${th.map(t=>`<img src="${t}" style="width:66px;height:66px;border-radius:8px;object-fit:cover">`).join('')}</div></div>`;
 mg.style.height='auto';
 $('.rating-stars').forEach(e=>e.remove());$('[id^=price-template]').forEach(e=>e.remove());
 $('.product__text-container').forEach((e,i)=>{if(!/purifica|sebo|60 second/.test(e.innerText))e.remove()});
 $('.kaching-bundles__bar-pricing,.kaching-bundles__free-gift__full-price,.kaching-bundles__bar-most-popular').forEach(e=>e.style.visibility='hidden');
 $('.kaching-bundles__bar-label').forEach(e=>{if(/36,90/.test(e.innerText)){e.innerHTML='Rituale di 1 mese'}});
 $('.product__text-container span').forEach(e=>{if(/purifica/.test(e.innerText))e.textContent='Un rituale di 60 secondi sotto la doccia.'});
 const btn=$('button').find(e=>/AGGIUNGI AL CARRELLO/i.test(e.innerText)&&e.getBoundingClientRect().height>0);window.__b=btn.getBoundingClientRect().bottom+scrollY;
 $('.kaching-bundles__block-title').forEach(e=>e.remove());
},{hero:b64('hero.jpg'),th:[0,1,2,3,4].map(i=>b64(`th${i}.jpg`))});
await p.waitForTimeout(800);
console.log('bas bouton',await p.evaluate(()=>[...document.querySelectorAll('button')].filter(e=>/AGGIUNGI AL CARRELLO/i.test(e.innerText)&&e.getBoundingClientRect().height>0).map(e=>e.getBoundingClientRect().bottom+scrollY)[0]));console.log(await p.evaluate(()=>[...document.querySelectorAll('.product__title,.product__text-container,.kaching-bundles__bar')].map(e=>{const r=e.getBoundingClientRect();return (r.top+scrollY|0)+' '+(r.height|0)+' '+e.innerText.replace(/\n/g,' / ').slice(0,170)}).join('\n')));
await p.locator('sticky-header').first().screenshot({path:'head.png'});await p.screenshot({path:'page.png',fullPage:true,clip:{x:0,y:0,width:390,height:1700}});await c.close()}));console.log('ok',ok);await b.close()})()
