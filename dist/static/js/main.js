/* Bright Harmonics — interactions (no dependencies) */
(function () {
  "use strict";

  var doc = document;
  var root = doc.documentElement;
  root.classList.add("js");

  var reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* ---------------------------------------------------------------------
     Header state
     --------------------------------------------------------------------- */
  var header = doc.querySelector("[data-header]");
  var isHome = doc.body.classList.contains("page-home");

  function onScroll() {
    if (!header) return;
    if (!isHome) return;
    header.classList.toggle("is-solid", window.scrollY > 60);
  }
  if (isHome) {
    onScroll();
    window.addEventListener("scroll", onScroll, { passive: true });
  }

  /* ---------------------------------------------------------------------
     Mobile navigation
     --------------------------------------------------------------------- */
  var menuBtn = doc.querySelector("[data-menu]");
  var nav = doc.getElementById("nav");

  function setNav(open) {
    if (!nav || !menuBtn) return;
    nav.classList.toggle("is-open", open);
    doc.body.classList.toggle("nav-open", open);
    menuBtn.setAttribute("aria-expanded", open ? "true" : "false");
    if (open) {
      var first = nav.querySelector("a");
      if (first) first.focus({ preventScroll: true });
    }
  }

  if (menuBtn && nav) {
    menuBtn.addEventListener("click", function () {
      setNav(!nav.classList.contains("is-open"));
    });
    nav.addEventListener("click", function (e) {
      if (e.target.closest("a")) setNav(false);
    });
    doc.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && nav.classList.contains("is-open")) {
        setNav(false);
        menuBtn.focus();
      }
    });
  }

  /* ---------------------------------------------------------------------
     Scroll reveal
     --------------------------------------------------------------------- */
  var reveals = Array.prototype.slice.call(doc.querySelectorAll(".reveal"));
  if ("IntersectionObserver" in window && !reduceMotion) {
    var io = new IntersectionObserver(
      function (entries) {
        entries.forEach(function (entry) {
          if (entry.isIntersecting) {
            entry.target.classList.add("in");
            io.unobserve(entry.target);
          }
        });
      },
      { rootMargin: "0px 0px -8% 0px", threshold: 0.08 }
    );
    reveals.forEach(function (el) { io.observe(el); });
  } else {
    reveals.forEach(function (el) { el.classList.add("in"); });
  }

  /* ---------------------------------------------------------------------
     Lightbox
     --------------------------------------------------------------------- */
  var lightbox = doc.querySelector("[data-lightbox]");
  var stage = doc.querySelector("[data-lightbox-stage]");
  var counter = doc.querySelector("[data-lightbox-count]");
  var prevBtn = doc.querySelector("[data-lightbox-prev]");
  var nextBtn = doc.querySelector("[data-lightbox-next]");
  var lastFocus = null;
  var galleryItems = [];
  var galleryIndex = -1;

  if (lightbox && stage) {
    var close = function () {
      lightbox.hidden = true;
      doc.body.style.overflow = "";
      stage.innerHTML = "";
      if (lastFocus) lastFocus.focus({ preventScroll: true });
    };

    var renderImage = function (index) {
      var item = galleryItems[index];
      if (!item) return;
      var img = doc.createElement("img");
      img.src = item.dataset.src;
      img.alt = item.dataset.caption || "";
      var cap = doc.createElement("figcaption");
      cap.textContent = item.dataset.caption || "";
      stage.innerHTML = "";
      stage.appendChild(img);
      if (item.dataset.caption) stage.appendChild(cap);
      galleryIndex = index;
      if (counter) counter.textContent = index + 1 + " / " + galleryItems.length;
      if (prevBtn) prevBtn.hidden = galleryItems.length < 2;
      if (nextBtn) nextBtn.hidden = galleryItems.length < 2;
    };

    var openVideo = function (trigger) {
      var video = doc.createElement("video");
      video.src = trigger.dataset.video;
      video.poster = trigger.dataset.poster || "";
      video.controls = true;
      video.autoplay = true;
      video.playsInline = true;
      video.setAttribute("preload", "none");
      stage.innerHTML = "";
      stage.appendChild(video);
      if (counter) counter.textContent = trigger.dataset.title || "";
      if (prevBtn) prevBtn.hidden = true;
      if (nextBtn) nextBtn.hidden = true;
      galleryIndex = -1;
      lightbox.hidden = false;
      doc.body.style.overflow = "hidden";
      var closeBtn = lightbox.querySelector("[data-lightbox-close]");
      if (closeBtn) closeBtn.focus({ preventScroll: true });
    };

    var openGallery = function (trigger) {
      galleryItems = Array.prototype.filter.call(
        doc.querySelectorAll("[data-gallery] .g-item"),
        function (el) { return !el.classList.contains("is-hidden"); }
      );
      var index = galleryItems.indexOf(trigger);
      renderImage(index < 0 ? 0 : index);
      lightbox.hidden = false;
      doc.body.style.overflow = "hidden";
      var closeBtn = lightbox.querySelector("[data-lightbox-close]");
      if (closeBtn) closeBtn.focus({ preventScroll: true });
    };

    doc.addEventListener("click", function (e) {
      var vid = e.target.closest("[data-video]");
      if (vid) {
        lastFocus = vid;
        openVideo(vid);
        return;
      }
      var img = e.target.closest("[data-gallery] .g-item");
      if (img) {
        lastFocus = img;
        openGallery(img);
      }
    });

    lightbox.addEventListener("click", function (e) {
      if (e.target.closest("[data-lightbox-close]")) close();
    });

    if (prevBtn) {
      prevBtn.addEventListener("click", function () {
        if (galleryIndex < 0) return;
        renderImage((galleryIndex - 1 + galleryItems.length) % galleryItems.length);
      });
    }
    if (nextBtn) {
      nextBtn.addEventListener("click", function () {
        if (galleryIndex < 0) return;
        renderImage((galleryIndex + 1) % galleryItems.length);
      });
    }

    doc.addEventListener("keydown", function (e) {
      if (lightbox.hidden) return;
      if (e.key === "Escape") { close(); return; }
      if (galleryIndex < 0) return;
      if (e.key === "ArrowLeft") {
        renderImage((galleryIndex - 1 + galleryItems.length) % galleryItems.length);
      } else if (e.key === "ArrowRight") {
        renderImage((galleryIndex + 1) % galleryItems.length);
      }
    });
  }

  /* ---------------------------------------------------------------------
     Gallery filters
     --------------------------------------------------------------------- */
  var chips = Array.prototype.slice.call(doc.querySelectorAll("[data-filter]"));
  var galleryGrid = doc.querySelector("[data-gallery]");

  if (chips.length && galleryGrid) {
    chips.forEach(function (chip) {
      chip.addEventListener("click", function () {
        var filter = chip.dataset.filter;
        chips.forEach(function (c) {
          var active = c === chip;
          c.classList.toggle("is-active", active);
          c.setAttribute("aria-pressed", active ? "true" : "false");
        });
        Array.prototype.forEach.call(galleryGrid.querySelectorAll(".g-item"), function (item) {
          var match = filter === "all" || item.classList.contains("cat-" + filter);
          item.classList.toggle("is-hidden", !match);
        });
      });
    });
  }

  /* ---------------------------------------------------------------------
     Audio player
     --------------------------------------------------------------------- */
  var audio = new Audio();
  audio.preload = "none";
  var currentTrack = null;

  var PLAY_ICON = '<svg viewBox="0 0 24 24" aria-hidden="true" class="icon"><path d="M8 5.5v13l11-6.5z" fill="currentColor"/></svg>';
  var PAUSE_ICON = '<svg viewBox="0 0 24 24" aria-hidden="true" class="icon"><rect x="7" y="5" width="3.2" height="14" fill="currentColor"/><rect x="13.8" y="5" width="3.2" height="14" fill="currentColor"/></svg>';

  function fmt(seconds) {
    if (!isFinite(seconds) || seconds < 0) return "0:00";
    var m = Math.floor(seconds / 60);
    var s = Math.floor(seconds % 60);
    return m + ":" + (s < 10 ? "0" : "") + s;
  }

  var tracks = Array.prototype.slice.call(doc.querySelectorAll("[data-track]"));

  function paintTrack(track) {
    var bar = track.querySelector("[data-progress]");
    var time = track.querySelector("[data-time]");
    if (!bar || !time) return;
    var ratio = audio.duration ? audio.currentTime / audio.duration : 0;
    bar.style.width = Math.min(100, ratio * 100) + "%";
    time.textContent = fmt(audio.currentTime);
  }

  tracks.forEach(function (track) {
    var button = track.querySelector("[data-play]");
    var bar = track.querySelector(".track-bar");
    if (!button) return;

    button.addEventListener("click", function () {
      if (currentTrack === track && !audio.paused) {
        audio.pause();
        return;
      }
      if (currentTrack !== track) {
        if (currentTrack) {
          currentTrack.classList.remove("is-playing");
          var oldBtn = currentTrack.querySelector("[data-play]");
          if (oldBtn) oldBtn.innerHTML = PLAY_ICON;
          var oldBar = currentTrack.querySelector("[data-progress]");
          if (oldBar) oldBar.style.width = "0%";
          var oldTime = currentTrack.querySelector("[data-time]");
          if (oldTime) oldTime.textContent = "0:00";
        }
        audio.src = track.dataset.src;
        audio.currentTime = 0;
        currentTrack = track;
      }
      audio.play().catch(function () { /* autoplay blocked */ });
    });

    if (bar) {
      bar.addEventListener("click", function (e) {
        if (currentTrack !== track || !audio.duration) return;
        var rect = bar.getBoundingClientRect();
        var ratio = (e.clientX - rect.left) / rect.width;
        audio.currentTime = Math.max(0, Math.min(1, ratio)) * audio.duration;
      });
    }
  });

  audio.addEventListener("play", function () {
    if (currentTrack) {
      currentTrack.classList.add("is-playing");
      var btn = currentTrack.querySelector("[data-play]");
      if (btn) btn.innerHTML = PAUSE_ICON;
    }
  });
  audio.addEventListener("pause", function () {
    if (currentTrack) {
      currentTrack.classList.remove("is-playing");
      var btn = currentTrack.querySelector("[data-play]");
      if (btn) btn.innerHTML = PLAY_ICON;
    }
  });
  audio.addEventListener("timeupdate", function () {
    if (currentTrack) paintTrack(currentTrack);
  });
  audio.addEventListener("loadedmetadata", function () {
    if (currentTrack) paintTrack(currentTrack);
  });
  audio.addEventListener("ended", function () {
    if (currentTrack) paintTrack(currentTrack);
  });

  /* ---------------------------------------------------------------------
     Contact form (Web3Forms)
     --------------------------------------------------------------------- */
  var form = doc.querySelector("[data-form]");
  if (form) {
    var note = form.querySelector("[data-form-note]");
    var button = form.querySelector('button[type="submit"]');
    var key = form.querySelector('input[name="access_key"]');

    function say(text, ok) {
      if (!note) return;
      note.textContent = text;
      note.hidden = false;
      note.style.borderLeftColor = ok ? "" : "#b2463b";
      note.focus();
    }

    form.addEventListener("submit", function (e) {
      if (!("fetch" in window) || !window.FormData) return; // native POST fallback

      if (!key || !key.value) {
        e.preventDefault();
        say(form.dataset.error, false);
        return;
      }

      e.preventDefault();
      var payload = {};
      new FormData(form).forEach(function (value, name) {
        if (name !== "botcheck") payload[name] = value;
      });

      if (button) { button.disabled = true; button.style.opacity = "0.6"; }
      if (note) note.hidden = true;

      fetch(form.action, {
        method: "POST",
        headers: { "Content-Type": "application/json", Accept: "application/json" },
        body: JSON.stringify(payload)
      })
        .then(function (res) { return res.json(); })
        .then(function (json) {
          if (!json.success) throw new Error(json.message || "send failed");
          form.reset();
          say(form.dataset.success, true);
        })
        .catch(function () {
          say(form.dataset.error, false);
        })
        .finally(function () {
          if (button) { button.disabled = false; button.style.opacity = ""; }
        });
    });
  }
})();
