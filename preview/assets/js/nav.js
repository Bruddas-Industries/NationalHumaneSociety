// Mobile menu toggle + active-link highlighting + preview-flag dismissal +
// transparent-header-over-video on the homepage
(function () {
  // Preview flag — dismiss on click of the X, persist for the session
  const flag = document.getElementById('previewFlag');
  if (flag) {
    if (sessionStorage.getItem('nhs-preview-flag-dismissed') === '1') {
      flag.classList.add('is-dismissed');
    }
    const closeBtn = flag.querySelector('.preview-flag-close');
    if (closeBtn) {
      closeBtn.addEventListener('click', (e) => {
        e.stopPropagation();
        flag.classList.add('is-dismissed');
        try { sessionStorage.setItem('nhs-preview-flag-dismissed', '1'); } catch (_) {}
      });
    }
  }

  // Transparent-on-video header (home and raffle home).
  // Header starts transparent over the video hero, then transitions to solid
  // white once the user scrolls past the threshold.
  if (document.body.classList.contains('header-over-hero')) {
    const header = document.querySelector('.site-header');
    if (header) {
      const THRESHOLD = 60;
      const updateHeader = () => {
        if (window.scrollY < THRESHOLD) header.classList.add('at-top');
        else header.classList.remove('at-top');
      };
      updateHeader();
      window.addEventListener('scroll', updateHeader, { passive: true });
    }
  }

  const header = document.querySelector('.site-header');
  const toggle = document.querySelector('.menu-toggle');
  if (toggle && header) {
    toggle.addEventListener('click', () => {
      header.classList.toggle('is-open');
      // Freeze the page behind the open menu so swipes scroll the menu only.
      document.documentElement.classList.toggle('menu-open', header.classList.contains('is-open'));
      toggle.setAttribute('aria-expanded', String(header.classList.contains('is-open')));
      // When the mobile menu is open over the video hero, force the header
      // out of its transparent state so dropdown items remain readable.
      if (header.classList.contains('is-open')) header.classList.remove('at-top');
      else if (document.body.classList.contains('header-over-hero') && window.scrollY < 60) {
        header.classList.add('at-top');
      }
    });
  }

  // Highlight current page in nav
  const path = location.pathname.split('/').pop() || 'index.html';
  document.querySelectorAll('.nav-link, .nav-dropdown a').forEach((a) => {
    const href = a.getAttribute('href');
    if (href === path) a.classList.add('is-active');
  });

  // Donate widget interactions (preview only). The boxes on other pages link to
  // the Donate page with the chosen amount and frequency, and its form starts
  // with them selected.
  document.querySelectorAll('.donate-widget').forEach((widget) => {
    const cta = widget.querySelector('.donate-cta');
    const mode = () => {
      const active = widget.querySelector('.donate-toggle button.is-active');
      return (active && active.dataset.mode) || 'monthly';
    };
    const updateCta = () => {
      if (!cta) return;
      const btn = widget.querySelector('.amount-btn.is-active');
      const amount = btn ? btn.dataset.amount : null;
      const suffix = mode() === 'monthly' ? ' monthly' : '';
      // The Donate page's button keeps its heart: only its label changes, with no arrow
      const label = cta.querySelector('.donate-cta-label');
      const arrow = label ? '' : ' →';
      (label || cta).textContent = amount && amount !== 'other'
        ? `Donate $${amount}${suffix}${arrow}`
        : `Donate${suffix}${arrow}`;
      if (cta.tagName === 'A' && amount) {
        cta.href = `donate.html?${new URLSearchParams({ amount, mode: mode() })}#donation`;
      }
    };
    widget.querySelectorAll('.amount-btn').forEach((btn) => {
      btn.addEventListener('click', (e) => {
        e.preventDefault();
        widget.querySelectorAll('.amount-btn').forEach((b) => b.classList.remove('is-active'));
        btn.classList.add('is-active');
        updateCta();
      });
    });
    widget.querySelectorAll('.donate-toggle button').forEach((btn) => {
      btn.addEventListener('click', (e) => {
        e.preventDefault();
        widget.querySelectorAll('.donate-toggle button').forEach((b) => b.classList.remove('is-active'));
        btn.classList.add('is-active');
        updateCta();
      });
    });
    if (widget.matches('.donate-form')) {
      const params = new URLSearchParams(location.search);
      const preset = (selector, key, value) => {
        const pick = [...widget.querySelectorAll(selector)].find((b) => b.dataset[key] === value);
        if (!pick) return;
        widget.querySelectorAll(selector).forEach((b) => b.classList.remove('is-active'));
        pick.classList.add('is-active');
      };
      preset('.donate-toggle button', 'mode', params.get('mode'));
      preset('.amount-btn', 'amount', params.get('amount'));
    }
    updateCta();
  });

  // Loading states for embedded videos and posts: the paw loader fades out
  // when the iframe has loaded; after 10 s without that, it offers a link.
  // Instagram's script swaps its blockquote for an iframe later, so watch for it.
  function watchEmbed(box) {
    const done = () => { box.classList.add('is-loaded'); box.classList.remove('is-slow'); };
    const hook = (frame) => {
      frame.addEventListener('load', done, { once: true });
    };
    const frame = box.querySelector('iframe');
    if (frame) hook(frame);
    else {
      const mo = new MutationObserver(() => {
        const f = box.querySelector('iframe');
        if (f) { mo.disconnect(); hook(f); }
      });
      mo.observe(box, { childList: true, subtree: true });
    }
    // Start the 10 s clock only once the embed is on screen: lazy iframes
    // further down the page don't begin loading until they're scrolled to.
    const startClock = () => setTimeout(() => {
      if (!box.classList.contains('is-loaded')) box.classList.add('is-slow');
    }, 10000);
    if ('IntersectionObserver' in window) {
      const io = new IntersectionObserver((entries) => {
        if (entries.some((e) => e.isIntersecting)) { io.disconnect(); startClock(); }
      });
      io.observe(box);
    } else startClock();
  }
  document.querySelectorAll('[data-embed]').forEach(watchEmbed);

  // Educational video carousel: arrows page through the cards, and a card
  // plays its video in place (one at a time) instead of opening YouTube.
  document.querySelectorAll('[data-carousel]').forEach((carousel) => {
    const track = carousel.querySelector('.short-track');
    if (!track) return;
    const prev = carousel.querySelector('.carousel-btn[data-dir="-1"]');
    const next = carousel.querySelector('.carousel-btn[data-dir="1"]');
    const updateArrows = () => {
      const max = track.scrollWidth - track.clientWidth - 2;
      if (prev) prev.disabled = track.scrollLeft <= 2;
      if (next) next.disabled = track.scrollLeft >= max;
    };
    carousel.querySelectorAll('.carousel-btn').forEach((btn) => {
      btn.addEventListener('click', () => {
        track.scrollBy({ left: Number(btn.dataset.dir) * track.clientWidth });
      });
    });
    track.addEventListener('scroll', updateArrows, { passive: true });
    window.addEventListener('resize', updateArrows);
    updateArrows();

    // Thumbnails: show the play button and title once the image is in
    track.querySelectorAll('a.short-card').forEach((card) => {
      const img = card.querySelector('img');
      const ready = () => card.classList.add('thumb-ready');
      if (!img || (img.complete && img.naturalWidth)) ready();
      else { img.addEventListener('load', ready, { once: true }); img.addEventListener('error', ready, { once: true }); }
    });

    let playing = null; // { player, card }: the card goes back when another video starts
    track.querySelectorAll('a.short-card').forEach((card) => {
      card.addEventListener('click', (e) => {
        e.preventDefault();
        if (playing) playing.player.replaceWith(playing.card);
        const player = document.createElement('div');
        player.className = 'short-card is-playing';
        const iframe = document.createElement('iframe');
        iframe.src = `https://www.youtube-nocookie.com/embed/${card.dataset.video}?autoplay=1&playsinline=1&rel=0`;
        iframe.title = card.querySelector('.short-title')?.textContent || 'Video';
        iframe.allow = 'autoplay; encrypted-media; picture-in-picture; fullscreen';
        iframe.allowFullscreen = true;
        // YouTube refuses to play embeds that arrive without a referrer (error 153).
        iframe.referrerPolicy = 'strict-origin-when-cross-origin';
        const loader = card.querySelector('.embed-loader');
        if (loader) player.appendChild(loader.cloneNode(true));
        player.appendChild(iframe);
        card.replaceWith(player);
        watchEmbed(player);
        playing = { player, card };
      });
    });
  });

  // Photo strips (prize cards, entry-page heroes): arrows and dots page
  // through the cars, wrapping round at the ends; swiping works through the
  // scroll container itself. With data-autoplay="ms" the strip also moves on
  // by itself, pausing while the pointer or keyboard focus is on it, and
  // never for visitors who ask for reduced motion.
  const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  document.querySelectorAll('[data-gallery]').forEach((gallery) => {
    const track = gallery.querySelector('.prize-slides');
    const count = track ? track.children.length : 0;
    if (count < 2) return;
    const dots = [...gallery.querySelectorAll('.gallery-dots button')];
    const current = () => Math.round(track.scrollLeft / track.clientWidth);
    const go = (i) => track.scrollTo({ left: ((i + count) % count) * track.clientWidth });

    const delay = Number(gallery.dataset.autoplay) || 0;
    let timer = null;
    let paused = false;
    const restart = () => {
      if (!delay || reduceMotion) return;
      clearInterval(timer);
      timer = setInterval(() => {
        if (!paused && !document.hidden) go(current() + 1);
      }, delay);
    };
    gallery.addEventListener('mouseenter', () => { paused = true; });
    gallery.addEventListener('mouseleave', () => { paused = false; restart(); });
    gallery.addEventListener('focusin', () => { paused = true; });
    gallery.addEventListener('focusout', () => { paused = false; restart(); });
    track.addEventListener('touchstart', restart, { passive: true });

    const step = (i) => { go(i); restart(); };
    gallery.querySelector('.gallery-prev').addEventListener('click', () => step(current() - 1));
    gallery.querySelector('.gallery-next').addEventListener('click', () => step(current() + 1));
    dots.forEach((dot, i) => dot.addEventListener('click', () => step(i)));
    track.addEventListener('scroll', () => {
      const i = current();
      dots.forEach((dot, j) => dot.classList.toggle('is-active', i === j));
    }, { passive: true });
    restart();
  });

  // FAQ cards: ease the answer open and closed instead of snapping. The
  // <details> element still works on its own if this script doesn't run.
  document.querySelectorAll('.faq-card').forEach((card) => {
    const summary = card.querySelector('summary');
    const answer = card.querySelector('.faq-a');
    if (!summary || !answer) return;
    // Animate from the current height to the target; reading offsetHeight
    // between the two forces the start value to apply, so the motion begins
    // on the first frame.
    const animate = (from, to, done) => {
      card.classList.remove('is-animating');
      answer.style.height = from + 'px';
      answer.style.opacity = to ? '0' : '1';
      void answer.offsetHeight;
      card.classList.add('is-animating');
      answer.style.height = to + 'px';
      answer.style.opacity = to ? '1' : '0';
      let ended = false;
      const end = () => {
        if (ended) return;
        ended = true;
        if (done) done();
        card.classList.remove('is-animating');
        answer.style.height = '';
        answer.style.opacity = '';
      };
      answer.addEventListener('transitionend', (ev) => { if (ev.propertyName === 'height') end(); }, { once: true });
      setTimeout(end, 400);
    };
    summary.addEventListener('click', (e) => {
      if (reduceMotion || card.classList.contains('is-animating')) return;
      e.preventDefault();
      if (card.open) {
        animate(answer.offsetHeight, 0, () => { card.open = false; });
      } else {
        card.open = true;
        animate(0, answer.scrollHeight);
      }
    });
  });

  // Educational Messages: filter the article cards by category and show
  // them a page at a time ("Show more").
  document.querySelectorAll('[data-post-filter]').forEach((box) => {
    const cards = [...box.querySelectorAll('[data-post-grid] .post-card')];
    const chips = [...box.querySelectorAll('.filter-chip')];
    const more = box.querySelector('[data-show-more]');
    const pageSize = Number(box.dataset.pageSize) || 12;
    let filter = 'all';
    let shown = pageSize;
    const render = () => {
      const matching = cards.filter((c) => filter === 'all' || c.dataset.category === filter);
      cards.forEach((c) => { c.hidden = true; });
      matching.slice(0, shown).forEach((c) => { c.hidden = false; });
      if (more) {
        const left = Math.max(0, matching.length - shown);
        more.hidden = left === 0;
        more.textContent = `Show more articles (${left} more)`;
      }
    };
    chips.forEach((chip) => chip.addEventListener('click', () => {
      filter = chip.dataset.filter;
      shown = pageSize;
      chips.forEach((c) => {
        c.classList.toggle('is-active', c === chip);
        c.setAttribute('aria-pressed', String(c === chip));
      });
      render();
    }));
    if (more) more.addEventListener('click', () => {
      const total = cards.filter((c) => filter === 'all' || c.dataset.category === filter).length;
      shown = Math.min(shown + pageSize, total);
      render();
    });
    render();
  });

  // Instagram posts (Videos & More): open Instagram's own embed in a pop-up,
  // so videos play without leaving the page. Esc, the close button or a click
  // outside closes it.
  const igPosts = document.querySelectorAll('a.ig-post[data-ig]');
  if (igPosts.length) {
    const modal = document.createElement('div');
    modal.className = 'ig-modal';
    modal.hidden = true;
    modal.innerHTML = '<div class="ig-modal-box" role="dialog" aria-modal="true" aria-label="Instagram post">' +
      '<button type="button" class="ig-modal-close" aria-label="Close">×</button><div class="ig-modal-frame" data-embed></div></div>';
    document.body.appendChild(modal);
    const frameBox = modal.querySelector('.ig-modal-frame');
    let lastFocus = null;
    const close = () => {
      modal.hidden = true;
      frameBox.innerHTML = '';
      frameBox.classList.remove('is-loaded', 'is-slow');
      document.documentElement.classList.remove('menu-open');
      if (lastFocus) lastFocus.focus();
    };
    igPosts.forEach((post) => post.addEventListener('click', (e) => {
      e.preventDefault();
      lastFocus = post;
      const loader = post.querySelector('.embed-loader');
      frameBox.innerHTML = '';
      if (loader) frameBox.appendChild(loader.cloneNode(true));
      const iframe = document.createElement('iframe');
      iframe.src = `https://www.instagram.com/${post.dataset.ig}/embed/captioned/`;
      iframe.title = 'Instagram post';
      iframe.allow = 'autoplay; encrypted-media; picture-in-picture; fullscreen';
      iframe.allowFullscreen = true;
      frameBox.appendChild(iframe);
      watchEmbed(frameBox);
      modal.hidden = false;
      document.documentElement.classList.add('menu-open');
      modal.querySelector('.ig-modal-close').focus();
    }));
    modal.addEventListener('click', (e) => { if (e.target === modal || e.target.closest('.ig-modal-close')) close(); });
    document.addEventListener('keydown', (e) => { if (e.key === 'Escape' && !modal.hidden) close(); });
  }

  // Raffle home page: the "Enter Our Sweepstakes!" pop-up opens a moment
  // after the page loads, once per visit. Esc, the close button or a click
  // outside closes it.
  const rafflePopup = document.querySelector('[data-raffle-popup]');
  if (rafflePopup) {
    let seen = false;
    try { seen = sessionStorage.getItem('nhs-raffle-popup-seen') === '1'; } catch (_) {}
    let lastFocus = null;
    const close = () => {
      rafflePopup.classList.remove('is-open');
      document.documentElement.classList.remove('menu-open');
      setTimeout(() => { rafflePopup.hidden = true; }, 250);
      if (lastFocus) lastFocus.focus();
    };
    if (!seen) {
      setTimeout(() => {
        lastFocus = document.activeElement;
        rafflePopup.hidden = false;
        document.documentElement.classList.add('menu-open');
        requestAnimationFrame(() => rafflePopup.classList.add('is-open'));
        rafflePopup.querySelector('.rh-popup-close').focus();
        try { sessionStorage.setItem('nhs-raffle-popup-seen', '1'); } catch (_) {}
      }, 1200);
    }
    rafflePopup.addEventListener('click', (e) => { if (e.target === rafflePopup || e.target.closest('.rh-popup-close')) close(); });
    document.addEventListener('keydown', (e) => { if (e.key === 'Escape' && !rafflePopup.hidden) close(); });
  }

  // Long stories (Donations Helping Animals): expand / collapse with a
  // smooth height animation. When collapsing, the page scrolls with it so the
  // button stays where it is under the pointer, instead of jumping.
  document.querySelectorAll('[data-story-toggle]').forEach((btn) => {
    const text = btn.parentElement.querySelector('[data-collapsible]');
    if (!text) return;
    const label = btn.innerHTML;
    let closedHeight = text.offsetHeight;
    let busy = false;
    const animate = (from, to, onFrame, done) => {
      if (reduceMotion) { done(); return; }
      const start = performance.now();
      const duration = 420;
      const ease = (t) => 1 - Math.pow(1 - t, 3);
      text.style.maxHeight = from + 'px';
      const step = (now) => {
        const t = Math.min(1, (now - start) / duration);
        text.style.maxHeight = (from + (to - from) * ease(t)) + 'px';
        if (onFrame) onFrame();
        if (t < 1) requestAnimationFrame(step); else done();
      };
      requestAnimationFrame(step);
    };
    btn.addEventListener('click', () => {
      if (busy) return;
      busy = true;
      const opening = !text.classList.contains('is-open');
      if (opening) {
        closedHeight = text.offsetHeight;
        btn.setAttribute('aria-expanded', 'true');
        btn.innerHTML = 'Show less <span aria-hidden="true">↑</span>';
        animate(closedHeight, text.scrollHeight, null, () => {
          text.classList.add('is-open');
          text.style.maxHeight = '';
          busy = false;
        });
      } else {
        const anchor = btn.getBoundingClientRect().top;
        const keepButtonPut = () => {
          const drift = btn.getBoundingClientRect().top - anchor;
          if (drift) window.scrollTo({ top: window.scrollY + drift, behavior: 'instant' });
        };
        btn.setAttribute('aria-expanded', 'false');
        btn.innerHTML = label;
        animate(text.scrollHeight, closedHeight, keepButtonPut, () => {
          text.classList.remove('is-open');
          text.style.maxHeight = '';
          keepButtonPut();
          busy = false;
        });
      }
    });
  });

  // Scanned-article viewer (Cats & Dogs): a pop-up with the pages stacked,
  // scrollable, with a page counter. Esc / close button / click outside closes.
  // Zoom: the - / % / + buttons (% resets), Ctrl + wheel or trackpad pinch,
  // two-finger pinch on touch screens, double-click, and the + - 0 keys.
  // Zooming keeps the point under the pointer (or the middle) in place.
  const docLinks = document.querySelectorAll('[data-doc]');
  if (docLinks.length) {
    const viewer = document.createElement('div');
    viewer.className = 'doc-viewer';
    viewer.hidden = true;
    viewer.innerHTML = '<div class="doc-viewer-box" role="dialog" aria-modal="true">' +
      '<div class="doc-viewer-head"><h2 class="doc-viewer-title"></h2><span class="doc-viewer-count"></span>' +
      '<div class="doc-zoom" role="group" aria-label="Zoom">' +
      '<button type="button" class="doc-zoom-btn" data-zoom="out" aria-label="Zoom out">−</button>' +
      '<button type="button" class="doc-zoom-level" data-zoom="reset" aria-label="Reset zoom" title="Reset zoom">100%</button>' +
      '<button type="button" class="doc-zoom-btn" data-zoom="in" aria-label="Zoom in">+</button></div>' +
      '<button type="button" class="doc-viewer-close" aria-label="Close">×</button></div>' +
      '<div class="doc-viewer-pages"></div></div>';
    document.body.appendChild(viewer);
    const titleEl = viewer.querySelector('.doc-viewer-title');
    const countEl = viewer.querySelector('.doc-viewer-count');
    const pagesEl = viewer.querySelector('.doc-viewer-pages');
    const levelEl = viewer.querySelector('.doc-zoom-level');
    const outBtn = viewer.querySelector('[data-zoom="out"]');
    const inBtn = viewer.querySelector('[data-zoom="in"]');
    const MIN_ZOOM = 0.5, MAX_ZOOM = 3;
    const STEPS = [0.5, 0.75, 1, 1.25, 1.5, 2, 2.5, 3];
    let zoom = 1;
    let lastFocus = null;
    // Page width at 100%: fits the viewer, never wider than the scan itself
    const baseWidth = () => {
      const cs = getComputedStyle(pagesEl);
      return Math.min(773, pagesEl.clientWidth - parseFloat(cs.paddingLeft) - parseFloat(cs.paddingRight));
    };
    const applyZoom = () => {
      const w = Math.round(baseWidth() * zoom);
      pagesEl.querySelectorAll('img').forEach((img) => { img.style.width = w + 'px'; });
      levelEl.textContent = Math.round(zoom * 100) + '%';
      outBtn.disabled = zoom <= MIN_ZOOM + 0.001;
      inBtn.disabled = zoom >= MAX_ZOOM - 0.001;
      pagesEl.classList.toggle('is-zoomed', zoom > 1.001);
    };
    const setZoom = (next, clientX, clientY) => {
      next = Math.min(MAX_ZOOM, Math.max(MIN_ZOOM, next));
      if (Math.abs(next - zoom) < 0.001) return;
      const box = pagesEl.getBoundingClientRect();
      const ax = clientX === undefined ? pagesEl.clientWidth / 2 : clientX - box.left;
      const ay = clientY === undefined ? pagesEl.clientHeight / 2 : clientY - box.top;
      const x = pagesEl.scrollLeft + ax, y = pagesEl.scrollTop + ay;
      const ratio = next / zoom;
      zoom = next;
      applyZoom();
      pagesEl.scrollLeft = x * ratio - ax;
      pagesEl.scrollTop = y * ratio - ay;
      updateCount();
    };
    const stepZoom = (dir) => {
      const next = dir > 0 ? STEPS.find((s) => s > zoom + 0.001) : [...STEPS].reverse().find((s) => s < zoom - 0.001);
      if (next !== undefined) setZoom(next);
    };
    viewer.querySelector('.doc-zoom').addEventListener('click', (e) => {
      const btn = e.target.closest('[data-zoom]');
      if (!btn) return;
      if (btn.dataset.zoom === 'in') stepZoom(1);
      else if (btn.dataset.zoom === 'out') stepZoom(-1);
      else setZoom(1);
    });
    // Ctrl + wheel, which is also what a trackpad pinch sends
    pagesEl.addEventListener('wheel', (e) => {
      if (!e.ctrlKey) return;
      e.preventDefault();
      setZoom(zoom * Math.exp(-e.deltaY * 0.0025), e.clientX, e.clientY);
    }, { passive: false });
    pagesEl.addEventListener('dblclick', (e) => {
      if (e.target.tagName !== 'IMG') return;
      setZoom(zoom > 1.001 ? 1 : 2, e.clientX, e.clientY);
    });
    // Two-finger pinch on touch screens
    let pinch = null;
    const touchGap = (t) => Math.hypot(t[0].clientX - t[1].clientX, t[0].clientY - t[1].clientY);
    pagesEl.addEventListener('touchstart', (e) => {
      if (e.touches.length === 2) pinch = { gap: touchGap(e.touches), zoom };
    }, { passive: true });
    pagesEl.addEventListener('touchmove', (e) => {
      if (!pinch || e.touches.length !== 2) return;
      e.preventDefault();
      const t = e.touches;
      setZoom(pinch.zoom * touchGap(t) / pinch.gap, (t[0].clientX + t[1].clientX) / 2, (t[0].clientY + t[1].clientY) / 2);
    }, { passive: false });
    pagesEl.addEventListener('touchend', (e) => { if (e.touches.length < 2) pinch = null; });
    window.addEventListener('resize', () => { if (!viewer.hidden) applyZoom(); });
    const updateCount = () => {
      const imgs = [...pagesEl.querySelectorAll('img')];
      if (imgs.length < 2) { countEl.textContent = imgs.length ? '1 page' : ''; return; }
      const mid = pagesEl.scrollTop + pagesEl.clientHeight / 3;
      let current = 1;
      imgs.forEach((img, i) => { if (img.offsetTop <= mid) current = i + 1; });
      countEl.textContent = `Page ${current} of ${imgs.length}`;
    };
    const close = () => {
      viewer.hidden = true;
      pagesEl.innerHTML = '';
      document.documentElement.classList.remove('menu-open');
      if (lastFocus) lastFocus.focus();
    };
    docLinks.forEach((link) => link.addEventListener('click', (e) => {
      e.preventDefault();
      lastFocus = link;
      const pages = JSON.parse(link.dataset.doc);
      titleEl.textContent = link.dataset.docTitle || '';
      pagesEl.innerHTML = pages.map((src, i) =>
        `<img src="${src}" alt="${(link.dataset.docTitle || 'Article').replace(/"/g, '&quot;')}, page ${i + 1} of ${pages.length}" width="773" height="1000">`).join('');
      pagesEl.scrollTop = 0;
      pagesEl.scrollLeft = 0;
      viewer.hidden = false;
      document.documentElement.classList.add('menu-open');
      zoom = 1;
      applyZoom();
      updateCount();
      viewer.querySelector('.doc-viewer-close').focus();
    }));
    pagesEl.addEventListener('scroll', updateCount, { passive: true });
    viewer.addEventListener('click', (e) => { if (e.target === viewer || e.target.closest('.doc-viewer-close')) close(); });
    document.addEventListener('keydown', (e) => {
      if (viewer.hidden) return;
      if (e.key === 'Escape') close();
      else if ((e.key === '+' || e.key === '=') && !e.metaKey) { e.preventDefault(); stepZoom(1); }
      else if (e.key === '-' && !e.metaKey) { e.preventDefault(); stepZoom(-1); }
      else if (e.key === '0' && !e.metaKey) { e.preventDefault(); setZoom(1); }
    });
  }

  // Hurricanes: evacuation-kit checklists. Each card counts what has been
  // ticked off; ticks are remembered in this browser (if storage is allowed)
  // and "Clear all ticks" starts over.
  const kitCards = [...document.querySelectorAll('.kit-card')];
  if (kitCards.length) {
    const KIT_KEY = 'nhs-hurricane-kit';
    const clearBtn = document.querySelector('.kit-clear');
    const boxesOf = (card) => [...card.querySelectorAll('input[type="checkbox"]')];
    let saved = {};
    try { saved = JSON.parse(localStorage.getItem(KIT_KEY) || '{}') || {}; } catch (e) { saved = {}; }
    const refresh = () => {
      let any = false;
      kitCards.forEach((card) => {
        const boxes = boxesOf(card);
        const done = boxes.filter((b) => b.checked).length;
        card.querySelector('.kit-count').textContent = done ? `${done} of ${boxes.length} packed` : `${boxes.length} items`;
        card.classList.toggle('is-complete', done === boxes.length);
        if (done) any = true;
      });
      if (clearBtn) clearBtn.disabled = !any;
    };
    const save = () => {
      const data = {};
      kitCards.forEach((card) => {
        const on = boxesOf(card).map((b, i) => (b.checked ? i : -1)).filter((i) => i >= 0);
        if (on.length) data[card.dataset.kit] = on;
      });
      try { localStorage.setItem(KIT_KEY, JSON.stringify(data)); } catch (e) { /* storage blocked */ }
    };
    kitCards.forEach((card) => {
      const boxes = boxesOf(card);
      (saved[card.dataset.kit] || []).forEach((i) => { if (boxes[i]) boxes[i].checked = true; });
      boxes.forEach((b) => b.addEventListener('change', () => { refresh(); save(); }));
    });
    if (clearBtn) {
      clearBtn.addEventListener('click', () => {
        kitCards.forEach((card) => boxesOf(card).forEach((b) => { b.checked = false; }));
        refresh();
        save();
      });
    }
    refresh();
  }

  // Wills & Estates: copy the sample bequest wording (blanks as underscores)
  document.querySelectorAll('[data-copy]').forEach((btn) => {
    const label = btn.querySelector('.bequest-copy-label');
    const idle = label ? label.textContent : '';
    btn.addEventListener('click', async () => {
      try {
        // Clipboard API where allowed; otherwise the older select-and-copy
        const text = btn.dataset.copy;
        let done = false;
        if (navigator.clipboard && window.isSecureContext) {
          done = await Promise.race([
            navigator.clipboard.writeText(text).then(() => true),
            new Promise((resolve) => setTimeout(() => resolve(false), 800)),
          ]);
        }
        if (!done) {
          const area = document.createElement('textarea');
          area.value = text;
          area.setAttribute('readonly', '');
          area.style.cssText = 'position:fixed;top:0;left:0;opacity:0';
          document.body.appendChild(area);
          area.select();
          done = document.execCommand('copy');
          area.remove();
        }
        if (!done) throw new Error('copy failed');
        if (label) label.textContent = 'Copied!';
      } catch (e) {
        if (label) label.textContent = 'Select and copy';
      }
      btn.classList.add('is-copied');
      setTimeout(() => { btn.classList.remove('is-copied'); if (label) label.textContent = idle; }, 2200);
    });
  });

  // Prize pages: switch the ticket bundles between Sweepstakes and Raffle Plus
  document.querySelectorAll('[data-tier-switch]').forEach((box) => {
    const tabs = [...box.querySelectorAll('[data-tier]')];
    tabs.forEach((tab) => {
      tab.addEventListener('click', () => {
        tabs.forEach((t) => t.setAttribute('aria-selected', String(t === tab)));
        box.querySelectorAll('[data-tier-panel]').forEach((panel) => {
          panel.hidden = panel.dataset.tierPanel !== tab.dataset.tier;
        });
      });
    });
  });

  // Sweepstakes / Raffle Plus entry forms (preview only): keep the summary
  // panel in step with the selected ticket bundle and prize.
  document.querySelectorAll('[data-entry]').forEach((form) => {
    const set = (key, text) => {
      const el = form.querySelector(`[data-sum="${key}"]`);
      if (el) el.textContent = text;
    };
    const prizeBoxes = [...form.querySelectorAll('input[type="checkbox"][name="prize"]')];
    const counter = form.querySelector('[data-prize-count]');
    // Each option's worth out of a full Raffle Plus prize of 2:
    // a car or $50,000 is 1, $100,000 is the whole prize.
    const weight = (box) => (box.dataset.kind === 'all' ? 2 : 1);
    const picked = () => prizeBoxes.filter((b) => b.checked);
    const total = () => picked().reduce((sum, b) => sum + weight(b), 0);

    // Raffle Plus: any two cars, or one car and $50,000, or $100,000 alone.
    prizeBoxes.forEach((box) => {
      box.addEventListener('change', () => {
        if (!box.checked) return;
        if (box.dataset.kind === 'all') {
          prizeBoxes.forEach((b) => { if (b !== box) b.checked = false; });
        } else {
          prizeBoxes.forEach((b) => { if (b.dataset.kind === 'all') b.checked = false; });
          if (total() > 2) {
            box.checked = false;
            if (counter) counter.textContent = 'Two prizes are already selected — unselect one to change it.';
            counter && counter.setAttribute('data-full', '1');
          }
        }
      });
    });

    const update = () => {
      const tickets = form.querySelector('input[name="tickets"]:checked');
      set('tickets', tickets ? tickets.dataset.label : 'Not selected yet');
      set('total', tickets ? `$${tickets.dataset.price}` : '—');
      const prizes = [...form.querySelectorAll('input[name="prize"]:checked')].map((i) => i.value);
      set('prize', prizes.length ? prizes.join(' + ') : 'Not selected yet');
      if (counter) {
        if (counter.getAttribute('data-full')) counter.removeAttribute('data-full');
        else if (total() === 2) counter.textContent = 'Selection complete.';
        else if (total() === 1) counter.textContent = 'One more to pick.';
        else counter.textContent = '';
      }
    };
    form.addEventListener('change', update);

    // Phones: once a step is done (a ticket bundle picked; the prize, or both
    // Raffle Plus prizes, picked) scroll on to the next step. Only for the
    // visitor's own clicks, not the choices preset from a link.
    const narrow = window.matchMedia('(max-width: 900px)');
    const calm = window.matchMedia('(prefers-reduced-motion: reduce)');
    const steps = [...form.querySelectorAll('.entry-step')];
    const advance = (input) => {
      const next = steps[steps.indexOf(input.closest('.entry-step')) + 1];
      if (!next) return;
      setTimeout(() => next.scrollIntoView({ behavior: calm.matches ? 'instant' : 'smooth', block: 'start' }), 350);
    };
    form.addEventListener('change', (e) => {
      const input = e.target;
      if (!narrow.matches || !e.isTrusted || !input.checked) return;
      if (input.name === 'tickets') advance(input);
      else if (input.name === 'prize' && (input.type === 'radio' || total() === 2)) advance(input);
    });

    // Links from the prize pages arrive with ?tickets=2500 or ?prize=Rivian%20R1T:
    // start the form with that bundle / car already chosen.
    const params = new URLSearchParams(location.search);
    const preset = (name, value) => {
      if (!value) return;
      const input = [...form.querySelectorAll(`input[name="${name}"]`)].find((i) => i.value === value);
      if (input) input.checked = true;
    };
    preset('tickets', params.get('tickets'));
    preset('prize', params.get('prize'));
    update();
  });
})();

