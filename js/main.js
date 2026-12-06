/* Dongguan Tage Packaging — 語言切換(中/英/法/西) / 移動菜單 / 詢盤表單
   v4.0 終極方案：語言切換改爲整頁跳轉(?lang=xx)，頁面加載時一次性應用語言。
   徹底消除移動端(iOS Safari/安卓WebView)動態改DOM導致的渲染崩潰。 */
(function () {
  "use strict";

  /* ---------- 語言檢測（?lang= 參數 > localStorage > 默認zh） ---------- */
  var LANG_KEY = "tage_lang";
  var LANGS = ["zh", "en", "ja", "ko", "fr", "es"];
  /* 獨立語言目錄 /en/ /fr/ /es/：固定對應語言，忽略 ?lang/localStorage/瀏覽器語言，
     語言切換按鈕跳回根目錄對應語言版本 */
  var DIR_LANG = null;
  try {
    var _p = location.pathname;
    if (_p.indexOf("/en/") >= 0) DIR_LANG = "en";
    else if (_p.indexOf("/fr/") >= 0) DIR_LANG = "fr";
    else if (_p.indexOf("/es/") >= 0) DIR_LANG = "es";
    else if (_p.indexOf("/ja/") >= 0) DIR_LANG = "ja";
    else if (_p.indexOf("/ko/") >= 0) DIR_LANG = "ko";
  } catch (e) {}
  /* 緩存擊穿版本號：每次部署升級此值，語言跳轉 URL 帶 &v= 強制繞過 GitHub Pages 緩存 */
  var BUST_VERSION = "216";
  var urlLang = null;
  try {
    urlLang = new URLSearchParams(location.search).get("lang");
  } catch (e) { /* 老瀏覽器無 URLSearchParams 時忽略 */ }
  var current = null;
  /* 爬蟲/無頭瀏覽器一律不做任何語言跳轉與提示（避免 Googlebot 渲染與 hreflang 信號衝突） */
  var IS_BOT = false;
  try {
    IS_BOT = /bot|crawl|spider|slurp|bingpreview|baidu|yandex|duckduck|facebookexternalhit|headless|puppeteer|playwright|lighthouse|gtmetrix/i
      .test(navigator.userAgent || "") || navigator.webdriver === true;
  } catch (e) {}
  /* 訪客上次的語言選擇（localStorage；爬蟲不讀，因此不影響收錄） */
  var stored = null;
  try { stored = localStorage.getItem(LANG_KEY); } catch (e) {}
  if (!stored || LANGS.indexOf(stored) < 0) stored = null;

  if (DIR_LANG) {
    current = DIR_LANG;
  } else if (urlLang && LANGS.indexOf(urlLang) >= 0 && urlLang !== "zh") {
    /* 舊式 ?lang=fr 鏈接：升級跳轉到「同一頁面」的獨立語言目錄版
       （舊寫法 location.replace("../" + urlLang + "/") 在內頁會把 /blog/xxx.html 解析成 /fr/ 首頁，
       丟失原文章路徑；此處改爲按 pathname 拼接，保留內頁路徑） */
    var _rel = "";
    try { _rel = location.pathname.replace(/^\/+/, ""); } catch (e) {}
    if (!_rel || _rel === "index.html") {
      location.replace("/" + urlLang + "/?v=" + BUST_VERSION);
    } else {
      location.replace("/" + urlLang + "/" + _rel + "?v=" + BUST_VERSION);
    }
    return;
  } else if (stored && stored !== "zh" && !IS_BOT) {
    /* 回訪者：上次選過其他語言 → 直接進該語言的同一頁面（爬蟲不讀 localStorage，故不受影響） */
    var _rel2 = "";
    try { _rel2 = location.pathname.replace(/^\/+/, ""); } catch (e) {}
    if (_rel2 === "index.html") _rel2 = "";
    location.replace("/" + stored + "/" + _rel2 + "?v=" + BUST_VERSION);
    return;
  } else {
    /* 根目錄固定繁體中文（不做「按瀏覽器語言自動跳轉」，只在語言不同時顯示建議條） */
    current = "zh";
  }
  if (LANGS.indexOf(current) < 0) current = "zh";

  var LANG_HTML = { zh: "zh-Hant", en: "en", ja: "ja", ko: "ko", fr: "fr", es: "es", de: "de", pt: "pt" };

  /* 只處理內容元素：跳過 void 元素與頭部元素 */
  var SKIP_TAGS = { TITLE: 1, META: 1, LINK: 1, SCRIPT: 1, STYLE: 1, BR: 1, HR: 1, IMG: 1, INPUT: 1, SOURCE: 1, TRACK: 1, WBR: 1, AREA: 1, BASE: 1, COL: 1, EMBED: 1, PARAM: 1 };

  /* 頁面加載時一次性應用語言（無動態切換，安全） */
  function applyLang(lang) {
    current = lang;
    try { document.documentElement.lang = LANG_HTML[lang]; } catch (e) {}
    var nodes = document.querySelectorAll("[data-zh]");
    for (var i = 0; i < nodes.length; i++) {
      var el = nodes[i];
      if (SKIP_TAGS[el.tagName]) continue;
      try {
        var v = el.getAttribute("data-" + lang);
        if (v == null) v = el.getAttribute("data-zh");
        /* 值含 HTML 標籤(<em>等)用 innerHTML 保留樣式；純文本用 textContent */
        if (/<[a-zA-Z]/.test(v)) {
          el.innerHTML = v;
        } else {
          el.textContent = v;
        }
      } catch (e) { /* 單個元素失敗不影響整體 */ }
    }
    /* <title> 安全更新 */
    var titleEl = document.querySelector("title[data-zh]");
    if (titleEl) {
      try { document.title = titleEl.getAttribute("data-" + lang) || titleEl.getAttribute("data-zh"); } catch (e) {}
    }
    /* meta description 用 content 屬性更新 */
    var metaEl = document.querySelector('meta[name="description"][data-zh]');
    if (metaEl) {
      try { metaEl.setAttribute("content", metaEl.getAttribute("data-" + lang) || metaEl.getAttribute("data-zh")); } catch (e) {}
    }
    /* 表單佔位符 */
    var phs = document.querySelectorAll("[data-zh-ph]");
    for (var j = 0; j < phs.length; j++) {
      try {
        var p = phs[j].getAttribute("data-" + lang + "-ph");
        phs[j].setAttribute("placeholder", p != null ? p : phs[j].getAttribute("data-zh-ph"));
      } catch (e) {}
    }
    /* 語言按鈕高亮 */
    var flags = document.querySelectorAll(".lang-flag");
    for (var k = 0; k < flags.length; k++) {
      try {
        flags[k].classList.toggle("active", flags[k].getAttribute("data-lang") === lang);
      } catch (e) {}
    }
  }

  /* ---------- 語言切換：跳到目標語言的獨立目錄（同頁面相對路徑） ----------
     /fr/blog/xxx.html 點 en → /en/blog/xxx.html；點 zh → /blog/xxx.html
     根目錄點 fr → /fr/（首頁）。v= 參數繞過 GitHub Pages 緩存。 */
  var sw = document.getElementById("langSwitch");
  if (sw) {
    sw.addEventListener("click", function (e) {
      var t = e.target;
      while (t && !(t.classList && t.classList.contains("lang-flag"))) {
        t = t.parentNode;
      }
      if (!t) return;
      var lang = t.getAttribute("data-lang");
      if (!lang || lang === current) return;
      var rel = location.pathname.replace(/^\/(en|de|ja|ko|fr|es|pt)\//, "").replace(/^\/+|\/+$/g, "");
      if (!rel || rel === "index.html") {
        /* 首頁：根目錄 zh 用 /，語言目錄用 /xx/ */
        location.href = (lang === "zh" ? "/" : "/" + lang + "/") + "?v=" + BUST_VERSION;
      } else if (lang === "zh") {
        /* 非首頁點中文：中文版在根目錄，無 /zh/ 目錄 */
        location.href = "/" + rel + "?v=" + BUST_VERSION;
      } else {
        location.href = "/" + lang + "/" + rel + "?v=" + BUST_VERSION;
      }
      try { localStorage.setItem(LANG_KEY, lang); } catch (e) {}
    });
  }

  /* 首次渲染應用語言（DOMContentLoaded 後執行，確保 DOM 完整） */
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", function () { applyLang(current); });
  } else {
    applyLang(current);
  }

  /* ---------- 移動端菜單 ---------- */
  var toggle = document.getElementById("navToggle");
  var links = document.getElementById("navLinks");
  if (toggle && links) {
    toggle.addEventListener("click", function () { links.classList.toggle("open"); });
    var linkAs = links.querySelectorAll("a");
    for (var li = 0; li < linkAs.length; li++) {
      linkAs[li].addEventListener("click", function () { links.classList.remove("open"); });
    }
  }

  /* ---------- 詢盤表單 ---------- */
  var MSG = {
    email: {
      zh: "請輸入有效的郵箱地址。",
      en: "Please enter a valid email address.",
      fr: "Veuillez saisir une adresse e-mail valide.",
      es: "Por favor, introduzca un correo electrónico válido."
    },
    need: {
      zh: "請填寫您的需求描述。",
      en: "Please tell us what you need.",
      fr: "Veuillez décrire votre besoin.",
      es: "Por favor, descríbanos su necesidad."
    },
    subject: {
      zh: "官網詢盤",
      en: "Website Inquiry",
      fr: "Demande de renseignements (site web)",
      es: "Consulta desde el sitio web"
    },
    title: {
      zh: "官網新詢盤",
      en: "New Inquiry from Website",
      fr: "Nouvelle demande du site web",
      es: "Nueva consulta del sitio web"
    },
    note: {
      zh: "✓ 詢盤內容已複製，並打開郵箱草稿。也可以透過 WhatsApp 對話 →。",
      en: "✓ Copied & email draft opened. You can also send it via WhatsApp: chat with us →.",
      fr: "✓ Copié et brouillon d'e-mail ouvert. Vous pouvez aussi l'envoyer via WhatsApp : chat with us →.",
      es: "✓ Copiado y borrador de correo abierto. También puede enviarlo por WhatsApp: chat with us →."
    },
    sending: {
      zh: "正在发送…", en: "Sending…", fr: "Envoi en cours…", es: "Enviando…"
    },
    ok: {
      zh: "✓ 已收到您的詢盤，我們會在一個工作日內回覆。",
      en: "✓ Inquiry received. We reply within one business day.",
      fr: "✓ Demande reçue. Nous répondons sous un jour ouvré.",
      es: "✓ Consulta recibida. Respondemos en un día hábil."
    },
    fail: {
      zh: "發送失敗，已改為打開郵箱草稿。",
      en: "Sending failed — an email draft has been opened instead.",
      fr: "Échec de l'envoi — un brouillon d'e-mail a été ouvert.",
      es: "No se pudo enviar — se ha abierto un borrador de correo."
    }
  };
  function msg(key) { return (MSG[key] && (MSG[key][current] || MSG[key].en)) || ""; }

  var form = document.getElementById("inquiryForm");
  if (form) {
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var data = {};
      ["name", "company", "email", "phone", "country", "product", "message"].forEach(function (k) {
        var el = form.querySelector("[name=" + k + "]");
        data[k] = el ? el.value.trim() : "";
      });
      if (!data.email || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(data.email)) {
        alert(MSG.email[current]);
        return;
      }
      if (!data.message) {
        alert(MSG.need[current]);
        return;
      }
      var lines = [];
      lines.push(MSG.title[current]);
      lines.push("Name: " + data.name);
      if (data.company) lines.push("Company: " + data.company);
      lines.push("Email: " + data.email);
      if (data.phone) lines.push("Phone/WeChat: " + data.phone);
      if (data.country) lines.push("Country: " + data.country);
      if (data.product) lines.push("Product: " + data.product);
      lines.push("Message: " + data.message);
      var plain = lines.join("\n");
      var text = encodeURIComponent(plain);

      var mail = form.getAttribute("data-mail") || "";

      function copyText(t) {
        if (navigator.clipboard && navigator.clipboard.writeText) {
          navigator.clipboard.writeText(t).then(function(){}, function(){});
        } else {
          var ta = document.createElement("textarea");
          ta.value = t;
          ta.style.position = "fixed"; ta.style.opacity = "0";
          document.body.appendChild(ta); ta.select();
          try { document.execCommand("copy"); } catch (e) {}
          document.body.removeChild(ta);
        }
      }

      var note = document.getElementById("formNote");

      function fallbackToMail() {
        copyText(plain);
        if (mail) {
          window.location.href = "mailto:" + mail + "?subject=" + encodeURIComponent(MSG.subject[current]) + "&body=" + text;
        }
        if (note) { note.style.color = "#c2410c"; note.textContent = msg("fail"); }
      }

      /* 真正的后端提交：endpoint + access key 由 data 属性配置（web3forms / 任意接收 JSON 的服务） */
      var endpoint = (form.getAttribute("data-endpoint") || "").trim();
      var accessKey = (form.getAttribute("data-key") || "").trim();
      var btn = form.querySelector("button[type=submit]");

      if (!endpoint || !accessKey) {           /* 未配置后端时，保持旧行为 */
        fallbackToMail();
        return;
      }

      var payload = {
        access_key: accessKey,
        subject: msg("subject") + " · taigetag.com",
        from_name: "taigetag.com",
        replyto: data.email,
        name: data.name,
        company: data.company,
        email: data.email,
        phone: data.phone,
        country: data.country,
        product: data.product,
        message: data.message,
        page: location.href,
        botcheck: ""
      };
      var honey = form.querySelector("[name=_honey]");
      if (honey && honey.value) { return; }   /* 蜜罐字段被填 = 机器人，静默丢弃 */

      if (note) { note.style.color = "#6b7280"; note.textContent = msg("sending"); }
      if (btn) { btn.disabled = true; btn.style.opacity = ".7"; }

      fetch(endpoint, {
        method: "POST",
        headers: { "Content-Type": "application/json", "Accept": "application/json" },
        body: JSON.stringify(payload)
      })
        .then(function (r) { return r.json().catch(function () { return { success: r.ok }; }); })
        .then(function (res) {
          if (res && (res.success === true || res.success === "true")) {
            if (note) { note.style.color = "#2e7d4f"; note.textContent = msg("ok"); }
            form.reset();
            if (typeof window.gtag === "function") {
              try { window.gtag("event", "generate_lead", { form: "contact" }); } catch (e) {}
            }
          } else {
            fallbackToMail();
          }
        })
        .catch(function () { fallbackToMail(); })
        .then(function () {
          if (btn) { btn.disabled = false; btn.style.opacity = ""; }
        });
    });
  }

  /* ---------- 語言建議條（A+）：不強制跳轉，只提示 + 記住訪客選擇 ---------- */
  var HINT = {
    en: { text: "This site is available in English", btn: "View in English" },
    ja: { text: "日本語版をご用意しています", btn: "日本語で見る" },
    ko: { text: "한국어 버전을 제공하고 있습니다", btn: "한국어로 보기" },
    fr: { text: "Ce site est disponible en français", btn: "Voir en français" },
    es: { text: "Este sitio está disponible en español", btn: "Ver en español" }
  };
  var HINT_OFF_KEY = "tage_lang_hint_off_v2";
  var HINT_SNOOZE_DAYS = 30;   /* 訪客關掉後靜默天數，期滿重新提示 */

  function sysLang() {
    var s = "";
    try { s = (navigator.language || navigator.userLanguage || "").toLowerCase(); } catch (e) {}
    var p = s.split("-")[0];
    if (p === "zh") return "zh";
    return LANGS.indexOf(p) >= 0 ? p : "en";   /* 其他語言（德/阿/泰…）→ 建議英文版 */
  }

  function samePathIn(lang) {
    var rel = location.pathname.replace(/^\/(en|de|ja|ko|fr|es|pt)\//, "").replace(/^\/+/, "");
    if (rel === "index.html") rel = "";
    return (lang === "zh" ? "/" : "/" + lang + "/") + rel;
  }

  /* 讀取該語言上次被關掉的時間戳（0 = 從未關過） */
  function hintOffAt(lang) {
    try {
      var o = JSON.parse(localStorage.getItem(HINT_OFF_KEY) || "{}");
      return (o && typeof o[lang] === "number") ? o[lang] : 0;
    } catch (e) { return 0; }
  }
  /* 記錄本次關閉時間 */
  function setHintOff(lang) {
    try {
      var o = {};
      try { o = JSON.parse(localStorage.getItem(HINT_OFF_KEY) || "{}") || {}; } catch (e) { o = {}; }
      o[lang] = Date.now();
      localStorage.setItem(HINT_OFF_KEY, JSON.stringify(o));
    } catch (e) {}
  }

  function maybeShowHint() {
    if (IS_BOT) return;
    var target = sysLang();
    if (target === current) return;                       /* 已是訪客語言，不提示 */
    /* 靜默期內關掉過 → 不再提示；超過 HINT_SNOOZE_DAYS 天則重新提示 */
    var offAt = hintOffAt(target);
    if (offAt && (Date.now() - offAt) < HINT_SNOOZE_DAYS * 86400000) return;
    var t = HINT[target];
    if (!t) return;                       /* 該語言未配置提示（中文版提示已停用）→ 不顯示 */
    var bar = document.createElement("div");
    bar.className = "lang-hint";
    bar.setAttribute("role", "region");
    bar.innerHTML = '<span class="lh-text"></span>' +
      '<a class="lh-btn" href="' + samePathIn(target) + '"></a>' +
      '<button class="lh-close" type="button" aria-label="Close">&#10005;</button>';
    bar.querySelector(".lh-text").textContent = t.text;
    bar.querySelector(".lh-btn").textContent = t.btn;
    document.body.insertBefore(bar, document.body.firstChild);
    bar.querySelector(".lh-btn").addEventListener("click", function () {
      try { localStorage.setItem(LANG_KEY, target); } catch (e) {}   /* 記住選擇，回訪直接進該語言 */
    });
    bar.querySelector(".lh-close").addEventListener("click", function () {
      setHintOff(target);                                 /* 記錄時間，30 天後重新提示 */
      if (bar.parentNode) bar.parentNode.removeChild(bar);
    });
  }
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", maybeShowHint);
  } else {
    maybeShowHint();
  }
})();

