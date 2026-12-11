/* Result Hub — ad loader (fleet pattern).
   Adsterra website 6270532 (registered 11 Dec 2026, Approved) — the site's
   own invoke keys are pasted into ADS_CONFIG below exactly like sibling sites.
   page-top = 728x90 banner · in-content = 300x250 banner ·
   page-bottom = 300x250 banner + Native banner.
   Slots are labelled "Advertisement" when filled and are never styled to
   look like official board content. No popunder, no social bar — ever.
   Empty slots remove themselves. */
window.ADS_CONFIG = {
  slots: {
    "page-top": "<script>atOptions={'key':'67589172cd0b1491b60bd8261dde6449','format':'iframe','height':90,'width':728,'params':{}};</script><script data-cfasync=\"false\" src=\"https://bauval.org/22/67589172cd0b1491b60bd8261dde6449/invoke.js\"></script>",
    "in-content": "<script>atOptions={'key':'71c67b49196b68b46a117c24154d7d8c','format':'iframe','height':250,'width':300,'params':{}};</script><script data-cfasync=\"false\" src=\"https://bauval.org/22/71c67b49196b68b46a117c24154d7d8c/invoke.js\"></script>",
    "page-bottom": "<script>atOptions={'key':'71c67b49196b68b46a117c24154d7d8c','format':'iframe','height':250,'width':300,'params':{}};</script><script data-cfasync=\"false\" src=\"https://bauval.org/22/71c67b49196b68b46a117c24154d7d8c/invoke.js\"></script><script async fetchpriority=\"high\" data-cfasync=\"false\" src=\"https://bauval.org/21/1843ea7a399d05a4fb869493f64a9734/invoke.js\"></script><div id=\"container-1843ea7a399d05a4fb869493f64a9734\"></div>"
  },
  /* Smartlink (placement 32792884) — genuine-download hook only: the site's
     own study PDFs under /assets/study/. Once per session, new tab, and the
     download itself is never blocked or delayed. External official-board
     links are NOT hooked. */
  smartlink: "https://araplhn.org/4/0ea3f7f35358126b13ede44aab41ec8c"
};
(function () {
  var cfg = window.ADS_CONFIG || { slots: {} };
  function fill(slot) {
    var code = cfg.slots[slot.getAttribute("data-slot")];
    if (!code) return false;
    var label = document.createElement("div");
    label.className = "ad-label";
    label.textContent = "Advertisement";
    slot.appendChild(label);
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
    slot.classList.add("filled");
    return true;
  }
  function run() {
    document.querySelectorAll(".ad-slot[data-slot]").forEach(function (slot) {
      if (!fill(slot)) {
        setTimeout(function () { slot.remove(); }, 4500);
      }
    });
  }
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", run);
  } else { run(); }

  /* Smartlink on genuine own-downloads only (study PDFs this site serves).
     Delegated so checklist-rendered PDF links are covered too. The click is
     never prevented — the PDF opens/downloads exactly as before. */
  if (cfg.smartlink) {
    document.addEventListener("click", function (e) {
      var a = e.target && e.target.closest ? e.target.closest("a[href]") : null;
      if (!a) return;
      var path;
      try { path = new URL(a.href, window.location.href).pathname; }
      catch (err) { return; }
      if (path.indexOf("/assets/study/") !== 0 || !/\.pdf$/i.test(path)) return;
      try {
        if (window.sessionStorage.getItem("rh-smartlink")) return;
        window.sessionStorage.setItem("rh-smartlink", "1");
      } catch (err) { /* storage unavailable: still open once per click */ }
      window.open(cfg.smartlink, "_blank", "noopener");
    });
  }
})();