// Phone fields format themselves as (826) 555-5555 while typing (client,
// 2026-11-17). Formatting is partial ("(826) 55") so Backspace always removes
// a digit, and the caret stays after the same digit when editing mid-number.
(function () {
  const format = (digits) => {
    if (!digits) return '';
    if (digits.length <= 3) return `(${digits}`;
    if (digits.length <= 6) return `(${digits.slice(0, 3)}) ${digits.slice(3)}`;
    return `(${digits.slice(0, 3)}) ${digits.slice(3, 6)}-${digits.slice(6, 10)}`;
  };
  const clean = (value) => {
    let digits = value.replace(/\D/g, '');
    if (digits.length === 11 && digits[0] === '1') digits = digits.slice(1);
    return digits.slice(0, 10);
  };
  document.querySelectorAll('input[type="tel"]').forEach((input) => {
    input.setAttribute('inputmode', 'tel');
    input.setAttribute('maxlength', '14');
    if (!input.placeholder) input.placeholder = '(555) 555-5555';
    input.setAttribute('pattern', '\\(\\d{3}\\) \\d{3}-\\d{4}');
    input.setAttribute('title', 'Phone number, like (555) 555-5555');
    input.addEventListener('input', () => {
      const caret = input.selectionStart || 0;
      const digitsBefore = clean(input.value.slice(0, caret)).length;
      const formatted = format(clean(input.value));
      input.value = formatted;
      let pos = 0, seen = 0;
      while (pos < formatted.length && seen < digitsBefore) {
        if (/\d/.test(formatted[pos])) seen++;
        pos++;
      }
      if (document.activeElement === input) input.setSelectionRange(pos, pos);
    });
  });
})();

