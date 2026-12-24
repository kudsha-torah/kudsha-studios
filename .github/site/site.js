(function(){
var D=document,H=D.documentElement,K='ks-lang',q=new URLSearchParams(location.search).get('lang'),A=function(s){return [].slice.call(D.querySelectorAll(s))};
function pick(){if(/^(he|en|es)$/.test(q||''))return q;try{var s=localStorage.getItem(K);if(/^(he|en|es)$/.test(s||''))return s}catch(e){}var n=(navigator.language||'he').slice(0,2);return n==='en'||n==='es'?n:'he'}
var v=D.getElementById('tv'),pb=D.getElementById('play');
function set(l){H.lang=l;H.dir=l==='he'?'rtl':'ltr';try{localStorage.setItem(K,l)}catch(e){}A('.lg button').forEach(function(b){b.setAttribute('aria-pressed',b.dataset.l===l)});if(v&&l!=='he')v.pause()}
A('.lg button').forEach(function(b){b.addEventListener('click',function(){set(b.dataset.l)})});
if(v&&pb)pb.addEventListener('click',function(){pb.hidden=true;v.controls=true;v.play().catch(function(){});v.focus()});
var w=D.querySelector('.weave');
if(w){var B=A('.sw button'),show=function(on){w.classList.toggle('off',!on);B.forEach(function(b){b.setAttribute('aria-pressed',(b.dataset.w==='1')===on)})},touched=false;
 B.forEach(function(b){b.addEventListener('click',function(){touched=true;show(b.dataset.w==='1')})});
 /* the one authored moment: verse first, then the explanation enters */
 if('IntersectionObserver' in window&&!matchMedia('(prefers-reduced-motion:reduce)').matches&&w.getBoundingClientRect().top>innerHeight*.9){show(false);var o=new IntersectionObserver(function(e){if(e[0].isIntersecting){o.disconnect();setTimeout(function(){if(!touched)show(true)},900)}},{threshold:.55});o.observe(w.querySelector('.vs'))}}
A('.ti>button').forEach(function(b){b.addEventListener('click',function(){A('.ti').forEach(function(t){var on=t===b.parentNode;t.classList.toggle('on',on);t.firstElementChild.setAttribute('aria-expanded',on)})})});
A('.scn .vd').forEach(function(x){if(matchMedia('(prefers-reduced-motion:reduce)').matches){x.removeAttribute('autoplay');x.pause();return}if('IntersectionObserver' in window)new IntersectionObserver(function(e){e[0].isIntersecting?x.play().catch(function(){}):x.pause()},{rootMargin:'200px'}).observe(x)});
if('IntersectionObserver' in window&&!matchMedia('(prefers-reduced-motion:reduce)').matches)A('h2.rv').forEach(function(h){if(h.getBoundingClientRect().top<innerHeight)return;h.classList.add('pre');var o=new IntersectionObserver(function(e){if(e[0].isIntersecting){h.classList.remove('pre');o.disconnect()}},{threshold:.2});o.observe(h)});
set(pick());var on=D.querySelector('.nv.on');if(on&&innerWidth<900)on.parentNode.scrollLeft=on.offsetLeft-60;
})();
