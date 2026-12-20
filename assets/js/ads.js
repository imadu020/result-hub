/* Result Hub — ad loader.
   Adsterra website 6270532 (registered 11 Dec 2026, Approved).
   Exactly ONE ad per page (20 Dec 2026): the Native unit after the
   first useful block / finder. The former 728x90 + 300x250 banners
   and the Smartlink (footer "Sponsored" + study-PDF download hook)
   were removed. No popunder, no social bar — ever. Ads are never
   styled to look like official board content, and never sit between
   a student and the official board link they came for. */
window.ADS_CONFIG = {
  slots: {
    "native": "<script async fetchpriority=\"high\" data-cfasync=\"false\" src=\"https://bauval.org/21/1843ea7a399d05a4fb869493f64a9734/invoke.js\"></script><div id=\"container-1843ea7a399d05a4fb869493f64a9734\"></div>"
  }
};
(function () {
  var cfg = window.ADS_CONFIG || { slots: {} };
  function filled(el) {
    var ok = false;
    el.querySelectorAll("iframe").forEach(function (f) {
      if (f.offsetHeight > 0) ok = true;
    });
    if (!ok) {
      el.querySelectorAll("[id^='container-']").forEach(function (c) {
        if (c.childElementCount > 0 && c.offsetHeight > 0) ok = true;
      });
    }
    return ok;
  }
  function watch(slot) {
    var tries = 0;
    var t = setInterval(function () {
      tries++;
      if (filled(slot)) {
        /* Label only on confirmed fill — never an empty labelled box. */
        if (!slot.querySelector(".ad-label")) {
          var label = document.createElement("div");
          label.className = "ad-label";
          label.textContent = "Advertisement";
          slot.insertBefore(label, slot.firstChild);
        }
        slot.classList.add("filled");
        clearInterval(t);
      } else if (tries >= 40) { /* 20s: unfilled slot collapses away */
        clearInterval(t);
        slot.remove();
      }
    }, 500);
  }
  function run() {
    document.querySelectorAll(".ad-slot[data-slot]").forEach(function (slot) {
      var code = cfg.slots[slot.getAttribute("data-slot")];
      if (!code) { slot.remove(); return; }
      var box = document.createElement("div");
      box.innerHTML = code;
      slot.appendChild(box);
      box.querySelectorAll("script").forEach(function (old) {
        var s = document.createElement("script");
        for (var i = 0; i < old.attributes.length; i++) {
          s.setAttribute(old.attributes[i].name, old.attributes[i].value);
        }
        s.textContent = old.textContent;
        old.replaceWith(s);
      });
      watch(slot);
    });
  }
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", run);
  } else { run(); }
})();
