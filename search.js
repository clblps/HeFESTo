
(function () {
  var INDEX = null, sel = -1, hits = [];

  function load() {
    if (INDEX) return Promise.resolve(INDEX);
    INDEX = window.SEARCH_INDEX || [];
    return Promise.resolve(INDEX);
  }

  function tokens(s) {
    return s.toLowerCase().split(/[^a-z0-9_.]+/).filter(function (t) { return t.length > 1; });
  }

  function score(rec, qs) {
    var s = 0;
    for (var i = 0; i < qs.length; i++) {
      var q = qs[i];
      if (rec.t.indexOf(q) !== -1) s += 40;
      if (rec.h.indexOf(q) !== -1) s += 12;
      if (rec.d.indexOf(q) !== -1) s += 8;
      var n = rec.b.split(q).length - 1;
      if (n) s += Math.min(n, 6);
      else if (rec.t.indexOf(q) === -1 && rec.h.indexOf(q) === -1 && rec.d.indexOf(q) === -1)
        return 0;
    }
    return s;
  }

  function snippet(rec, q) {
    var i = rec.b.indexOf(q);
    if (i === -1) return rec.d.slice(0, 120);
    var a = Math.max(0, i - 45), b = Math.min(rec.b.length, i + 85);
    return (a ? '…' : '') + rec.b.slice(a, b).trim() + (b < rec.b.length ? '…' : '');
  }

  function esc(s) {
    return s.replace(/[&<>]/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;' }[c];
    });
  }

  function render(box, q) {
    if (!hits.length) {
      box.innerHTML = '<div class="sr-empty">No matches for “' + esc(q) + '”</div>';
      box.classList.add('open');
      return;
    }
    box.innerHTML = hits.map(function (h, i) {
      return '<a class="sr' + (i === sel ? ' on' : '') + '" role="option" href="' + h.u + '">' +
             '<span class="sr-t">' + esc(h.t) + '</span>' +
             '<span class="sr-s">' + esc(h.s) + '</span></a>';
    }).join('');
    box.classList.add('open');
  }

  function init() {
    var input = document.getElementById('q');
    var box = document.getElementById('results');
    if (!input || !box) return;

    function close() {
      box.classList.remove('open');
      input.setAttribute('aria-expanded', 'false');
      sel = -1;
    }

    function run() {
      var q = input.value.trim();
      if (q.length < 2) { close(); return; }
      load().then(function (idx) {
        var qs = tokens(q);
        if (!qs.length) { close(); return; }
        hits = idx.map(function (rec) { return { rec: rec, sc: score(rec, qs) }; })
                  .filter(function (x) { return x.sc > 0; })
                  .sort(function (a, b) { return b.sc - a.sc; })
                  .slice(0, 8)
                  .map(function (x) {
                    return { u: x.rec.u, t: x.rec.T, s: snippet(x.rec, qs[0]) };
                  });
        sel = -1;
        input.setAttribute('aria-expanded', 'true');
        render(box, q);
      });
    }

    input.addEventListener('input', run);
    input.addEventListener('focus', function () { if (input.value.trim().length > 1) run(); });

    input.addEventListener('keydown', function (e) {
      if (e.key === 'Escape') { close(); input.blur(); return; }
      if (!box.classList.contains('open') || !hits.length) return;
      if (e.key === 'ArrowDown') { e.preventDefault(); sel = (sel + 1) % hits.length; }
      else if (e.key === 'ArrowUp') { e.preventDefault(); sel = (sel - 1 + hits.length) % hits.length; }
      else if (e.key === 'Enter' && sel >= 0) { e.preventDefault(); location.href = hits[sel].u; return; }
      else return;
      render(box, input.value);
      var on = box.querySelector('.sr.on');
      if (on) on.scrollIntoView({ block: 'nearest' });
    });

    document.addEventListener('click', function (e) {
      if (!box.contains(e.target) && e.target !== input) close();
    });

    document.addEventListener('keydown', function (e) {
      if (e.key === '/' && document.activeElement !== input &&
          !/^(INPUT|TEXTAREA|SELECT)$/.test(document.activeElement.tagName)) {
        e.preventDefault();
        input.focus();
      }
    });
  }

  if (document.readyState === 'loading')
    document.addEventListener('DOMContentLoaded', init);
  else init();
})();

// Tabs: each <div class="tab-start" data-title="..."> opens a panel that runs to the next
// marker; one panel is shown at a time. A link to a heading inside a hidden panel opens it.
(function(){
  var starts = document.querySelectorAll('main .tab-start');
  if (!starts.length) return;
  var bar = document.createElement('div'); bar.className = 'tabbar';
  starts[0].parentNode.insertBefore(bar, starts[0]);
  var panels = [];
  function show(i){
    panels.forEach(function(p, k){ p.hidden = (k !== i); bar.children[k].classList.toggle('on', k === i); });
  }
  Array.prototype.forEach.call(starts, function(s){
    var p = document.createElement('div'); p.className = 'tabpanel';
    var n = s.nextSibling;
    while (n && !(n.nodeType === 1 && (n.classList.contains('tab-start') || n.classList.contains('tab-end')))) {
      var next = n.nextSibling; p.appendChild(n); n = next;
    }
    s.parentNode.insertBefore(p, s);
    var b = document.createElement('button'); b.type = 'button';
    b.textContent = s.getAttribute('data-title');
    var i = panels.length;
    b.addEventListener('click', function(){ show(i); });
    bar.appendChild(b); panels.push(p); s.parentNode.removeChild(s);
  });
  function fromHash(){
    var id = decodeURIComponent(location.hash.slice(1)); if (!id) return false;
    var el = document.getElementById(id); if (!el) return false;
    for (var k = 0; k < panels.length; k++) {
      if (panels[k].contains(el)) { show(k); el.scrollIntoView(); return true; }
    }
    return false;
  }
  var first = 0, plat = (navigator.platform || '') + ' ' + (navigator.userAgent || '');
  for (var k = 0; k < bar.children.length; k++) {
    var t = bar.children[k].textContent;
    if ((/Win/.test(plat) && t === 'Windows') || (/Linux/.test(plat) && !/Android/.test(plat) && t === 'Linux')) first = k;
  }
  show(first); fromHash();
  window.addEventListener('hashchange', fromHash);
})();
