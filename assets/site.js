(function () {
  var root = document.documentElement;
  root.classList.remove("no-js");
  var dict = {};
  try { dict = JSON.parse(document.getElementById("i18n").textContent); } catch (e) {}
  function store(key, value) { try { localStorage.setItem(key, value); } catch (e) {} }

  // ---- currency (USD / CAD) ----
  var currency = "USD";
  var plans = document.querySelector(".plans");
  function applyCurrency(cur) {
    currency = cur;
    document.querySelectorAll("[data-currency]").forEach(function (b) {
      b.setAttribute("aria-pressed", String(b.dataset.currency === cur));
    });
    document.querySelectorAll("[data-amount]").forEach(function (el) {
      el.textContent = el.getAttribute("data-" + cur.toLowerCase());
    });
    document.querySelectorAll(".cur").forEach(function (el) { el.textContent = cur; });
  }
  function setCurrency(cur, animate) {
    if (!animate || !plans) { applyCurrency(cur); return; }
    plans.classList.add("swap");
    setTimeout(function () { applyCurrency(cur); plans.classList.remove("swap"); }, 180);
  }
  document.querySelectorAll("[data-currency]").forEach(function (b) {
    b.addEventListener("click", function () {
      setCurrency(b.dataset.currency, true);
      store("currency", b.dataset.currency);
    });
  });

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
    applyCurrency(currency);  // translated notes contain fresh price spans
  }
  function switchLang(l) {
    root.classList.add("lang-switching");
    setTimeout(function () { applyLang(l); root.classList.remove("lang-switching"); }, 180);
    store("lang", l);
  }
  document.getElementById("lang-toggle").addEventListener("click", function () {
    switchLang(lang === "en" ? "fr" : "en");
  });

  // ---- theme (dark by default) ----
  document.getElementById("theme-toggle").addEventListener("click", function () {
    var next = root.getAttribute("data-theme") === "light" ? "dark" : "light";
    root.setAttribute("data-theme", next);
    store("theme", next);
  });

  // ---- initial state ----
  var savedCur = null;
  try { savedCur = localStorage.getItem("currency"); } catch (e) {}
  var startLang = root.getAttribute("data-want-lang") === "fr" ? "fr" : "en";
  currency = savedCur === "USD" || savedCur === "CAD" ? savedCur : (startLang === "fr" ? "CAD" : "USD");
  if (startLang === "fr") applyLang("fr"); else applyCurrency(currency);
  root.classList.remove("lang-switching");

  // ---- header glass on scroll ----
  var top = document.querySelector(".top");
  function onScroll() { top.classList.toggle("scrolled", window.scrollY > 10); }
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  // ---- reveal on scroll ----
  var items = document.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); }
      });
    }, { threshold: 0.12, rootMargin: "0px 0px -40px 0px" });
    items.forEach(function (el) { io.observe(el); });
  } else {
    items.forEach(function (el) { el.classList.add("in"); });
  }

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
