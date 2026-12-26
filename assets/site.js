(function () {
  var root = document.documentElement;
  var dict = {};
  try { dict = JSON.parse(document.getElementById("i18n").textContent); } catch (e) {}
  function store(key, value) { try { localStorage.setItem(key, value); } catch (e) {} }

  var still = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  // ---- the big sentence: its words light up as it crosses the screen ----
  var line = document.getElementById("line"), words = [];
  function splitLine() {
    if (still) return;
    var text = line.textContent;
    line.textContent = "";
    words = text.split(" ").map(function (w, n) {
      var s = document.createElement("span");
      s.textContent = w;
      if (n) line.appendChild(document.createTextNode(" "));
      line.appendChild(s);
      return s;
    });
    lightLine();
  }
  function lightLine() {
    var r = line.getBoundingClientRect(), h = window.innerHeight;
    var from = h * 0.94, to = (h - r.height) / 2 + h * 0.1;  // all lit just before it is centred
    var done = (from - r.top) / (from - to);
    words.forEach(function (s, n) { s.style.opacity = done * words.length > n ? 1 : 0.3; });
  }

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
    splitLine();
  }
  document.getElementById("lang-toggle").addEventListener("click", function () {
    var l = lang === "en" ? "fr" : "en";
    applyLang(l);
    store("lang", l);
  });
  if (root.getAttribute("data-want-lang") === "fr") applyLang("fr"); else splitLine();
  root.classList.remove("wait");

  // ---- the gallery ----
  var stage = document.getElementById("stage");
  var screens = [].slice.call(stage.querySelectorAll(".scr"));
  var picks = [].slice.call(document.querySelectorAll(".picks button"));
  var at = -1;
  function show(n) {
    n = (n + screens.length) % screens.length;
    if (n === at) return;
    at = n;
    screens.forEach(function (s, i) {
      s.style.setProperty("--o", i - n);
      s.style.setProperty("--a", Math.abs(i - n));
      s.classList.toggle("on", i === n);
      s.classList.toggle("far", Math.abs(i - n) > 1);
      s.tabIndex = i === n ? 0 : -1;
    });
    var ex = screens[n].dataset.ex;
    stage.querySelectorAll(".aura i").forEach(function (a) { a.classList.toggle("on", a.dataset.ex === ex); });
    picks.forEach(function (b, i) { b.setAttribute("aria-pressed", String(i === n)); });
    var row = picks[n].parentNode;
    row.scrollLeft = picks[n].offsetLeft - row.offsetLeft - (row.clientWidth - picks[n].offsetWidth) / 2;
    document.getElementById("ex-name").textContent = screens[n].getAttribute("aria-label");
    document.getElementById("ex-open").href = screens[n].getAttribute("href");
  }
  show(Math.floor(screens.length / 2));
  picks.forEach(function (b, i) { b.addEventListener("click", function () { show(i); }); });
  document.getElementById("prev").addEventListener("click", function () { show(at - 1); });
  document.getElementById("next").addEventListener("click", function () { show(at + 1); });
  var downX = null, swiped = false;
  stage.addEventListener("pointerdown", function (ev) { downX = ev.clientX; swiped = false; });
  window.addEventListener("pointerup", function (ev) {
    if (downX === null) return;
    var d = ev.clientX - downX;
    downX = null;
    if (Math.abs(d) > 40) { swiped = true; show(Math.max(0, Math.min(screens.length - 1, at + (d < 0 ? 1 : -1)))); }
  });
  window.addEventListener("pointercancel", function () { downX = null; });
  stage.addEventListener("dragstart", function (ev) { ev.preventDefault(); });
  screens.forEach(function (s, i) {
    s.addEventListener("click", function (ev) {  // a side screen comes to the middle first
      if (swiped || i !== at) { ev.preventDefault(); if (!swiped) show(i); }
      swiped = false;
    });
  });

  // Once the page is up, get the pictures further down ready so scrolling stays smooth.
  window.addEventListener("load", function () {
    setTimeout(function () {
      document.querySelectorAll("img[loading=lazy]").forEach(function (im) {
        im.loading = "eager";
        if (im.decode) im.decode().catch(function () {});
      });
    }, 900);
  });

  // ---- the mountain: depth on scroll, stars, drifting mist ----
  var hero = document.querySelector(".hero"), bar = document.querySelector(".top"), day = document.querySelector(".day");
  var word = hero.querySelector(".word"), peak = hero.querySelector(".peak"), copy = hero.querySelector(".say");
  var queued = false;
  function onScroll() {
    queued = false;
    var y = window.scrollY, h = hero.offsetHeight;
    bar.classList.toggle("on", y > h * 0.55);
    bar.classList.toggle("lite", day.getBoundingClientRect().top < 100);
    if (still) return;
    if (y < h) {
      word.style.transform = "translateY(" + y * 0.42 + "px)";
      peak.style.transform = "translateY(" + y * 0.16 + "px)";
      copy.style.transform = "translateY(" + y * -0.06 + "px)";
    }
    lightLine();
  }
  window.addEventListener("scroll", function () { if (!queued) { queued = true; requestAnimationFrame(onScroll); } }, { passive: true });
  window.addEventListener("resize", onScroll);
  onScroll();

  function stars() {
    var c = hero.querySelector(".stars"), r = Math.min(window.devicePixelRatio || 1, 2);
    var w = c.width = c.clientWidth * r, h = c.height = c.clientHeight * r, g = c.getContext("2d"), s = 9;
    function rnd() { s = (s * 16807) % 2147483647; return s / 2147483647; }
    for (var i = 0; i < 230; i++) {
      var y = Math.pow(rnd(), 1.5) * h * 0.5;
      g.globalAlpha = (0.15 + rnd() * 0.75) * (1 - y / (h * 0.52));
      g.fillStyle = "#fff";
      g.beginPath();
      g.arc(rnd() * w, y, (0.35 + rnd() * rnd() * 1.1) * r, 0, 7);
      g.fill();
    }
  }
  stars();

  function mist() {
    var c = hero.querySelector(".fog"), gl = c.getContext("webgl", { alpha: true, antialias: false, powerPreference: "low-power" });
    if (!gl) return;
    function part(type, src) { var s = gl.createShader(type); gl.shaderSource(s, src); gl.compileShader(s); gl.attachShader(p, s); }
    var p = gl.createProgram();
    part(gl.VERTEX_SHADER, "attribute vec2 a;void main(){gl_Position=vec4(a,0,1);}");
    part(gl.FRAGMENT_SHADER, "precision highp float;uniform vec2 r;uniform float t;" +
      "float h(vec2 p){p=fract(p*vec2(123.34,345.45));p+=dot(p,p+34.345);return fract(p.x*p.y);}" +
      "float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}" +
      "float b(vec2 p){float s=0.,a=.5;for(int i=0;i<5;i++){s+=a*n(p);p=mat2(.8,-.6,.6,.8)*p*2.03+9.;a*=.5;}return s;}" +
      "void main(){vec2 u=gl_FragCoord.xy/r;vec2 p=vec2(u.x*r.x/r.y,u.y)*vec2(1.5,3.4);" +
      "vec2 q=vec2(b(p+vec2(t*.035,0.)),b(p*1.2+vec2(5.-t*.02,2.)));float d=b(p+q*1.5+vec2(t*.06,-t*.012));" +
      "float band=smoothstep(.10,.36,u.y)*(1.-smoothstep(.40,.68,u.y));" +
      "float m=smoothstep(.44,.86,d)*band*.82;" +
      "vec3 k=mix(vec3(.36,.42,.49),vec3(1.,.72,.64),smoothstep(.30,.58,u.y)*(1.-.5*abs(u.x-.42)));gl_FragColor=vec4(k*m,m);}");
    gl.linkProgram(p);
    if (!gl.getProgramParameter(p, gl.LINK_STATUS)) return;
    gl.useProgram(p);
    gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer());
    gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW);
    var a = gl.getAttribLocation(p, "a");
    gl.enableVertexAttribArray(a);
    gl.vertexAttribPointer(a, 2, gl.FLOAT, false, 0, 0);
    var ur = gl.getUniformLocation(p, "r"), ut = gl.getUniformLocation(p, "t"), last = 0;
    function size() {  // mist is soft: a third of the pixels is plenty
      c.width = Math.ceil(c.clientWidth / 3);
      c.height = Math.ceil(c.clientHeight / 3);
      gl.viewport(0, 0, c.width, c.height);
      gl.uniform2f(ur, c.width, c.height);
    }
    function draw(ms) { gl.uniform1f(ut, 40 + ms / 1000); gl.drawArrays(gl.TRIANGLES, 0, 3); }
    size();
    window.addEventListener("resize", function () { size(); draw(last); stars(); });
    draw(0);
    if (still) return;
    (function loop(ms) {
      requestAnimationFrame(loop);
      if (!ms || ms - last < 32 || document.hidden || window.scrollY > hero.offsetHeight) return;
      last = ms;
      draw(ms);
    })(0);
  }
  mist();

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
