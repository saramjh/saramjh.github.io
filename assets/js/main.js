(() => {
  // Theme switch
  const body = document.body;
  const lamp = document.getElementById("mode");

  const syncThemeState = () => {
    if (lamp) {
      lamp.setAttribute("aria-pressed", String(body.getAttribute("data-theme") === "dark"));
    }
  };

  const toggleTheme = () => {
    const wasDark = body.getAttribute("data-theme") === "dark";
    if (wasDark) body.removeAttribute("data-theme");
    else body.setAttribute("data-theme", "dark");
    try {
      localStorage.setItem("theme", wasDark ? "light" : "dark");
    } catch (_) {
      // The on-page switch still works when browser storage is restricted.
    }
    syncThemeState();
  };

  if (lamp) {
    syncThemeState();
    lamp.addEventListener("click", toggleTheme);
  }

  // Keep keyboard focus inside the full-screen mobile menu.
  const cbox = document.getElementById("menu-trigger");

  if (cbox) {
    const navigation = typeof cbox.closest === "function"
      ? cbox.closest("nav.menu") : null;
    const backgrounds = document.querySelectorAll(
      "body > .wrapper, body > .folio, body > .folio-footer, body > .folio-skip-link, body > .site-skip-link"
    );
    const mobile = window.matchMedia("(max-width: 768px)");
    const syncMenu = () => {
      const open = cbox.checked && mobile.matches;
      backgrounds.forEach((area) => {
        if (area.classList.contains("wrapper")) {
          area.classList.toggle("blurry", open);
        }
        area.inert = open;
      });
      cbox.setAttribute("aria-expanded", String(open));
    };

    cbox.addEventListener("change", syncMenu);
    window.addEventListener("keydown", (event) => {
      if (!cbox.checked || !mobile.matches) return;
      if (event.key === "Tab" && navigation) {
        // A full-screen menu must keep both Tab directions inside its visible
        // controls. Inert background content alone does not stop focus from
        // leaving the page after the final navigation link.
        const stops = [...navigation.querySelectorAll(
          'a[href], button:not([disabled]), input:not([disabled]), [tabindex]:not([tabindex="-1"])'
        )].filter((element) =>
          typeof element.getClientRects === "function" &&
          element.getClientRects().length > 0
        );
        const first = stops[0];
        const last = stops[stops.length - 1];
        if (first && last &&
            ((event.shiftKey && document.activeElement === first) ||
             (!event.shiftKey && document.activeElement === last))) {
          event.preventDefault();
          (event.shiftKey ? last : first).focus();
        }
        return;
      }
      if (event.key !== "Escape") return;
      cbox.checked = false;
      syncMenu();
      cbox.focus();
      event.preventDefault();
    });
    mobile.addEventListener("change", () => {
      if (!mobile.matches) cbox.checked = false;
      syncMenu();
    });
    syncMenu();
  }

  // Dynamic Image Contract: Prioritize first image (LCP), lazy-load subsequent images
  const postImages = document.querySelectorAll("main img:not(.author-avatar)");
  postImages.forEach((img, index) => {
    if (index === 0) {
      if (!img.hasAttribute("fetchpriority")) {
        img.setAttribute("fetchpriority", "high");
      }
      img.setAttribute("loading", "eager");
    } else {
      if (!img.hasAttribute("loading")) {
        img.setAttribute("loading", "lazy");
      }
    }
    if (!img.hasAttribute("decoding")) {
      img.setAttribute("decoding", "async");
    }
  });

  // Progressive editorial table of contents for long articles
  const tocNav = document.getElementById("article-toc");
  const tocList = document.getElementById("article-toc-list");
  if (tocNav && tocList) {
    const headings = [...document.querySelectorAll("main h2")].filter(
      (h) => !h.closest(".related-posts") && h.textContent.trim().length > 0
    );
    if (headings.length >= 2) {
      headings.forEach((h, idx) => {
        if (!h.id) {
          h.id = "section-" + (idx + 1);
        }
        const li = document.createElement("li");
        const a = document.createElement("a");
        a.href = "#" + h.id;
        a.textContent = h.textContent.trim();
        li.appendChild(a);
        tocList.appendChild(li);
      });
      tocNav.hidden = false;

      if ("IntersectionObserver" in window) {
        const links = [...tocList.querySelectorAll("a")];
        const byId = new Map(links.map((a) => [a.getAttribute("href").slice(1), a]));
        const setActive = (id) => {
          links.forEach((a) => a.classList.remove("is-active"));
          const active = byId.get(id);
          if (active) active.classList.add("is-active");
        };
        if (headings[0]) setActive(headings[0].id);
        const observer = new IntersectionObserver(
          (entries) => {
            const visible = entries.filter((e) => e.isIntersecting);
            if (visible.length > 0) {
              setActive(visible[0].target.id);
            }
          },
          { rootMargin: "-10% 0px -70% 0px", threshold: 0 }
        );
        headings.forEach((h) => observer.observe(h));
      }
    }
  }
})();
