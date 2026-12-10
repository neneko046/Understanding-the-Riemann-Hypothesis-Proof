/* Keep the existing reader state, URLs and scroll handlers intact. */
(function () {
  'use strict';
  const root = document.documentElement;
  const header = document.querySelector('header.sh-hdr');
  const left = document.getElementById('left');
  const right = document.getElementById('right');
  const nav = header && header.querySelector('.sh-nav');
  const extra = header && header.querySelector('.sh-extra');
  if (!header || !left || !right || !nav || !extra || !window.matchMedia) return;
  const mobile = window.matchMedia('(max-width: 860px)');
  nav.id = 'rh-mobile-site-nav';
  extra.id = 'rh-mobile-site-options';
  const contents = document.createElement('button');
  const menu = document.createElement('button');
  contents.type = menu.type = 'button';
  contents.className = 'rh-mobile-control rh-mobile-contents';
  menu.className = 'rh-mobile-control rh-mobile-menu';
  contents.setAttribute('aria-controls', 'left');
  menu.setAttribute('aria-controls', nav.id + ' ' + extra.id);
  contents.setAttribute('aria-expanded', 'false');
  menu.setAttribute('aria-expanded', 'false');
  header.append(contents, menu);
  let contentsOpen = false, menuOpen = false;
  function label() {
    const zh = root.getAttribute('data-sitelang') === 'zh';
    contents.textContent = contentsOpen ? (zh ? '返回阅读' : 'Back to reading') : (zh ? '目录 / 证明树' : 'Contents / proof tree');
    menu.textContent = menuOpen ? (zh ? '关闭菜单' : 'Close menu') : (zh ? '菜单' : 'Menu');
  }
  function sync() {
    root.classList.toggle('rh-contents-open', mobile.matches && contentsOpen);
    root.classList.toggle('rh-menu-open', mobile.matches && menuOpen);
    contents.setAttribute('aria-expanded', String(mobile.matches && contentsOpen));
    menu.setAttribute('aria-expanded', String(mobile.matches && menuOpen));
    left.inert = mobile.matches && !contentsOpen;
    right.inert = mobile.matches && contentsOpen;
    label();
  }
  function closeContents(focusReader) {
    if (!contentsOpen) return;
    contentsOpen = false;
    sync();
    if (focusReader) {
      right.setAttribute('tabindex', '-1');
      right.focus({preventScroll: true});
    } else contents.focus({preventScroll: true});
  }
  contents.addEventListener('click', function () {
    if (contentsOpen) { closeContents(false); return; }
    contentsOpen = true; menuOpen = false; sync();
    requestAnimationFrame(function () {
      // The graph was first drawn in the original stacked layout.
      const graph = document.getElementById('graph');
      const fit = document.getElementById('gfit');
      if (graph && fit && graph.offsetWidth && graph.offsetHeight && contentsOpen) fit.click();
    });
  });
  menu.addEventListener('click', function () {
    menuOpen = !menuOpen;
    if (menuOpen) contentsOpen = false;
    sync();
  });
  // Existing handlers select the item first; then return to the reading pane.
  left.addEventListener('click', function (event) {
    if (!mobile.matches || !contentsOpen || !(event.target instanceof Element)) return;
    const target = event.target;
    if (target.closest('[data-tog]')) return;
    if (target.closest('.ol-row, .ol-nr, .ol-imp, .g-node, .g-nr, .g-imp, #rsvg .r-hit, #rsvg .r-nr, #rsvg .r-imp')) {
      requestAnimationFrame(function () { closeContents(true); });
    }
  });
  document.addEventListener('keydown', function (event) {
    if (event.key !== 'Escape' || !mobile.matches || event.defaultPrevented) return;
    if (contentsOpen) { closeContents(false); event.preventDefault(); }
    else if (menuOpen) { menuOpen = false; sync(); menu.focus(); event.preventDefault(); }
  });
  function viewportChanged() { contentsOpen = false; menuOpen = false; sync(); }
  if (mobile.addEventListener) mobile.addEventListener('change', viewportChanged);
  else mobile.addListener(viewportChanged);
  new MutationObserver(label).observe(root, {attributes:true, attributeFilter:['data-sitelang']});
  root.classList.add('rh-mobile-ready');
  sync();
})();
