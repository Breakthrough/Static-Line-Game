(() => {
  // Half-Life: Static Line - Website Progressive Enhancements
  // Zero external dependencies; feature-detected fallbacks for newly available platform APIs.

  // No account information is collected or sent with the acknowledgement.
  const download = document.querySelector("#player-download[action]");
  if (download) {
    const ownership = download.querySelector("#ownership");
    const button = download.querySelector('button[type="submit"]');
    const syncDownload = () => { button.disabled = !ownership.checked; };
    ownership.addEventListener("change", syncDownload);
    download.addEventListener("submit", event => {
      if (!ownership.checked) event.preventDefault();
    });
    window.addEventListener("pageshow", syncDownload);
    syncDownload();
    button.hidden = false;
  }

  // 1. Invoker Commands fallback (HTMLButtonElement.prototype.commandForElement)
  if (!("commandForElement" in HTMLButtonElement.prototype)) {
    document.addEventListener("click", (event) => {
      const btn = event.target.closest("button[command][commandfor]");
      if (!btn) return;
      const target = document.getElementById(btn.getAttribute("commandfor"));
      if (!target) return;
      const cmd = btn.getAttribute("command");
      if (cmd === "show-modal" && typeof target.showModal === "function") {
        target.showModal();
      } else if (cmd === "close" && typeof target.close === "function") {
        target.close();
      } else if (cmd === "toggle-popover" && typeof target.togglePopover === "function") {
        target.togglePopover();
      }
    });
  }

  // 2. Dialog light-dismiss fallback (HTMLDialogElement.prototype.closedBy)
  if (!("closedBy" in HTMLDialogElement.prototype)) {
    const outside = (e, dialog) => {
      const r = dialog.getBoundingClientRect();
      return e.clientX < r.left || e.clientX > r.right || e.clientY < r.top || e.clientY > r.bottom;
    };
    for (const dialog of document.querySelectorAll('dialog[closedby="any"]')) {
      let pressedOutside = false;
      dialog.addEventListener("pointerdown", (e) => {
        pressedOutside = outside(e, dialog);
      });
      dialog.addEventListener("pointerup", (e) => {
        if (pressedOutside && outside(e, dialog)) dialog.close();
      });
    }
  }

  // 3. Reset dialog.returnValue & stop media when any dialog closes
  for (const dialog of document.querySelectorAll("dialog")) {
    dialog.addEventListener("close", () => {
      dialog.returnValue = "";
      for (const v of dialog.querySelectorAll("video")) v.pause();
      for (const frame of dialog.querySelectorAll("iframe[data-src]")) {
        frame.removeAttribute("src");
      }
    });
  }

  // 4. The watch button is the only playback trigger.
  const trailerDialog = document.getElementById("trailer-dialog");
  if (trailerDialog) {
    document.addEventListener("click", (event) => {
      if (!event.target.closest('[commandfor="trailer-dialog"][command="show-modal"]')) return;
      const video = trailerDialog.querySelector("video");
      if (video) video.play().catch(() => {}); // Native controls remain available.
      const frame = trailerDialog.querySelector("iframe[data-src]");
      if (frame && !frame.getAttribute("src")) {
        frame.setAttribute("src", frame.dataset.src);
      }
    });
  }

  // 5. Responsive Navbar via ResizeObserver (no hardcoded breakpoint)
  function initNavbar(header) {
    const inner = header.querySelector(".header-inner");
    const menu = header.querySelector(".site-menu");
    const button = header.querySelector(".menu-button");
    if (!inner || !menu || !button) return;
    const nativePopover = typeof menu.showPopover === "function";
    if (!nativePopover) {
      const toggle = open => {
        menu.classList.toggle("menu-open", open);
        button.setAttribute("aria-expanded", String(open));
      };
      toggle(false);
      button.addEventListener("click", () => toggle(!menu.classList.contains("menu-open")));
      document.addEventListener("click", event => {
        if (!button.contains(event.target)) toggle(false);
      });
      header.addEventListener("focusout", event => {
        if (!header.contains(event.relatedTarget)) toggle(false);
      });
      header.addEventListener("keydown", event => {
        if (event.key === "Escape" && menu.classList.contains("menu-open")) {
          toggle(false);
          button.focus();
        }
      });
    }

    let lastCollapsedWidth = 0;

    const measure = () => {
      const wasWide = header.classList.contains("is-wide");
      if (!wasWide && inner.clientWidth <= lastCollapsedWidth) return;

      const wasOpen = !wasWide && nativePopover && menu.matches(":popover-open");
      header.classList.add("is-measuring");
      header.classList.add("is-wide");
      menu.removeAttribute("popover");

      const fits = inner.scrollWidth <= inner.clientWidth + 1;
      if (!fits) {
        header.classList.remove("is-wide");
        if (nativePopover) menu.setAttribute("popover", "auto");
        lastCollapsedWidth = inner.clientWidth;
        if (wasOpen && typeof menu.showPopover === "function") {
          try {
            menu.showPopover();
          } catch {}
        }
      } else {
        lastCollapsedWidth = 0;
        if (!nativePopover) {
          menu.classList.remove("menu-open");
          button.setAttribute("aria-expanded", "false");
        }
      }

      requestAnimationFrame(() => header.classList.remove("is-measuring"));
    };

    const ro = new ResizeObserver(measure);
    ro.observe(header);
    ro.observe(menu);
    if (document.fonts?.ready) document.fonts.ready.then(measure);
    measure();
  }

  for (const header of document.querySelectorAll(".site-header")) {
    initNavbar(header);
  }

  // 6. Scroll-Snap Looping Carousel with Markers & Polite Live Status
  function initCarousel(root) {
    const track = root.querySelector(".sl-carousel-track");
    const prevBtn = root.querySelector('[data-direction="previous"]');
    const nextBtn = root.querySelector('[data-direction="next"]');
    const markersNav = root.querySelector(".sl-carousel-markers");
    const statusEl = root.querySelector('[role="status"]');
    if (!track) return;

    const slides = Array.from(track.children);
    const count = slides.length;
    const markers = [];
    if (markersNav) {
      markersNav.replaceChildren();
      slides.forEach((slide, idx) => {
        const btn = document.createElement("button");
        btn.type = "button";
        btn.setAttribute("aria-label", slide.dataset.markerName || `Go to slide ${idx + 1}`);
        btn.addEventListener("click", () => goToIndex(idx, true));
        markersNav.append(btn);
        markers.push(btn);
      });
    }

    const prefersReduced = () => window.matchMedia("(prefers-reduced-motion: reduce)").matches;

    const nearestIndex = () => {
      const center = track.scrollLeft + track.clientWidth / 2;
      let best = 0;
      let bestDist = Infinity;
      for (let i = 0; i < count; i++) {
        const el = slides[i];
        const dist = Math.abs(el.offsetLeft + el.offsetWidth / 2 - center);
        if (dist < bestDist) {
          bestDist = dist;
          best = i;
        }
      }
      return best;
    };

    let settledIndex = -1;
    let pendingIndex = null;
    let rafId = 0;

    const spotlightBg = document.getElementById("spotlight-backdrop");
    const spotlightCounter = document.getElementById("spotlight-counter");

    const setActiveVisual = (idx) => {
      slides.forEach((s, i) => {
        s.dataset.active = String(i === idx);
      });
      markers.forEach((m, i) => {
        if (i === idx) m.setAttribute("aria-current", "true");
        else m.removeAttribute("aria-current");
      });
      const active = slides[idx];
      if (spotlightBg && active?.dataset.bg) {
        spotlightBg.src = active.dataset.bg;
      }
      if (spotlightCounter) {
        const num = String(idx + 1).padStart(2, "0");
        const total = String(count).padStart(2, "0");
        spotlightCounter.textContent = `${num} / ${total}`;
      }
    };

    const scrollToSlide = (el, instant = false) => {
      const targetLeft = el.offsetLeft + el.offsetWidth / 2 - track.clientWidth / 2;
      // A fractional scrollBy can snap to the next slide even when centered.
      track.scrollTo({
        left: Math.round(targetLeft),
        behavior: instant || prefersReduced() ? "instant" : "smooth",
      });
    };

    // Bring the opposite end alongside the selected slide at each wrap point.
    // Move it only when scrolling has finished so touch swipes stay native.
    const centerSlide = (idx) => {
      if (count >= 3) {
        slides[0].style.order = idx === count - 1 ? "1" : "";
        slides[count - 1].style.order = idx === 0 ? "-1" : "";
      }
      scrollToSlide(slides[idx], true);
    };

    const goToIndex = (idx, direct = false) => {
      const base = pendingIndex ?? settledIndex;
      if (direct || pendingIndex !== null || Math.abs(idx - base) > 1) {
        pendingIndex = null;
        centerSlide(idx);
        setActiveVisual(idx);
        settledIndex = idx;
        return;
      }
      pendingIndex = idx;
      scrollToSlide(slides[idx]);
    };

    const step = (dir) => goToIndex(((pendingIndex ?? settledIndex) + dir + count) % count);

    prevBtn?.addEventListener("click", () => step(-1));
    nextBtn?.addEventListener("click", () => step(1));

    const onSettle = (announce) => {
      const idx = nearestIndex();
      pendingIndex = null;
      setActiveVisual(idx);
      if (idx !== settledIndex) centerSlide(idx);
      if (announce && idx !== settledIndex && statusEl) {
        statusEl.textContent = slides[idx].querySelector(".sl-shot-trigger").dataset.lightboxTitle;
      }
      settledIndex = idx;
    };

    track.addEventListener("scroll", () => {
      if (pendingIndex !== null || rafId) return;
      rafId = requestAnimationFrame(() => {
        rafId = 0;
        setActiveVisual(nearestIndex());
      });
    }, { passive: true });

    if ("onscrollend" in track) {
      track.addEventListener("scrollend", () => onSettle(true));
    } else {
      let timer;
      track.addEventListener("scroll", () => {
        clearTimeout(timer);
        timer = setTimeout(() => onSettle(true), 140);
      }, { passive: true });
    }

    // Center slide 0 silently on load
    centerSlide(0);
    setActiveVisual(0);
    settledIndex = 0;
    new ResizeObserver(() => centerSlide(settledIndex)).observe(track);
    track.addEventListener("keydown", (event) => {
      if (event.key === "ArrowLeft" || event.key === "ArrowRight") {
        event.preventDefault();
        step(event.key === "ArrowLeft" ? -1 : 1);
      }
    });

    const lightbox = document.getElementById("sl-lightbox");
    if (!lightbox) return;
    const lbImg = lightbox.querySelector("img");
    const lbTitle = lightbox.querySelector("#sl-lightbox-title");
    let selected = 0;
    const showShot = (idx) => {
      selected = (idx + count) % count;
      const trigger = slides[selected].querySelector("[data-lightbox-src]");
      lbImg.src = trigger.dataset.lightboxSrc;
      lbImg.alt = trigger.dataset.lightboxAlt;
      lbTitle.textContent = trigger.dataset.lightboxTitle;
    };
    slides.forEach((slide, idx) => {
      slide.querySelector("[data-lightbox-src]").addEventListener("click", () => {
        showShot(idx);
        lightbox.showModal();
      });
    });
    lightbox.querySelector('[data-direction="previous"]').addEventListener("click", () => showShot(selected - 1));
    lightbox.querySelector('[data-direction="next"]').addEventListener("click", () => showShot(selected + 1));
    lightbox.addEventListener("keydown", (event) => {
      if (event.key === "ArrowLeft") showShot(selected - 1);
      if (event.key === "ArrowRight") showShot(selected + 1);
    });
    lightbox.addEventListener("close", () => {
      goToIndex(selected, true);
      slides[selected].querySelector("button").focus({ preventScroll: true });
    });
  }

  for (const carousel of document.querySelectorAll(".sl-carousel")) {
    initCarousel(carousel);
  }

  // 7. Copy the ZIP verification command.
  document.addEventListener("click", async (event) => {
    const btn = event.target.closest("[data-copy]");
    if (!btn) return;
    const label = btn.querySelector(".copy-label") || btn;
    const original = btn.dataset.copyOriginal || label.textContent;
    btn.dataset.copyOriginal = original;
    try {
      await navigator.clipboard.writeText(btn.dataset.copy);
      label.textContent = "Copied";
    } catch {
      label.textContent = "Copy manually";
    }
    setTimeout(() => {
      label.textContent = original;
    }, 1800);
  });
})();