// Payment preview (client, call with CJ, 2026-11-24). Submitting an entry or
// donation form opens a lookalike of Elavon's Lightbox payment window. In
// production Elavon's own window opens here instead and the card number goes
// straight to Elavon. These fields have no name, live outside the page's
// form, and nothing typed in them is sent anywhere or kept: they are cleared
// when the window closes.
(() => {
  const forms = document.querySelectorAll('form[data-pay]');
  if (!forms.length) return;
  const lock = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="4" y="11" width="16" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/></svg>';
  const modal = document.createElement('div');
  modal.className = 'pay-modal';
  modal.hidden = true;
  modal.innerHTML = `
    <div class="pay-box" role="dialog" aria-modal="true" aria-labelledby="pay-title">
      <button type="button" class="pay-close" aria-label="Close">×</button>
      <div class="pay-head">
        <span class="pay-lock">${lock}</span>
        <div><strong id="pay-title">Secure payment</strong><small>Processed by Elavon</small></div>
        <span class="pay-amount" data-pay-amount></span>
      </div>
      <p class="pay-demo"><strong>Preview.</strong> On the live site this window comes from Elavon. Nothing you type here is sent anywhere, so please don't use a real card. Try 4111 1111 1111 1111.</p>
      <div class="pay-fields">
        <div class="pay-field">
          <label for="pay-number">Card number</label>
          <div class="pay-input-wrap"><input id="pay-number" data-cc="number" inputmode="numeric" autocomplete="off" placeholder="1234 1234 1234 1234"><span class="pay-brand" data-pay-brand></span></div>
        </div>
        <div class="pay-row">
          <div class="pay-field"><label for="pay-exp">Expiration date</label><input id="pay-exp" data-cc="exp" inputmode="numeric" autocomplete="off" placeholder="MM / YY" maxlength="7"></div>
          <div class="pay-field"><label for="pay-cvv">Security code</label><input id="pay-cvv" data-cc="cvv" inputmode="numeric" autocomplete="off" placeholder="123" maxlength="3"></div>
        </div>
        <p class="pay-error" role="alert" data-pay-error></p>
        <button type="button" class="btn btn-primary btn-lg pay-submit" data-pay-submit></button>
      </div>
      <div class="pay-done" hidden>
        <span class="pay-done-check" aria-hidden="true">✓</span>
        <h3 data-pay-done-title></h3>
        <p data-pay-done-text></p>
        <p class="pay-done-note">Preview only: nothing was charged or sent.</p>
        <button type="button" class="btn btn-secondary pay-close-btn">Close</button>
      </div>
      <p class="pay-foot">${lock}<span>Secured by Elavon. Card details never reach our website.</span></p>
    </div>`;
  document.body.appendChild(modal);
  const $ = (sel) => modal.querySelector(sel);
  const num = $('[data-cc="number"]'), exp = $('[data-cc="exp"]'), cvv = $('[data-cc="cvv"]');
  const brandEl = $('[data-pay-brand]'), errEl = $('[data-pay-error]');
  const fields = $('.pay-fields'), done = $('.pay-done');
  let lastFocus = null, kind = 'entry';

  const brandOf = (d) => /^3[47]/.test(d) ? 'amex' : /^4/.test(d) ? 'visa'
    : /^(5[1-5]|2[2-7])/.test(d) ? 'mc' : /^(6011|65|64[4-9])/.test(d) ? 'disc' : '';
  const brandName = { visa: 'Visa', mc: 'Mastercard', amex: 'Amex', disc: 'Discover' };
  const digits = (v) => v.replace(/\D/g, '');
  const groupCard = (d) => (brandOf(d) === 'amex'
    ? [d.slice(0, 4), d.slice(4, 10), d.slice(10, 15)]
    : d.match(/.{1,4}/g) || []).filter(Boolean).join(' ');
  const formatExp = (d) => {
    if (d.length === 1 && d > '1') d = '0' + d;          // "4" becomes "04"
    return d.length > 2 ? `${d.slice(0, 2)} / ${d.slice(2, 4)}` : d;
  };
  // Re-format while keeping the caret after the same digit.
  const reformat = (input, fmt, max) => {
    const pos = input.selectionStart || 0;
    const before = digits(input.value.slice(0, pos)).length;
    let d = digits(input.value).slice(0, max());
    const out = fmt(d);
    input.value = out;
    let i = 0, seen = 0;
    while (i < out.length && seen < before) { if (/\d/.test(out[i])) seen++; i++; }
    if (document.activeElement === input) input.setSelectionRange(i, i);
  };
  const cardMax = () => (brandOf(digits(num.value)) === 'amex' ? 15 : 16);
  num.addEventListener('input', () => {
    reformat(num, groupCard, cardMax);
    const b = brandOf(digits(num.value));
    brandEl.textContent = b ? brandName[b] : '';
    brandEl.className = 'pay-brand' + (b ? ` card-${b}` : '');
    cvv.maxLength = b === 'amex' ? 4 : 3;
    cvv.placeholder = b === 'amex' ? '1234' : '123';
    if (digits(num.value).length === cardMax()) exp.focus();
  });
  exp.addEventListener('keydown', (e) => {
    // Backspace right after " / " removes the month's last digit too.
    if (e.key === 'Backspace' && exp.selectionStart === exp.selectionEnd && / \/ $/.test(exp.value.slice(0, exp.selectionStart))) {
      e.preventDefault();
      exp.value = exp.value.slice(0, 1);
    }
  });
  exp.addEventListener('input', () => {
    // A first digit of 2-9 can only be a month like 04: add the 0 and put
    // the caret after it, so the next digit lands in the year.
    const first = digits(exp.value);
    if (first.length === 1 && first > '1') { exp.value = '0' + first; exp.setSelectionRange(2, 2); }
    reformat(exp, formatExp, () => 4);
    if (digits(exp.value).length === 4) cvv.focus();
  });
  cvv.addEventListener('input', () => { cvv.value = digits(cvv.value).slice(0, cvv.maxLength); });

  const luhn = (d) => {
    let sum = 0;
    for (let i = 0; i < d.length; i++) {
      let n = +d[d.length - 1 - i];
      if (i % 2) { n *= 2; if (n > 9) n -= 9; }
      sum += n;
    }
    return d.length > 11 && sum % 10 === 0;
  };
  const check = () => {
    const d = digits(num.value), e = digits(exp.value), c = digits(cvv.value);
    if (!luhn(d) || d.length !== cardMax()) return [num, 'Please check your card number.'];
    const m = +e.slice(0, 2), y = 2000 + +e.slice(2, 4), now = new Date();
    if (e.length !== 4 || m < 1 || m > 12) return [exp, 'Please enter the expiration date as MM / YY.'];
    if (y < now.getFullYear() || (y === now.getFullYear() && m < now.getMonth() + 1)) return [exp, 'This card has expired.'];
    if (c.length !== cvv.maxLength) return [cvv, `Please enter the ${cvv.maxLength}-digit security code.`];
    return null;
  };

  const close = () => {
    modal.hidden = true;
    [num, exp, cvv].forEach((i) => { i.value = ''; i.removeAttribute('aria-invalid'); });
    brandEl.textContent = ''; brandEl.className = 'pay-brand'; errEl.textContent = '';
    document.documentElement.classList.remove('menu-open');
    if (lastFocus) lastFocus.focus();
  };
  $('[data-pay-submit]').addEventListener('click', () => {
    [num, exp, cvv].forEach((i) => i.removeAttribute('aria-invalid'));
    const problem = check();
    if (problem) {
      errEl.textContent = problem[1];
      problem[0].setAttribute('aria-invalid', 'true');
      problem[0].focus();
      return;
    }
    errEl.textContent = '';
    fields.hidden = true;
    done.hidden = false;
    // SOW 12-01-26: staff review each payment before it is charged, so the
    // supporter gets an acknowledgment now and the receipt / ticket numbers
    // by email once the payment is charged.
    $('[data-pay-done-title]').textContent = kind === 'donate' ? 'Thank you for your gift!' : 'Thank you for your entry!';
    $('[data-pay-done-text]').textContent = kind === 'donate'
      ? "We've received your donation. Your tax-deductible receipt will be emailed to you once it's processed."
      : "We've received your entry. Your confirmation and ticket numbers will be emailed to you once your payment is processed.";
    $('.pay-close-btn').focus();
  });
  modal.addEventListener('click', (e) => {
    if (e.target === modal || e.target.closest('.pay-close, .pay-close-btn')) close();
  });
  document.addEventListener('keydown', (e) => { if (e.key === 'Escape' && !modal.hidden) close(); });

  forms.forEach((form) => form.addEventListener('submit', () => {
    kind = form.dataset.pay;
    let amount = '', label = '';
    if (kind === 'donate') {
      const active = form.querySelector('.amount-btn.is-active');
      const activeMode = form.querySelector('.donate-toggle button.is-active');
      const monthly = !activeMode || activeMode.dataset.mode === 'monthly';
      let value = active && active.dataset.amount !== 'other' ? active.dataset.amount : '';
      if (!value) {
        const other = form.querySelector('input[inputmode="decimal"]');
        value = other ? other.value.replace(/[^\d.]/g, '') : '';
      }
      amount = value ? `$${value}` : '';
      label = amount ? `Give ${amount}${monthly ? ' monthly' : ''}` : 'Give now';
      if (monthly && amount) amount += '/mo';
    } else {
      const total = form.querySelector('[data-sum="total"]');
      amount = total && /\$/.test(total.textContent) ? total.textContent.trim() : '';
      label = amount ? `Submit payment of ${amount}` : 'Submit payment';
    }
    $('[data-pay-amount]').textContent = amount;
    $('[data-pay-submit]').textContent = label;
    fields.hidden = false;
    done.hidden = true;
    lastFocus = form.querySelector('[type="submit"]');
    modal.hidden = false;
    document.documentElement.classList.add('menu-open');
    num.focus();
  }));
})();

