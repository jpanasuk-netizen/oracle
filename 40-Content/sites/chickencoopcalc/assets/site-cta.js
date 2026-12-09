/* TikTok @3jsa7 is the traffic engine for the calculator network. */
(function () {
  "use strict";
  var HREF = "https://www.tiktok.com/@3jsa7";
  function inject() {
    document.querySelectorAll("footer").forEach(function (footer) {
      if (footer.querySelector("[data-tiktok-cta]")) return;
      footer.appendChild(document.createTextNode(" · "));
      var link = document.createElement("a");
      link.href = HREF;
      link.rel = "noopener";
      link.target = "_blank";
      link.setAttribute("data-tiktok-cta", "1");
      link.textContent = "TikTok @3jsa7";
      footer.appendChild(link);
    });
  }
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", inject);
  } else {
    inject();
  }
})();
