/* Result Hub — My Hub (Wave 4).
   Device-only saved state: favourite boards + exam/session ("My Boards")
   and a personal download checklist. Everything lives in this browser's
   localStorage — no account, no sign-up, nothing is sent anywhere.
   Result Hub never hosts results: the finder routes to notification
   pages and to each board's official website, where results are checked. */
(function () {
  "use strict";
  var MB_KEY = "rh_myboards_v1";
  var CL_KEY = "rh_checklist_v1";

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
    }
  });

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

  function init() {
    paintSaveButtons();
    renderMyBoards();
    paintAddButtons();
    renderChecklist();
    initFinder();
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();