// Instagram feed "Load more" (client, call with CJ, 2026-12-01): shows the
// next few hidden posts per press, moves focus to the first new one, and
// swaps in "See more on Instagram" when the snapshot runs out.
(() => {
  const wrap = document.querySelector('[data-ig-more-wrap]');
  if (!wrap) return;
  const btn = wrap.querySelector('[data-ig-more-btn]');
  const end = wrap.querySelector('.ig-more-end');
  const count = wrap.querySelector('[data-ig-more-count]');
  const step = +wrap.dataset.step || 6;
  const all = document.querySelectorAll('[data-ig-grid] .ig-card');
  const update = () => {
    const shown = [...all].filter((c) => !c.hidden).length;
    count.textContent = `Showing ${shown} of ${all.length} recent posts`;
    if (shown >= all.length) { btn.hidden = true; end.hidden = false; }
  };
  btn.addEventListener('click', () => {
    const next = [...document.querySelectorAll('[data-ig-grid] [data-ig-more][hidden]')].slice(0, step);
    next.forEach((c) => { c.hidden = false; c.classList.add('is-new'); });
    if (next[0]) {
      next[0].focus({ preventScroll: true });
      // Phones: the posts are a sideways swipe row, so slide it to the first
      // new post (on desktop they appear below and stay where they are).
      const grid = next[0].parentElement;
      if (grid.scrollWidth > grid.clientWidth + 4) {
        // Instant: a smooth scroll fights the row's scroll-snap and can stop
        // short. The new posts fade in, so the jump doesn't feel abrupt.
        next[0].scrollIntoView({ inline: 'center', block: 'nearest', behavior: 'instant' });
      }
    }
    update();
  });
  update();
})();
