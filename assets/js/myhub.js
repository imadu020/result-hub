/* Result Hub — My Hub (Wave 4).
   Device-only saved state: favourite boards + exam/session ("My Boards"),
   a personal download checklist, and which notification pages have been
   opened (for the per-board progress line). Everything lives in this browser's
   localStorage — no account, no sign-up, nothing is sent anywhere.
   Result Hub never hosts results: the finder routes to notification
   pages and to each board's official website, where results are checked. */
(function () {
  "use strict";
  var MB_KEY = "rh_myboards_v1";
  var CL_KEY = "rh_checklist_v1";
  var SEEN_KEY = "rh_seen_v1";

  function load(key, fallback) {
    try {
      var v = JSON.parse(localStorage.getItem(key));
      return v && typeof v === "object" ? v : fallback;
    } catch (e) { return fallback; }
  }
  function save(key, val) {
    try { localStorage.setItem(key, JSON.stringify(val)); } catch (e) {}
  }
  function esc(s) {
    return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }

  /* ------------------------------------------- Notifications opened (seen)
     Opening a notification page records its slug on this device only. The
     My Boards progress line counts these against the board's listed
     notifications — nothing else is inferred or estimated. */
  function markSeen() {
    var m = /^\/notifications\/([a-z0-9-]+)\/?$/.exec(location.pathname);
    if (!m) return;
    var seen = load(SEEN_KEY, { slugs: [] });
    if (!Array.isArray(seen.slugs)) seen.slugs = [];
    if (seen.slugs.indexOf(m[1]) === -1) {
      seen.slugs.push(m[1]);
      save(SEEN_KEY, seen);
    }
  }

  function siteData() {
    var el = document.getElementById("rh-data");
    if (!el) return null;
    try { return JSON.parse(el.textContent); } catch (e) { return null; }
  }

  /* One honest progress line per saved board, built ONLY from state this
     browser actually tracks: papers of that board in the download list
     (added vs ticked) and that board's notification pages opened. */
  function boardProgress(slug, data) {
    var cl = load(CL_KEY, { items: [], done: [] });
    if (!Array.isArray(cl.items)) cl.items = [];
    if (!Array.isArray(cl.done)) cl.done = [];
    var seen = load(SEEN_KEY, { slugs: [] });
    if (!Array.isArray(seen.slugs)) seen.slugs = [];
    var paperBoards = data.paperBoards || [];
    var added = 0, ticked = 0;
    cl.items.forEach(function (x) {
      var m = /^paper-(\d+)$/.exec(x.id);
      if (m && paperBoards[Number(m[1])] === slug) {
        added++;
        if (cl.done.indexOf(x.id) !== -1) ticked++;
      }
    });
    var papersPart = added
      ? ticked + " of " + added + " paper" + (added === 1 ? "" : "s") + " ticked"
      : "no papers in your list yet";
    var total = 0, seenCount = 0;
    (data.notifs || []).forEach(function (n) {
      if (n.board === slug) {
        total++;
        if (seen.slugs.indexOf(n.slug) !== -1) seenCount++;
      }
    });
    var notifPart;
    if (!total) notifPart = "no notifications listed for this board yet";
    else if (seenCount >= total) notifPart = "notifications up to date";
    else notifPart = seenCount + " of " + total + " notifications opened";
    return papersPart + " · " + notifPart;
  }

  /* ---------------------------------------------------------- My Boards */
  var mb = load(MB_KEY, { boards: [], exam: "", session: "" });
  if (!Array.isArray(mb.boards)) mb.boards = [];

  function boardSaved(slug) { return mb.boards.indexOf(slug) !== -1; }

  function paintSaveButtons() {
    document.querySelectorAll("[data-save-board]").forEach(function (btn) {
      var on = boardSaved(btn.getAttribute("data-save-board"));
      btn.textContent = on ? "★ Saved to My Boards — tap to remove" : "☆ Save to My Boards";
      btn.setAttribute("aria-pressed", on ? "true" : "false");
      btn.classList.toggle("on", on);
    });
  }

  function renderMyBoards() {
    document.querySelectorAll("[data-myboards]").forEach(function (panel) {
      var names = {};
      var dataEl = document.getElementById("rh-data");
      var boards = [];
      if (dataEl) {
        try { boards = JSON.parse(dataEl.textContent).boards || []; } catch ( e) {}
      }
      boards.forEach(function (b) { names[b.slug] = b.name; });
      // Fall back to names carried on the save buttons of this page.
      document.querySelectorAll("[data-save-board][data-board-name]").forEach(function (btn) {
        names[btn.getAttribute("data-save-board")] = btn.getAttribute("data-board-name");
      });
      var list = panel.querySelector("[data-mb-list]");
      if (!list) return;
      if (!mb.boards.length) {
        list.innerHTML = '<p class="small">No boards saved yet. Tap “☆ Save to My Boards” on any board and it will stay pinned here — on this device only, no account needed.</p>';
      } else {
        list.innerHTML = mb.boards.map(function (slug) {
          var label = names[slug] || slug;
          return '<span class="mb-chip"><a href="/boards/' + esc(slug) + '/">' + esc(label) + "</a>" +
            '<button type="button" class="mb-x" data-mb-remove="' + esc(slug) + '" aria-label="Remove ' + esc(label) + '">×</button></span>';
        }).join("");
      }
      var progHost = panel.querySelector("[data-mb-progress-list]");
      if (progHost) {
        var data = siteData();
        if (!mb.boards.length || !data) {
          progHost.innerHTML = "";
        } else {
          progHost.innerHTML = mb.boards.map(function (slug) {
            return '<p class="mb-progress" data-mb-progress="' + esc(slug) + '"><strong>' +
              esc(names[slug] || slug) + "</strong> — " + esc(boardProgress(slug, data)) + "</p>";
          }).join("");
        }
      }
      var exam = panel.querySelector("[data-mb-exam]");
      var sess = panel.querySelector("[data-mb-session]");
      if (exam) exam.value = mb.exam || "";
      if (sess) sess.value = mb.session || "";
    });
  }

  document.addEventListener("click", function (ev) {
    var saveBtn = ev.target.closest("[data-save-board]");
    if (saveBtn) {
      ev.preventDefault();
      var slug = saveBtn.getAttribute("data-save-board");
      var i = mb.boards.indexOf(slug);
      if (i === -1) mb.boards.push(slug); else mb.boards.splice(i, 1);
      save(MB_KEY, mb);
      paintSaveButtons();
      renderMyBoards();
      return;
    }
    var rm = ev.target.closest("[data-mb-remove]");
    if (rm) {
      var j = mb.boards.indexOf(rm.getAttribute("data-mb-remove"));
      if (j !== -1) mb.boards.splice(j, 1);
      save(MB_KEY, mb);
      paintSaveButtons();
      renderMyBoards();
      return;
    }
    var addBtn = ev.target.closest("[data-add-item]");
    if (addBtn) {
      toggleChecklistItem({
        id: addBtn.getAttribute("data-add-item"),
        label: addBtn.getAttribute("data-item-label") || addBtn.getAttribute("data-add-item"),
        href: addBtn.getAttribute("data-item-href") || "#",
        kind: addBtn.getAttribute("data-item-kind") || "Download"
      });
      paintAddButtons();
      renderChecklist();
      renderMyBoards();
    }
  });
  document.addEventListener("change", function (ev) {
    if (ev.target.matches("[data-mb-exam]")) { mb.exam = ev.target.value; save(MB_KEY, mb); }
    if (ev.target.matches("[data-mb-session]")) { mb.session = ev.target.value; save(MB_KEY, mb); }
    var box = ev.target.closest("[data-cl-done]");
    if (box) {
      var cl = load(CL_KEY, { items: [], done: [] });
      var id = box.getAttribute("data-cl-done");
      var i = cl.done.indexOf(id);
      if (box.checked && i === -1) cl.done.push(id);
      if (!box.checked && i !== -1) cl.done.splice(i, 1);
      save(CL_KEY, cl);
      renderChecklist();
      renderMyBoards();
    }
  });

  /* ------------------------------------------------- Download checklist */
  function toggleChecklistItem(item) {
    var cl = load(CL_KEY, { items: [], done: [] });
    var i = cl.items.findIndex(function (x) { return x.id === item.id; });
    if (i === -1) cl.items.push(item);
    else {
      cl.items.splice(i, 1);
      var d = cl.done.indexOf(item.id);
      if (d !== -1) cl.done.splice(d, 1);
    }
    save(CL_KEY, cl);
  }
  function paintAddButtons() {
    var cl = load(CL_KEY, { items: [], done: [] });
    var ids = {};
    cl.items.forEach(function (x) { ids[x.id] = true; });
    document.querySelectorAll("[data-add-item]").forEach(function (btn) {
      var on = !!ids[btn.getAttribute("data-add-item")];
      btn.textContent = on ? "✓ In my download list — tap to remove" : "＋ Add to my download list";
      btn.setAttribute("aria-pressed", on ? "true" : "false");
      btn.classList.toggle("on", on);
    });
  }
  function renderChecklist() {
    document.querySelectorAll("[data-checklist]").forEach(function (panel) {
      var cl = load(CL_KEY, { items: [], done: [] });
      var host = panel.querySelector("[data-cl-list]");
      var prog = panel.querySelector("[data-cl-progress]");
      if (!host) return;
      if (!cl.items.length) {
        host.innerHTML = '<p class="small">Your list is empty. Add past papers and study PDFs as you browse and tick them off as you download them. The list lives only in this browser.</p>';
        if (prog) prog.textContent = "";
        return;
      }
      host.innerHTML = cl.items.map(function (x) {
        var done = cl.done.indexOf(x.id) !== -1;
        var ext = /^https?:\/\//.test(x.href) ? ' target="_blank" rel="noopener"' : "";
        return '<li class="cl-item' + (done ? " done" : "") + '">' +
          '<label><input type="checkbox" data-cl-done="' + esc(x.id) + '"' + (done ? " checked" : "") + "> " + esc(x.label) + "</label>" +
          '<a class="cl-go" href="' + esc(x.href) + '"' + ext + ">" + esc(x.kind) + " →</a></li>";
      }).join("");
      if (prog) {
        var n = cl.items.filter(function (x) { return cl.done.indexOf(x.id) !== -1; }).length;
        prog.textContent = n + " of " + cl.items.length + " downloaded — saved on this device only.";
      }
    });
  }
  document.addEventListener("click", function (ev) {
    var rm = ev.target.closest("[data-cl-remove]");
    if (rm) {
      toggleChecklistItem({ id: rm.getAttribute("data-cl-remove") });
      paintAddButtons();
      renderChecklist();
      renderMyBoards();
    }
  });

  /* ---------------------------------------------- Result watch countdown
     The date in data-countdown-to is copied at build time from the board's
     own published notice — the only dates ever counted down to. */
  function initCountdowns() {
    document.querySelectorAll("[data-countdown-to]").forEach(function (el) {
      var target = new Date(el.getAttribute("data-countdown-to") + "T00:00:00");
      if (isNaN(target.getTime())) return;
      var now = new Date();
      now.setHours(0, 0, 0, 0);
      var days = Math.round((target - now) / 86400000);
      var label = el.getAttribute("data-date-label") || el.getAttribute("data-countdown-to");
      if (days > 1) el.textContent = "In " + days + " days — " + label;
      else if (days === 1) el.textContent = "Tomorrow — " + label;
      else if (days === 0) el.textContent = "Today — " + label;
      else el.textContent = "The date stated in this notice has passed — see the official board site for the board's latest notice";
    });
  }

  /* ------------------------------------------------------------ Finder */
  function initFinder() {
    var form = document.getElementById("rh-finder");
    var dataEl = document.getElementById("rh-data");
    if (!form || !dataEl) return;
    var data;
    try { data = JSON.parse(dataEl.textContent); } catch (e) { return; }
    var boardSel = form.querySelector("[data-finder-board]");
    var needSel = form.querySelector("[data-finder-need]");
    var out = document.getElementById("rh-finder-result");
    var bySlug = {};
    data.boards.forEach(function (b) { bySlug[b.slug] = b; });

    function run() {
      var slug = boardSel.value;
      var need = needSel.value;
      if (!slug) {
        out.innerHTML = '<p class="small">Pick your board above — your route appears here instantly. No sign-up, nothing to submit.</p>';
        return;
      }
      var b = bySlug[slug];
      var html = "";
      if (need === "official") {
        html = "<p><strong>" + esc(b.name) + "</strong> — results are checked on the board's own website, never here.</p>" +
          '<p><a class="btn" href="' + esc(b.official) + '" target="_blank" rel="noopener">Open the official board site →</a> ' +
          '<a class="btn dark" href="/boards/' + esc(slug) + '/">Board page →</a></p>';
      } else if (need === "papers") {
        var count = (data.paperCounts || {})[slug] || 0;
        html = count
          ? "<p><strong>" + esc(b.name) + "</strong> has " + count + " officially sourced paper" + (count === 1 ? "" : "s") + " listed so far.</p>" +
            '<p><a class="btn" href="/boards/' + esc(slug) + '/">See its papers →</a> <a class="btn dark" href="/past-papers/">Full papers library →</a></p>'
          : "<p><strong>" + esc(b.name) + "</strong> has no paper sourced from its official site yet — the slot stays empty rather than filled with a copy. The library shows every open slot honestly.</p>" +
            '<p><a class="btn" href="/past-papers/">Open the papers library →</a></p>';
      } else {
        var hits = data.notifs.filter(function (n) {
          return n.board === slug && (!need || n.type === need);
        }).slice(0, 3);
        if (hits.length) {
          html = "<p><strong>" + esc(b.name) + "</strong> — latest verified " + (need ? esc(need.toLowerCase()) + " " : "") + "notice" + (hits.length === 1 ? "" : "s") + ":</p>" +
            hits.map(function (n) {
              return '<p class="finder-hit"><a href="/notifications/' + esc(n.slug) + '/">' + esc(n.title) + "</a>" +
                '<span class="small"> · ' + esc(n.type) + (n.announced ? " · Announced: " + esc(n.announced) : "") + "</span></p>";
            }).join("") +
            '<p><a class="btn" href="/boards/' + esc(slug) + '/">All ' + esc(b.name) + " notices →</a></p>";
        } else {
          html = "<p>No verified " + (need ? esc(need.toLowerCase()) + " " : "") + "notice from <strong>" + esc(b.name) + "</strong> is listed yet. Boards publish on their own schedule — the official site is the final word.</p>" +
            '<p><a class="btn" href="/boards/' + esc(slug) + '/">Board page →</a> ' +
            '<a class="btn dark" href="' + esc(b.official) + '" target="_blank" rel="noopener">Official site →</a></p>';
        }
      }
      out.innerHTML = html;
    }
    boardSel.addEventListener("change", run);
    needSel.addEventListener("change", run);
    run();
  }

  /* Search/filter bars (notifications + past papers indexes): filters
     the already-rendered cards/rows on this device only. */
  function initFilters() {
    var q = document.querySelector("[data-filter-q]");
    var list = document.querySelector("[data-filter-list]");
    if (!q || !list) return;
    var typeSel = document.querySelector("[data-filter-type]");
    var count = document.querySelector("[data-filter-count]");
    var empty = document.querySelector("[data-filter-empty]");
    var items = Array.prototype.slice.call(
      list.querySelectorAll("[data-search]"));
    var total = items.length;
    function run() {
      var syn = { maths: "math", matric: "ssc", inter: "hssc" };
      var terms = q.value.trim().toLowerCase().split(/\s+/).filter(Boolean)
        .map(function (t) { return syn[t] || t; });
      var type = typeSel ? typeSel.value : "";
      var shown = 0;
      items.forEach(function (el) {
        var hay = el.getAttribute("data-search");
        var ok = terms.every(function (t) { return hay.indexOf(t) !== -1; }) &&
                 (!type || el.getAttribute("data-type") === type);
        el.style.display = ok ? "" : "none";
        if (ok) shown++;
      });
      list.querySelectorAll("[data-filter-section]").forEach(function (sec) {
        var any = Array.prototype.some.call(
          sec.querySelectorAll("[data-search]"),
          function (el) { return el.style.display !== "none"; });
        sec.style.display = any ? "" : "none";
      });
      if (count) count.textContent = "Showing " + shown + " of " + total + ".";
      if (empty) empty.hidden = shown !== 0;
    }
    q.addEventListener("input", run);
    if (typeSel) typeSel.addEventListener("change", run);
  }

  function init() {
    initFilters();
    markSeen();
    paintSaveButtons();
    renderMyBoards();
    paintAddButtons();
    renderChecklist();
    initCountdowns();
    initFinder();
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();
