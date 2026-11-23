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
    var privacy = document.getElementById("privacy");
    if (privacy) privacy.href = privacy.getAttribute("data-" + l);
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

  var year = document.getElementById("year");
  if (year) year.textContent = new Date().getFullYear();
})();
