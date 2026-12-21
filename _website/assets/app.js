(function () {
  "use strict";

  // ---------- Theme toggle ----------
  var root = document.documentElement;
  var toggle = document.getElementById("theme-toggle");
  var media = window.matchMedia
    ? window.matchMedia("(prefers-color-scheme: dark)")
    : null;

  function effectiveTheme() {
    var explicit = root.getAttribute("data-theme");
    if (explicit === "light" || explicit === "dark") {
      return explicit;
    }
    return media && media.matches ? "dark" : "light";
  }

  function updateToggleLabel() {
    if (!toggle) {
      return;
    }
    var dark = effectiveTheme() === "dark";
    var label = dark ? "Switch to light theme" : "Switch to dark theme";
    toggle.setAttribute("aria-label", label);
    toggle.setAttribute("title", label);
  }

  if (toggle) {
    updateToggleLabel();
    toggle.addEventListener("click", function () {
      var next = effectiveTheme() === "dark" ? "light" : "dark";
      root.setAttribute("data-theme", next);
      try {
        localStorage.setItem("theme", next);
      } catch (e) {}
      updateToggleLabel();
    });
    if (media && media.addEventListener) {
      media.addEventListener("change", updateToggleLabel);
    }
  }

  // ---------- Language search ----------
  var search = document.getElementById("search");
  var grid = document.getElementById("language-grid");

  if (search && grid) {
    var cards = Array.prototype.slice.call(grid.querySelectorAll(".card"));
    var results = document.getElementById("results");
    var empty = document.getElementById("empty");
    var total = cards.length;

    var applyFilter = function () {
      var query = search.value.trim().toLowerCase();
      var terms = query.split(/\s+/).filter(Boolean);
      var shown = 0;

      cards.forEach(function (card) {
        var haystack = card.getAttribute("data-search") || "";
        var match = terms.every(function (term) {
          return haystack.indexOf(term) !== -1;
        });
        card.hidden = !match;
        if (match) {
          shown += 1;
        }
      });

      if (results) {
        results.textContent = "Showing " + shown + " of " + total + " languages";
      }
      if (empty) {
        empty.hidden = shown !== 0;
      }
    };

    search.addEventListener("input", applyFilter);

    document.addEventListener("keydown", function (event) {
      var tag = document.activeElement ? document.activeElement.tagName : "";
      if (
        event.key === "/" &&
        document.activeElement !== search &&
        !/^(INPUT|TEXTAREA|SELECT)$/.test(tag)
      ) {
        event.preventDefault();
        search.focus();
      }
      if (event.key === "Escape" && document.activeElement === search) {
        search.value = "";
        applyFilter();
        search.blur();
      }
    });
  }

  // ---------- Copy buttons ----------
  function fallbackCopy(text, done) {
    var area = document.createElement("textarea");
    area.value = text;
    area.setAttribute("readonly", "");
    area.style.position = "fixed";
    area.style.opacity = "0";
    document.body.appendChild(area);
    area.select();
    var ok = false;
    try {
      ok = document.execCommand("copy");
    } catch (e) {}
    document.body.removeChild(area);
    done(ok);
  }

  document.addEventListener("click", function (event) {
    var target = event.target;
    var btn = target && target.closest ? target.closest(".copy-btn") : null;
    if (!btn) {
      return;
    }

    var text = btn.getAttribute("data-copy-text");
    if (text === null) {
      var scope = btn.closest(".panel") || document;
      var source = scope.querySelector("pre code");
      if (!source) {
        return;
      }
      text = source.innerText || source.textContent || "";
    }
    var original = btn.getAttribute("data-label") || btn.textContent;
    btn.setAttribute("data-label", original);

    var done = function (ok) {
      btn.textContent = ok ? "Copied!" : "Failed";
      btn.classList.toggle("copied", ok);
      window.setTimeout(function () {
        btn.textContent = original;
        btn.classList.remove("copied");
      }, 1600);
    };

    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(text).then(
        function () {
          done(true);
        },
        function () {
          fallbackCopy(text, done);
        }
      );
    } else {
      fallbackCopy(text, done);
    }
  });
})();
