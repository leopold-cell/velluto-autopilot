<script>
(function(){
  var root=document.querySelector('[data-vco]'); if(!root) return;
  var SHOP=(window.Shopify&&Shopify.routes&&Shopify.routes.root)||'/';
  var box=root.querySelector('[data-vcn-box]'); if(!box) return;
  var sws=box.querySelectorAll('[data-vcn-swatch]'), buy=box.querySelector('[data-vcn-buy]');
  var nameEl=box.querySelector('[data-vcn-name]'), lensEl=box.querySelector('[data-vcn-lens]');
  var st=root.querySelector('[data-vcn-sticky]'), stName=root.querySelector('[data-vcn-sticky-name]'), stImg=root.querySelector('[data-vcn-sticky-img]');
  var cur=null;
  function pick(b, scrollGal){
    if(!b||b.disabled) return;
    cur=b;
    sws.forEach(function(o){ o.setAttribute('aria-checked', o===b ? 'true' : 'false'); });
    nameEl.textContent=b.getAttribute('data-name'); lensEl.textContent=b.getAttribute('data-lens');
    if(stName) stName.textContent=b.getAttribute('data-name');
    if(stImg && b.getAttribute('data-img')) stImg.src=b.getAttribute('data-img');
    var g=root.querySelector('[data-vco-gal]');
    if(scrollGal && g && g.__go) g.__go(parseInt(b.getAttribute('data-idx'),10));
  }
  sws.forEach(function(b){ b.addEventListener('click',function(){ pick(b,false); }); });
  var first=null; sws.forEach(function(b){ if(!first && !b.disabled) first=b; }); pick(first,false);
  function add(btn){
    if(!cur) return;
    var label=btn.textContent; btn.disabled=true; btn.textContent=buy.getAttribute('data-adding');
    fetch(SHOP+'cart/add.js',{method:'POST',headers:{'Content-Type':'application/json','Accept':'application/json'},body:JSON.stringify({items:[{id:parseInt(cur.getAttribute('data-vid'),10),quantity:1}]})})
      .then(function(r){ if(!r.ok) throw new Error('add'); return r.json(); })
      .then(function(){ window.location.href=SHOP+'checkout'; })
      .catch(function(){ btn.disabled=false; btn.textContent=label; alert(buy.getAttribute('data-err')); });
  }
  buy.addEventListener('click',function(){ add(buy); });
  var sb=root.querySelector('[data-vcn-sticky-buy]'); if(sb) sb.addEventListener('click',function(){ add(sb); });
  /* Farbe aus dem Farb-Showcase übernehmen */
  root.querySelectorAll('[data-vco-pickfromshow]').forEach(function(a){
    a.addEventListener('click',function(){
      var on=root.querySelector('[data-vco-vthumb][aria-checked="true"]'); if(!on) return;
      var b=box.querySelector('[data-vcn-swatch][data-idx="'+on.getAttribute('data-idx')+'"]'); pick(b,true);
    });
  });
  /* Sticky-Leiste: sichtbar, sobald der Kauf-Button aus dem Bild ist (nicht ganz oben) */
  if(st && 'IntersectionObserver' in window){
    new IntersectionObserver(function(es){
      var e=es[0], show=!e.isIntersecting && e.boundingClientRect.top<0;
      st.classList.toggle('is-on',show); st.setAttribute('aria-hidden',show?'false':'true');
      var sbb=st.querySelector('button'); if(sbb) sbb.tabIndex=show?0:-1;
    },{threshold:0}).observe(buy);
  }
})();
</script>
