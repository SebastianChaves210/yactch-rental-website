/* Page behavior for /review. The draft engine and the copy live in their own files. */
(function () {
  var COPY = window.MYC_REVIEW_COPY && window.MYC_REVIEW_COPY.en;
  var ENG = window.MycReview;
  if (!COPY || !ENG) return;

  var ui = COPY.ui;
  var params = ENG.readQuery(window.location.search);
  var selected = {};
  params.chips.forEach(function (id) { selected[id] = true; });
  var seen = ENG.loadSeen();
  var reduce = false;
  try {
    reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  } catch (e) {}

  function setText(id, text) {
    var el = document.getElementById(id);
    if (el) el.textContent = text;
  }

  setText("eyebrow", ui.eyebrow);
  setText("greet", params.name ? ui.greetNamed.split("{name}").join(params.name) : ui.greetPlain);
  setText("lede", ui.lede);
  setText("love-h", ui.loveTitle);
  setText("love-hint", ui.loveHint);
  setText("note-label", ui.noteLabel);
  setText("draft-h", ui.draftTitle);
  setText("edit-note", ui.editNote);
  setText("post-hint", ui.postHint);
  setText("post-note", ui.reassurance);
  setText("skip", ui.skip);
  setText("noscript-note", ui.noscript);

  var note = document.getElementById("note");
  if (note) note.setAttribute("placeholder", ui.notePlaceholder);

  var copyBtn = document.getElementById("copy");
  var anotherBtn = document.getElementById("another");
  var postLink = document.getElementById("post");
  if (copyBtn) copyBtn.textContent = ui.copy;
  if (anotherBtn) anotherBtn.textContent = ui.another;
  if (postLink) {
    postLink.textContent = ui.post;
    postLink.setAttribute("href", ENG.GOOGLE);
  }

  var group = document.getElementById("chips");
  COPY.chipOrder.forEach(function (id) {
    var spec = COPY.chips[id];
    if (!spec || !group) return;
    var btn = document.createElement("button");
    btn.type = "button";
    btn.className = "chip";
    btn.setAttribute("aria-pressed", selected[id] ? "true" : "false");
    var dot = document.createElement("span");
    dot.className = "chip-dot";
    dot.setAttribute("aria-hidden", "true");
    var label = document.createElement("span");
    label.textContent = spec.label;
    btn.appendChild(dot);
    btn.appendChild(label);
    btn.addEventListener("click", function () {
      selected[id] = !selected[id];
      btn.setAttribute("aria-pressed", selected[id] ? "true" : "false");
      reveal(true);
    });
    group.appendChild(btn);
  });

  var draft = document.getElementById("draft");
  var statusEl = document.getElementById("status");
  var noteTimer = 0;

  if (note) {
    note.addEventListener("input", function () {
      window.clearTimeout(noteTimer);
      noteTimer = window.setTimeout(function () { reveal(true); }, 550);
    });
  }

  function ctx() {
    var chips = [];
    COPY.chipOrder.forEach(function (id) {
      if (selected[id]) chips.push(id);
    });
    return {
      chips: chips,
      boat: params.boatName,
      captain: params.captain,
      note: note ? note.value : ""
    };
  }

  function say(message, failed) {
    if (!statusEl) return;
    statusEl.textContent = message || "";
    statusEl.classList.toggle("is-error", !!failed);
  }

  function paint(text, animate) {
    if (!draft) return;
    if (!animate || reduce || draft.value === text) {
      draft.value = text;
      draft.classList.remove("is-out");
      return;
    }
    draft.classList.add("is-out");
    window.setTimeout(function () {
      draft.value = text;
      draft.classList.remove("is-out");
    }, 180);
  }

  function reveal(animate) {
    var next = ENG.nextDraft(ctx(), seen);
    seen.add(next.id);
    ENG.remember(seen);
    paint(next.text, animate);
  }

  function copyFromField(field, text) {
    if (!field) return false;
    field.focus();
    field.setSelectionRange(0, text.length);
    try { return document.execCommand("copy"); } catch (e) { return false; }
  }

  function copyFromTemp(text) {
    var ta = document.createElement("textarea");
    ta.value = text;
    ta.setAttribute("readonly", "");
    ta.style.position = "fixed";
    ta.style.top = "0";
    ta.style.left = "0";
    ta.style.width = "1px";
    ta.style.height = "1px";
    ta.style.fontSize = "16px";
    ta.style.opacity = "0";
    document.body.appendChild(ta);
    ta.focus();
    ta.select();
    try { ta.setSelectionRange(0, text.length); } catch (e) {}
    var ok = false;
    try { ok = document.execCommand("copy"); } catch (e2) { ok = false; }
    document.body.removeChild(ta);
    return ok;
  }

  function copyNow(text) {
    var ok = false;
    try { ok = copyFromField(draft, text); } catch (e) { ok = false; }
    if (!ok) {
      try { ok = copyFromTemp(text); } catch (e2) { ok = false; }
    }
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(text).then(function () {
        showCopied(true);
      }, function () {
        if (!ok) showCopied(false);
      });
    }
    return ok;
  }

  var copiedTimer = 0;
  function showCopied(ok) {
    if (!copyBtn) {
      say(ok ? ui.copied : ui.copyFailed, !ok);
      return;
    }
    copyBtn.classList.toggle("is-done", !!ok);
    copyBtn.textContent = ok ? ui.copied : ui.copy;
    say(ok ? ui.copied : ui.copyFailed, !ok);
    window.clearTimeout(copiedTimer);
    copiedTimer = window.setTimeout(function () {
      copyBtn.classList.remove("is-done");
      copyBtn.textContent = ui.copy;
      if (ok && statusEl && statusEl.textContent === ui.copied) say("");
    }, 2200);
  }

  if (copyBtn) {
    copyBtn.addEventListener("click", function () {
      var text = draft ? draft.value : "";
      showCopied(copyNow(text));
    });
  }

  if (anotherBtn) {
    anotherBtn.addEventListener("click", function () {
      reveal(true);
      say(ui.statusNew, false);
    });
  }

  if (postLink) {
    postLink.addEventListener("click", function (event) {
      event.preventDefault();
      var text = draft ? draft.value : "";
      var ok = copyNow(text);
      showCopied(ok);
      var opened = null;
      try { opened = window.open(ENG.GOOGLE, "_blank"); } catch (e) { opened = null; }
      if (opened) {
        try { opened.opener = null; } catch (e2) {}
      } else {
        window.location.href = ENG.GOOGLE;
      }
    });
  }

  reveal(false);
})();
