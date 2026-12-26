(function () {
  var root = document.documentElement;
  var dict = {};
  try { dict = JSON.parse(document.getElementById("i18n").textContent); } catch (e) {}
  function store(key, value) { try { localStorage.setItem(key, value); } catch (e) {} }

  // ---- language (EN / FR) on one page ----
  var lang = "en";
  function applyLang(l) {
    var t = dict[l];
    if (!t) return;
    lang = l;
    root.lang = l;
    document.title = t.title;
    var desc = document.querySelector('meta[name="description"]');
    if (desc) desc.setAttribute("content", t.desc);
    document.querySelectorAll("[data-i18n]").forEach(function (el) {
      var v = t[el.getAttribute("data-i18n")];
      if (v != null) el.innerHTML = v;  // our own strings (from build.py), never user input
    });
    document.querySelectorAll("[data-i18n-label]").forEach(function (el) {
      var v = t[el.getAttribute("data-i18n-label")];
      if (v != null) el.setAttribute("aria-label", v);
    });
    ["privacy", "terms"].forEach(function (id) {
      var a = document.getElementById(id);
      if (a) a.href = a.getAttribute("data-" + l);
    });
    document.querySelectorAll("[data-i18n-ph]").forEach(function (el) {
      var v = t[el.getAttribute("data-i18n-ph")];
      if (v != null) el.setAttribute("placeholder", v);
    });
  }
  document.getElementById("lang-toggle").addEventListener("click", function () {
    var l = lang === "en" ? "fr" : "en";
    applyLang(l);
    store("lang", l);
  });
  if (root.getAttribute("data-want-lang") === "fr") applyLang("fr");
  root.classList.remove("wait");

  // ---- pick a business: the page takes its colours and shows its website ----
  var picks = [].slice.call(document.querySelectorAll("[data-pick]"));
  var hero = document.querySelector(".hero");
  var full = document.getElementById("ex-full");
  function fetchPictures() {
    document.querySelectorAll(".stack img[data-src]").forEach(function (im) {
      im.src = im.getAttribute("data-src");
      im.removeAttribute("data-src");
    });
  }
  function show(ex) {
    fetchPictures();
    root.setAttribute("data-ex", ex);
    picks.forEach(function (b) { b.setAttribute("aria-pressed", String(b.dataset.pick === ex)); });
    document.querySelectorAll(".stack img").forEach(function (im) {
      im.classList.toggle("on", im.dataset.for === ex);
    });
    document.getElementById("ex-name").textContent = window.EXAMPLES[ex];
    document.getElementById("ex-open").href = "/examples/" + ex + "/";
    full.src = "/assets/ex/" + ex + "-full.webp";
    full.parentNode.scrollTop = 0;
    var meta = document.querySelector('meta[name="theme-color"]');
    if (meta) meta.content = getComputedStyle(root).getPropertyValue("--c").trim();
  }
  // Until the visitor touches something, each example shows once, then the first one stays.
  var turn = 0, timer = null;
  function stop() { clearInterval(timer); timer = null; }
  picks.forEach(function (b) {
    b.addEventListener("click", function () { stop(); show(b.dataset.pick); });
  });
  window.addEventListener("load", function () {
    setTimeout(fetchPictures, 300);
    if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
    timer = setInterval(function () {
      if (window.scrollY > hero.offsetHeight * 0.4 || document.hidden) return;
      turn += 1;
      show(picks[turn % picks.length].dataset.pick);
      if (turn >= picks.length) stop();
    }, 3800);
    ["pointerdown", "keydown", "wheel", "touchstart"].forEach(function (ev) {
      window.addEventListener(ev, stop, { passive: true, once: true });
    });
  });

  // ---- business name typed at the top -> carried into the form ----
  document.getElementById("start-form").addEventListener("submit", function (ev) {
    ev.preventDefault();
    var f = document.getElementById("lead-form");
    var typed = document.getElementById("start-name").value.trim();
    if (typed) f.elements.business.value = typed;
    document.getElementById("contact").scrollIntoView();
    f.elements.name.focus({ preventScroll: true });
  });

  // ---- contact form -> JARVIS (/lead) ----
  var form = document.getElementById("lead-form");
  if (form) {
    var openedAt = Date.now();
    var msg = form.querySelector(".form-msg");
    function say(key, isError) {
      msg.textContent = (dict[lang] || dict.en || {})[key] || "";
      msg.classList.toggle("err", !!isError);
    }
    form.addEventListener("submit", function (ev) {
      ev.preventDefault();
      if (form.classList.contains("sending")) return;
      var f = form.elements;
      var name = f.name.value.trim(), email = f.email.value.trim(), phone = f.phone.value.trim();
      var bad = [];
      if (!name) bad.push(f.name);
      if (!email && !phone) bad.push(f.email, f.phone);
      if (email && !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email)) bad.push(f.email);
      form.querySelectorAll(".invalid").forEach(function (el) { el.classList.remove("invalid"); });
      bad.forEach(function (el) { el.classList.add("invalid"); });
      if (bad.length || !f.consent.checked) { say("fm_err_fields", true); return; }
      if (!email && !f.sms_consent.checked) { say("fm_err_sms", true); return; }
      f.t.value = String(Date.now() - openedAt);
      f.lang.value = lang;
      var body = new URLSearchParams(new FormData(form));
      if (f.consent.checked) body.set("consent", "on");
      if (f.sms_consent.checked) body.set("sms_consent", "on");
      form.classList.add("sending");
      say("", false);
      fetch(window.LEAD_URL || form.action, { method: "POST", body: body })
        .then(function (r) {
          if (r.ok) { form.classList.add("done"); say("fm_ok", false); return; }
          if (r.status !== 422) { say(r.status === 429 ? "fm_err_rate" : "fm_err_net", true); return; }
          return r.json().then(function (j) {
            var only = j && j.fields && j.fields.length === 1 && j.fields[0] === "sms_consent";
            say(only ? "fm_err_sms" : "fm_err_fields", true);
          }, function () { say("fm_err_fields", true); });
        })
        .catch(function () { say("fm_err_net", true); })
        .then(function () { form.classList.remove("sending"); });
    });
  }

  var year = document.getElementById("year");
  if (year) year.textContent = new Date().getFullYear();
})();