/* ---------- blog 文章頁頭部隨機背景圖 ----------
   頁面 header 帶 class="random-bg" + data-bg="圖1,圖2,..."（相對路徑）時，
   每次加載隨機選一張作爲背景，疊加紅色半透明層保證文字可讀。 */
(function () {
  "use strict";
  var h = document.querySelector(".random-bg");
  if (!h) return;
  var bg = h.getAttribute("data-bg");
  if (!bg) return;
  var list = bg.split(",").map(function (s) { return s.trim(); });
  if (!list.length) return;
  var pick = list[Math.floor(Math.random() * list.length)];
  function apply(src) {
    h.style.backgroundImage = "url('" + src + "')";
    h.style.backgroundSize = "cover";
    h.style.backgroundPosition = "center";
  }
  /* 2026-11-30 性能：优先用 WebP（同目录同名 .webp / 移动端 -900.webp），体积约 JPG 的 1/5；
     不支持 WebP 或该 webp 不存在时，回落到 data-bg 里的 JPG（只下载一张，不会双发）。 */
  var webpOK = false;
  try {
    webpOK = document.createElement("canvas").toDataURL("image/webp").indexOf("image/webp") > -1;
  } catch (e) {}
  if (webpOK && /\.jpe?g$/i.test(pick)) {
    var small = window.matchMedia("(max-width: 768px)").matches;
    var cand = pick.replace(/\.jpe?g$/i, (small ? "-900" : "") + ".webp");
    var probe = new Image();
    probe.onload = function () { apply(cand); };
    probe.onerror = function () { apply(pick); };
    probe.src = cand;
    return;
  }
  apply(pick);
})();

/* Cloudflare Web Analytics — 由 main.js 统一注入，避免逐个改 HTML（2148 个页面自动生效） */
(function () {
  if (window.__cfBeaconLoaded) return;
  window.__cfBeaconLoaded = true;
  var s = document.createElement("script");
  s.defer = true;
  s.src = "https://static.cloudflareinsights.com/beacon.min.js";
  s.setAttribute("data-cf-beacon", '{"token": "f4550ccb9a67465aaef54c76fdcbed71"}');
  document.head.appendChild(s);
})();
