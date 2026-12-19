import sys,json; sys.path.insert(0,__import__('os').path.dirname(__file__)); import menu
css = menu.CSS + menu.FOOTER_CSS + "\nnav.fctn.fctn-inner{background:#0A0908!important;border-bottom:1px solid rgba(212,162,76,.14)!important;margin:0!important;width:100%!important;max-width:none!important;position:relative!important;top:auto!important;left:auto!important;right:auto!important;backdrop-filter:none!important;box-shadow:none!important}\n.fctn-brand{font-family:'Playfair Display','Cormorant Garamond',Georgia,serif;font-size:21px;color:#F5F1E8;margin-right:30px;white-space:nowrap;line-height:1}\nnav.fctn .fctn-brand i,nav.fctn .fctn-brand b{font-family:inherit!important;font-size:inherit!important;letter-spacing:0!important;text-transform:none!important;color:#F5F1E8!important}nav.fctn .fctn-brand i{font-weight:500}nav.fctn .fctn-brand b{font-weight:600!important;font-style:normal}.fctn-brand em{color:#D4A24C;font-size:.5em;margin-left:2px;vertical-align:.35em}\n.fctn-l{display:flex;align-items:center}\n@media (max-width:760px){.fctn-brand{display:none}}\n"
bar = '<div class="fctn-l"><a class="fctn-brand" href="/"><i>Field</i><b>Check</b><em>IQ</em></a>' + menu.markup(home=False).replace('<div class="fctn-right">','</div><div class="fctn-right">',1)
js = """/* fc-topnav.js — the shared three-menu top bar (generated from menu.py; edit there).
   Usage, first thing inside <body>:
   <script src="/fc-topnav.js" data-hide="CSS selector of this page's old top nav"></script> */
(function(){
var FOOTER=%s;
var me=document.currentScript, hide=me&&me.getAttribute('data-hide');
var st=document.createElement('style'); st.id='fctn-style';
st.textContent=%s + (hide? hide.split(',').map(function(x){return x.trim()+':not(.fctn)';}).join(',')+'{display:none!important}':'');
document.head.appendChild(st);
var nav=document.createElement('nav'); nav.className='fctn fctn-inner'; nav.setAttribute('aria-label','Main');
nav.innerHTML=%s;
me.parentNode.insertBefore(nav, me);
var hf=me.getAttribute('data-hide-footer'), wantF=me.getAttribute('data-footer')==='1'||!!hf;
if(hf){st.textContent+=hf.split(',').map(function(x){return x.trim()+':not(.fcft)';}).join(',')+'{display:none!important}';}
if(wantF){document.addEventListener('DOMContentLoaded',function(){var f=document.createElement('footer');f.className='fcft';f.innerHTML=FOOTER;document.body.appendChild(f);});}
var path=location.pathname.replace(/\\/$/,'');
nav.querySelectorAll('.fctn-m').forEach(function(m){m.querySelectorAll('a[role=menuitem]').forEach(function(a){if(a.getAttribute('href').split('#')[0]===path){m.querySelector('.fctn-top').style.color='#D4A24C';}});});
})();
document.addEventListener('DOMContentLoaded',function(){%s});
""" % (json.dumps(menu.footer()), json.dumps(css), json.dumps(bar), menu.JS)
open(__import__('os').path.join(__import__('os').path.dirname(__file__),'..','..','fc-topnav.js'),'w').write(js); print(len(js))
