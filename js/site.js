(function () {
  var c = window.MONOCLE || {};
  var ua = navigator.userAgent || "";
  var cls = /Android/i.test(ua) ? "is-android" : /iPhone|iPad|iPod/i.test(ua) ? "is-ios" : "is-desktop";
  document.body.classList.add(cls);

  function set(sel, fn) { document.querySelectorAll(sel).forEach(fn); }
  set("[data-apk]", function (a) { a.href = c.apkUrl || a.href; });
  set("[data-win]", function (a) { a.href = c.windowsUrl || a.href; });
  set("[data-version]", function (e) { e.textContent = c.version || ""; });
  set("[data-apk-mb]", function (e) { e.textContent = c.apkMB || ""; });
  set("[data-win-mb]", function (e) { e.textContent = c.windowsMB || ""; });
  set("[data-apk-sha]", function (e) { e.textContent = c.apkSha256 || ""; });
  set("[data-win-sha]", function (e) { e.textContent = c.windowsSha256 || ""; });
  set("[data-site-url]", function (e) { e.textContent = c.siteUrl || location.href.replace(/#.*$/, ""); });

  // The QR image is made ahead of time by tools/make_qr.py. If it is missing, hide it and show the address.
  set("img.qr", function (img) {
    function missing() { img.hidden = true; var n = document.getElementById("qr-missing"); if (n) n.hidden = false; }
    img.addEventListener("error", missing);
    if (img.complete && img.naturalWidth === 0) missing(); // it failed before this script ran
  });

  // Copy the checksum on tap.
  set("[data-copy]", function (b) {
    b.addEventListener("click", function () {
      var t = document.querySelector(b.getAttribute("data-copy"));
      if (t && navigator.clipboard) navigator.clipboard.writeText(t.textContent.trim()).then(function () { b.textContent = "Copied"; });
    });
  });
})();
