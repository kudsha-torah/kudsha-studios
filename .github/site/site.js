(function(){
var D=document,H=D.documentElement,K='ks-lang',q=new URLSearchParams(location.search).get('lang');
function pick(){if(/^(he|en|es)$/.test(q||''))return q;try{var s=localStorage.getItem(K);if(s)return s}catch(e){}var n=(navigator.language||'he').slice(0,2);return n==='en'||n==='es'?n:'he'}
var v=D.getElementById('tv'),snd=D.getElementById('snd');
function set(l){H.lang=l;H.dir=l==='he'?'rtl':'ltr';try{localStorage.setItem(K,l)}catch(e){}
 D.querySelectorAll('.lg button').forEach(function(b){b.setAttribute('aria-pressed',b.dataset.l===l)});
 if(v){var src='/video/trailer-'+l+'.mp4',s=v.querySelector('source');if(s.getAttribute('src')!==src){var t=v.currentTime,m=v.muted;s.setAttribute('src',src);v.load();v.muted=m;v.addEventListener('loadedmetadata',function f(){v.removeEventListener('loadedmetadata',f);try{v.currentTime=t}catch(e){}v.play().catch(function(){})})}}}
D.querySelectorAll('.lg button').forEach(function(b){b.addEventListener('click',function(){set(b.dataset.l)})});
if(snd&&v)snd.addEventListener('click',function(){v.muted=false;v.loop=false;v.currentTime=0;v.controls=true;v.play().catch(function(){});snd.hidden=true});
if(v)v.addEventListener('ended',function(){v.muted=true;v.loop=true;v.controls=false;if(snd)snd.hidden=false;v.play().catch(function(){})});
var lf=D.getElementById('leaf');D.querySelectorAll('.seg button').forEach(function(b){b.addEventListener('click',function(){D.querySelectorAll('.seg button').forEach(function(x){x.setAttribute('aria-pressed',x===b)});lf.classList.toggle('bare',b.dataset.d==='0')})});
set(pick());var on=D.querySelector(".nv.on");if(on&&on.scrollIntoView&&innerWidth<900)on.scrollIntoView({inline:"center",block:"nearest"});
})();
