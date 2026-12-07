(function () {
  var M = window.MATRIX, form = document.getElementById('mform'), res = document.getElementById('result');
  M.chars.forEach(function (c) {
    var fs = document.createElement('fieldset');
    fs.innerHTML = '<legend>' + c.name + ' <a href="characters.html#' + c.anchor + '">what is this?</a></legend>' +
      c.states.map(function (s, i) {
        return '<label><input type="checkbox" name="' + c.id + '" value="' + s + '"> ' + s + '</label>';
      }).join('');
    form.appendChild(fs);
  });
  function update() {
    var sel = {};
    form.querySelectorAll('input:checked').forEach(function (i) { (sel[i.name] = sel[i.name] || []).push(i.value); });
    var rows = Object.keys(M.groups).map(function (g) {
      var G = M.groups[g], why = [];
      Object.keys(sel).forEach(function (c) {
        var st = G.states[c];
        if (st == null) return;                       // not stated for this group: never excludes
        var ok = sel[c].some(function (v) { return st.indexOf(v) >= 0; });
        if (!ok) why.push(M.chars.find(function (x) { return x.id === c; }).name + ': ' + st.join(' / '));
      });
      return { g: g, G: G, why: why };
    });
    rows.sort(function (a, b) { return a.why.length - b.why.length; });
    var left = rows.filter(function (r) { return !r.why.length; });
    res.innerHTML = '<h2>' + left.length + ' of ' + rows.length + ' groups remain</h2>' + rows.map(function (r) {
      var sp = r.G.species.map(function (s) { return '<li><a href="species/' + s[0] + '.html"><i>' + s[1] + '</i></a></li>'; }).join('');
      return '<div class="res-group' + (r.why.length ? ' out' : '') + '"><a href="groups/' + r.g + '.html">' + r.G.name + '</a> (' + r.G.n + ' sp.)' +
        (r.why.length ? '<div class="why">conflicts: ' + r.why.join('; ') + '</div>' : (left.length <= 2 ? '<ul>' + sp + '</ul>' : '')) + '</div>';
    }).join('');
  }
  form.addEventListener('change', update);
  document.getElementById('reset').addEventListener('click', function () { form.reset(); update(); });
  update();
})();
