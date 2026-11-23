(function () {
  document.documentElement.classList.remove("no-js");

  // Header gets a glass background once you scroll.
  var top = document.querySelector(".top");
  function onScroll() { top.classList.toggle("scrolled", window.scrollY > 10); }
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  // Reveal sections as they come into view.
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

  // Price currency toggle (USD / CAD).
  var buttons = document.querySelectorAll("[data-currency]");
  var plans = document.querySelector(".plans");
  function setCurrency(cur) {
    buttons.forEach(function (b) { b.setAttribute("aria-pressed", String(b.dataset.currency === cur)); });
    if (!plans) return;
    plans.classList.add("swap");
    setTimeout(function () {
      document.querySelectorAll("[data-amount]").forEach(function (el) {
        el.textContent = el.getAttribute("data-" + cur.toLowerCase());
      });
      document.querySelectorAll(".cur").forEach(function (el) { el.textContent = cur; });
      plans.classList.remove("swap");
    }, 180);
    try { localStorage.setItem("currency", cur); } catch (e) {}
  }
  buttons.forEach(function (b) {
    b.addEventListener("click", function () { setCurrency(b.dataset.currency); });
  });
  try {
    var saved = localStorage.getItem("currency");
    if (saved === "USD" || saved === "CAD") setCurrency(saved);
  } catch (e) {}

  var year = document.getElementById("year");
  if (year) year.textContent = new Date().getFullYear();
})();
