// The theme chooser in the footer: auto (the device's, as without JavaScript), light, or dark, kept in this browser.
// It turns the stylesheet's dark rule on or off. It loads in the head, after the stylesheet, so a page never flashes the
// other theme. The website of Faya Games does the same (THEME_SCRIPT in togetherings-org.github.io's build_hub.py).
(function () {
  "use strict";
  var KEY = "theme", dark = [];
  function each(list, use) { Array.prototype.forEach.call(list || [], use); }
  each(document.styleSheets, function (sheet) {
    try {
      each(sheet.cssRules, function (rule) {
        if (rule.media && /prefers-color-scheme: *dark/.test(rule.media.mediaText)) dark.push([rule, rule.media.mediaText]);
      });
    } catch (e) { /* opened from a folder, some browsers don't let it be read: the page keeps the device's theme */ }
  });
  function saved() {
    try { return localStorage.getItem(KEY) || "auto"; } catch (e) { return "auto"; }
  }
  function show(theme) {
    dark.forEach(function (d) { d[0].media.mediaText = theme === "dark" ? "all" : theme === "light" ? "not all" : d[1]; });
  }
  show(saved());

  document.addEventListener("DOMContentLoaded", function () {
    var select = document.getElementById("theme");
    function update() { select.value = saved(); if (!select.value) select.value = "auto"; show(select.value); }
    if (!dark.length) return;
    update();
    select.parentNode.hidden = false;
    select.addEventListener("change", function () {
      show(select.value);
      try {
        if (select.value === "auto") localStorage.removeItem(KEY); else localStorage.setItem(KEY, select.value);
      } catch (e) { /* not kept, but this page still changes */ }
    });
    // Changed in another tab, or on the page someone came back from.
    window.addEventListener("storage", update);
    window.addEventListener("pageshow", function (e) { if (e.persisted) update(); });
  });
})();
