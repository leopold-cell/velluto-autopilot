(function () {
  var root = document.querySelector('[data-vco]');
  if (!root || root.__vcoInit) return;
  root.__vcoInit = true;

  var END = new Date(root.getAttribute('data-end')).getTime();
  var CODE = root.getAttribute('data-code') || '';
  var SHOP = (window.Shopify && window.Shopify.routes && window.Shopify.routes.root) || '/';

  /* ---- smooth scroll to offer ---- */
  root.querySelectorAll('[data-vco-scroll]').forEach(function (a) {
    a.addEventListener('click', function (e) {
      var t = document.getElementById('angebot');
      if (t) { e.preventDefault(); t.scrollIntoView({ behavior: 'smooth', block: 'start' }); }
    });
  });

  /* ---- countdown + ended state ---- */
  function pad(n) { return String(n).padStart(2, '0'); }
  function tick() {
    var diff = Math.max(0, END - Date.now());
    var d = pad(Math.floor(diff / 864e5)), h = pad(Math.floor(diff / 36e5) % 24), m = pad(Math.floor(diff / 6e4) % 60), s = pad(Math.floor(diff / 1e3) % 60);
    root.querySelectorAll('[data-vco-count]').forEach(function (c) {
      c.querySelector('[data-cd="d"]').textContent = d; c.querySelector('[data-cd="h"]').textContent = h;
      c.querySelector('[data-cd="m"]').textContent = m; c.querySelector('[data-cd="s"]').textContent = s;
    });
    root.querySelectorAll('[data-vco-count-compact]').forEach(function (c) { c.textContent = d + ':' + h + ':' + m + ':' + s; });
    if (diff === 0 && !root.classList.contains('vco--ended')) {
      root.classList.add('vco--ended');
      root.querySelectorAll('[data-vco-box]').forEach(function (b) { setBundle(b, 1); });
    }
  }
  if (!isNaN(END)) { tick(); setInterval(tick, 1000); }

  /* ---- offer boxes ---- */
  function setBundle(box, n) {
    box.setAttribute('data-bundle', String(n));
    box.querySelectorAll('[data-vco-pack]').forEach(function (p) {
      var on = p.getAttribute('data-vco-pack') === String(n);
      p.classList.toggle('is-on', on); p.setAttribute('aria-checked', on ? 'true' : 'false');
    });
    var p2 = box.querySelector('[data-vco-picker2]'); if (p2) p2.style.display = n === 2 ? '' : 'none';
    var btn = box.querySelector('[data-vco-buy]');
    if (btn) btn.textContent = btn.getAttribute(n === 2 ? 'data-label2' : 'data-label1');
    var note = box.querySelector('[data-vco-codenote]'); if (note) note.style.visibility = n === 2 ? '' : 'hidden';
  }
  function selected(box, n) {
    var b = box.querySelector('[data-vco-picker="' + n + '"] button.is-on');
    return b ? b.getAttribute('data-vid') : null;
  }
  root.querySelectorAll('[data-vco-box]').forEach(function (box) {
    setBundle(box, 2);
    box.querySelectorAll('[data-vco-pack]').forEach(function (p) {
      p.addEventListener('click', function () { setBundle(box, parseInt(p.getAttribute('data-vco-pack'), 10)); });
    });
    box.querySelectorAll('[data-vco-picker]').forEach(function (fs) {
      fs.querySelectorAll('button').forEach(function (b) {
        b.addEventListener('click', function () {
          fs.querySelectorAll('button').forEach(function (o) { o.classList.remove('is-on'); o.setAttribute('aria-pressed', 'false'); });
          b.classList.add('is-on'); b.setAttribute('aria-pressed', 'true');
        });
      });
    });
    var buy = box.querySelector('[data-vco-buy]');
    buy.addEventListener('click', function () {
      var two = box.getAttribute('data-bundle') === '2';
      var ids = [selected(box, 1)];
      if (two) ids.push(selected(box, 2));
      var counts = {};
      ids.forEach(function (id) { if (id) counts[id] = (counts[id] || 0) + 1; });
      var items = Object.keys(counts).map(function (id) { return { id: parseInt(id, 10), quantity: counts[id] }; });
      if (!items.length) return;
      var label = buy.textContent; buy.disabled = true; buy.textContent = buy.getAttribute('data-adding');
      fetch(SHOP + 'cart/add.js', { method: 'POST', headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' }, body: JSON.stringify({ items: items }) })
        .then(function (r) { if (!r.ok) throw new Error('add'); return r.json(); })
        .then(function () {
          var checkout = SHOP + 'checkout';
          if (two && CODE && !root.classList.contains('vco--ended')) {
            window.location.href = SHOP + 'discount/' + encodeURIComponent(CODE) + '?redirect=' + encodeURIComponent(checkout);
          } else { window.location.href = checkout; }
        })
        .catch(function () { buy.disabled = false; buy.textContent = label; alert(buy.getAttribute('data-err')); });
    });
  });

  /* ---- tint demo ---- */
  var tint = root.querySelector('[data-vco-tint]');
  if (tint) {
    var range = tint.querySelector('[data-vco-tint-range]'), img = tint.querySelector('[data-vco-tint-img]'), now = tint.querySelector('[data-vco-tint-now]');
    var btns = tint.querySelectorAll('[data-vco-tint-step]'), ats = [0, 33, 66, 100];
    function renderTint() {
      var v = parseInt(range.value, 10), idx = 0;
      for (var i = 0; i < ats.length; i++) if (v >= ats[i]) idx = i;
      if (img) img.style.filter = 'brightness(' + (1 - (v / 100) * 0.45) + ')';
      btns.forEach(function (b, i) { b.classList.toggle('is-on', i === idx); b.setAttribute('aria-pressed', i === idx ? 'true' : 'false'); });
      var b = btns[idx]; now.textContent = 'S' + idx + ' · ' + b.getAttribute('data-label') + ' – ' + b.getAttribute('data-note');
    }
    range.addEventListener('input', renderTint);
    btns.forEach(function (b, i) { b.addEventListener('click', function () { range.value = ats[i]; renderTint(); }); });
    renderTint();
  }

  /* ---- variant showcase ---- */
  var vs = root.querySelector('[data-vco-vshow]');
  if (vs) {
    var vimg = vs.querySelector('[data-vco-vimg]'), vname = vs.querySelector('[data-vco-vname]');
    var thumbs = vs.querySelectorAll('[data-vco-vthumb]');
    function pickV(b) {
      thumbs.forEach(function (t) { t.setAttribute('aria-checked', t === b ? 'true' : 'false'); });
      vimg.src = b.getAttribute('data-img'); vimg.alt = b.getAttribute('data-name'); vname.textContent = b.getAttribute('data-name');
      vs.querySelector('[data-vco-vframe]').textContent = b.getAttribute('data-frame');
      vs.querySelector('[data-vco-vlens]').textContent = b.getAttribute('data-lens');
      vs.querySelector('[data-vco-vcat]').textContent = b.getAttribute('data-cat');
    }
    thumbs.forEach(function (b) { b.addEventListener('click', function () { pickV(b); }); });
    if (thumbs[0]) pickV(thumbs[0]);
  }

  /* ---- UGC slider ---- */
  var ugc = root.querySelector('[data-vco-ugc]');
  if (ugc) {
    var cnt = root.querySelector('[data-vco-ugc-count]'), figs = ugc.querySelectorAll('figure');
    function upd() {
      var w = figs[0].getBoundingClientRect().width + 12, i = Math.round(ugc.scrollLeft / w) + 1;
      if (cnt) cnt.textContent = pad(Math.min(i, figs.length)) + ' / ' + pad(figs.length);
    }
    ugc.addEventListener('scroll', upd, { passive: true }); upd();
    var step = function (dir) { ugc.scrollBy({ left: dir * (figs[0].getBoundingClientRect().width + 12), behavior: 'smooth' }); };
    root.querySelector('[data-vco-ugc-prev]').addEventListener('click', function () { step(-1); });
    root.querySelector('[data-vco-ugc-next]').addEventListener('click', function () { step(1); });
  }
})();
