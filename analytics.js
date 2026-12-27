/* Luca Ambrosio: optional Google Analytics 4. Loaded only after consent. */
(() => {
  'use strict';
  const id = 'G-WZL335B4SL';
  const host = location.hostname;
  if (!['lucaambrosio.com', 'www.lucaambrosio.com'].includes(host) &&
      !(host === 'jordyschol.github.io' && location.pathname.startsWith('/LucaAmbrosio/'))) return;
  const key = 'la-analytics-consent-v1';
  const lifetime = 180 * 86400000;
  const disableKey = 'ga-disable-' + id;
  const copy = {
    en: {title:'Website analytics', desc:'With your permission, Google Analytics measures visits, pages and general usage to help improve this website. Analytics is optional and does not affect access to any content.', accept:'Accept analytics', decline:'Decline analytics', settings:'Analytics preferences', privacy:'Google privacy policy', statusOn:'Analytics is enabled.', statusOff:'Analytics is disabled.', close:'Close', details:'You can change your choice at any time. Analytics cookies may be stored for up to six months. Google processes usage and device information; advertising features are disabled. For questions, contact Luca via the contact page.'},
    it: {title:'Statistiche del sito', desc:'Con il tuo consenso, Google Analytics misura le visite, le pagine e l’utilizzo generale per migliorare il sito. Le statistiche sono facoltative e non limitano l’accesso ai contenuti.', accept:'Accetta statistiche', decline:'Rifiuta statistiche', settings:'Preferenze statistiche', privacy:'Privacy di Google', statusOn:'Statistiche attive.', statusOff:'Statistiche disattivate.', close:'Chiudi', details:'Puoi modificare la scelta in qualsiasi momento. I cookie statistici possono essere conservati fino a sei mesi. Google elabora informazioni sull’utilizzo e sul dispositivo; le funzioni pubblicitarie sono disattivate. Per domande, contatta Luca tramite la pagina dei contatti.'}
  };
  function getChoice(){
    try {
      const item=JSON.parse(localStorage.getItem(key)||'null');
      return item && ['yes','no'].includes(item.value) && Date.now()-item.time<lifetime ? item.value : null;
    } catch { return null; }
  }
  let choice=getChoice(), loaded=false;
  window[disableKey]=choice!=='yes';
  function safeReferrer(){
    try { return document.referrer ? new URL(document.referrer).origin+'/' : ''; } catch { return ''; }
  }
  function start(){
    if(loaded||choice!=='yes')return;
    loaded=true;window[disableKey]=false;
    window.dataLayer=window.dataLayer||[];
    window.gtag=window.gtag||function(){window.dataLayer.push(arguments);};
    const g=window.gtag;
    g('consent','default',{analytics_storage:'denied',ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied'});
    g('consent','update',{analytics_storage:'granted',ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied'});
    g('js',new Date());
    const settings={allow_google_signals:false,allow_ad_personalization_signals:false,send_page_view:false,cookie_expires:15552000,cookie_update:false,page_location:location.origin+location.pathname,page_referrer:safeReferrer()};
    g('config',id,settings);
    g('event','page_view',{page_location:settings.page_location,page_referrer:settings.page_referrer,page_title:document.title,send_to:id});
    const tag=document.createElement('script');
    tag.async=true;tag.src='https://www.googletagmanager.com/gtag/js?id='+encodeURIComponent(id);
    document.head.appendChild(tag);
  }
  function clearCookies(){
    const domainNames=['',host,'.'+host];
    if(host.endsWith('.lucaambrosio.com'))domainNames.push('lucaambrosio.com','.lucaambrosio.com');
    document.cookie.split(';').map(s=>s.trim().split('=')[0]).filter(n=>/^_ga(?:_|$)/.test(n)).forEach(n=>{
      domainNames.forEach(d=>{document.cookie=n+'=; Max-Age=0; path=/; SameSite=Lax'+(d?'; domain='+d:'');});
    });
  }
  const styles=document.createElement('style');styles.textContent=`
    .la-analytics-panel[hidden]{display:none!important}
    .la-analytics-panel{position:fixed;bottom:16px;right:16px;z-index:80;box-sizing:border-box;width:min(390px,calc(100vw - 32px));max-height:calc(100dvh - 32px);overflow:auto;padding:18px 20px;background:#fffef9;border:1px solid #c4d1c8;border-radius:16px;box-shadow:0 8px 32px #113d371a;color:#113d37;font:14px/1.5 Arial,sans-serif}
    .la-analytics-panel h2{margin:0 0 8px;font:600 17px/1.25 Arial,sans-serif;letter-spacing:-.02em;color:inherit;text-align:left}
    .la-analytics-panel p{font:14px/1.5 Arial,sans-serif;color:#46605a;margin:0 0 10px}
    .la-analytics-panel a,.la-analytics-settings{font:inherit;color:#38675e;text-decoration:underline;text-underline-offset:3px}
    .la-analytics-panel .la-analytics-actions{display:flex;flex-wrap:wrap;gap:8px;margin-top:14px}
    .la-analytics-panel button{box-sizing:border-box;cursor:pointer;border:1px solid #557d70;border-radius:30px;background:#f8f8f2;color:#113d37;font:600 13px/1.2 Arial,sans-serif;flex:1;padding:11px 12px;min-height:42px}
    .la-analytics-panel button:hover{background:#e1ede6}
    .la-analytics-panel button:focus-visible,.la-analytics-settings:focus-visible{outline:2px solid #dc684f;outline-offset:3px}
    .la-analytics-panel .la-analytics-close{position:absolute;right:10px;top:8px;min-height:28px;padding:3px 8px;border:0;background:transparent;font-size:20px}
    .la-analytics-panel .la-analytics-status{font-size:12px;color:#38675e;margin:0 0 8px}
    .la-analytics-settings{background:none;border:0;padding:0;cursor:pointer;font:inherit;white-space:nowrap}
    .la-analytics-panel .la-analytics-details{font-size:12px;line-height:1.45}
    @media(max-width:480px){.la-analytics-panel{right:12px;bottom:12px;width:calc(100vw - 24px);padding:16px}}
  `;document.head.appendChild(styles);
  const panel=document.createElement('section');panel.className='la-analytics-panel';panel.hidden=true;
  panel.setAttribute('aria-labelledby','la-analytics-title');
  panel.innerHTML='<h2 id="la-analytics-title"></h2><button type="button" class="la-analytics-close" hidden>×</button><p class="la-analytics-status" hidden></p><p class="la-analytics-desc"></p><p class="la-analytics-details"></p><a class="la-analytics-privacy" href="https://policies.google.com/privacy" target="_blank" rel="noopener noreferrer"></a><div class="la-analytics-actions"><button type="button" class="la-analytics-decline"></button><button type="button" class="la-analytics-accept"></button></div>';
  document.body.appendChild(panel);
  const $=sel=>panel.querySelector(sel);
  const settingsButton=document.createElement('button');settingsButton.type='button';settingsButton.className='la-analytics-settings';
  settingsButton.setAttribute('aria-controls','la-analytics-title');
  const footer=document.querySelector('.creditline')||document.querySelector('footer');
  if(footer)footer.appendChild(settingsButton);
  function render(){
    const t=copy[document.documentElement.lang==='it'?'it':'en'];
    $('#la-analytics-title').textContent=t.title;
    $('.la-analytics-desc').textContent=t.desc;
    $('.la-analytics-details').textContent=t.details;
    $('.la-analytics-privacy').textContent=t.privacy;
    $('.la-analytics-accept').textContent=t.accept;
    $('.la-analytics-decline').textContent=t.decline;
    $('.la-analytics-close').setAttribute('aria-label',t.close);
    $('.la-analytics-close').hidden=!choice;
    $('.la-analytics-status').hidden=!choice;
    $('.la-analytics-status').textContent=choice==='yes'?t.statusOn:t.statusOff;
    settingsButton.textContent=t.settings;
    settingsButton.setAttribute('aria-expanded',String(!panel.hidden));
  }
  function hide(){panel.hidden=true;render();}
  settingsButton.addEventListener('click',()=>{panel.hidden=false;render();$('.la-analytics-decline').focus();});
  $('.la-analytics-close').addEventListener('click',()=>{hide();settingsButton.focus();});
  function choose(value){
    const previous=choice;choice=value;
    try{localStorage.setItem(key,JSON.stringify({value,time:Date.now()}));}catch{}
    if(value==='yes'){start();hide();}
    else{
      window[disableKey]=true;
      if(loaded&&window.gtag)window.gtag('consent','update',{analytics_storage:'denied',ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied'});
      clearCookies();hide();
      if(previous==='yes'&&loaded){location.reload();}
    }
  }
  $('.la-analytics-accept').addEventListener('click',()=>choose('yes'));
  $('.la-analytics-decline').addEventListener('click',()=>choose('no'));
  new MutationObserver(render).observe(document.documentElement,{attributes:true,attributeFilter:['lang']});
  panel.hidden=!!choice;
  render();
  if(choice==='yes')start();
})();
