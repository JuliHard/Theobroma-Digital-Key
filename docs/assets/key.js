// Step-by-step mode: show only the couplet named in the URL hash (#c1, #c2 ...).
// "Show the whole key" shows every couplet (also the no-JavaScript and print view).
(function () {
  var body = document.body, btn = document.getElementById('mode');
  var whole = false;
  function show() {
    var id = (location.hash || '#c1').slice(1);
    var target = document.getElementById(id) || document.getElementById('c1');
    document.querySelectorAll('.couplet').forEach(function (c) { c.classList.toggle('current', c === target); });
    body.classList.toggle('stepmode', !whole);
    btn.textContent = whole ? 'Step through one couplet at a time' : 'Show the whole key';
    if (!whole) window.scrollTo(0, 0);
  }
  btn.addEventListener('click', function () { whole = !whole; show(); });
  window.addEventListener('hashchange', function () { whole = false; show(); });
  show();
})();
