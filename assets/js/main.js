/* 站点交互脚本：应用截图横向滚动、移动端菜单 */
(function () {
  'use strict';

  /* ---------- 移动端导航菜单 ---------- */
  document.querySelectorAll('[data-nav-toggle]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var nav = document.querySelector('[data-nav]');
      if (nav) {
        nav.classList.toggle('is-open');
        btn.classList.toggle('is-open');
      }
    });
  });

  /* ---------- 应用截图横向滚动 ---------- */
  document.querySelectorAll('[data-shots]').forEach(function (root) {
    var track = root.querySelector('.shots__track');
    var prev = root.querySelector('.shots__nav--prev');
    var next = root.querySelector('.shots__nav--next');
    if (!track) return;

    function step() {
      var item = track.querySelector('.shot');
      var size = item ? item.offsetWidth + 16 : 200;
      var count = Math.max(1, Math.floor(track.clientWidth / size));
      return size * count;
    }

    function sync() {
      var max = track.scrollWidth - track.clientWidth;
      if (prev) prev.hidden = track.scrollLeft <= 4;
      if (next) next.hidden = track.scrollLeft >= max - 4;
    }

    if (prev) {
      prev.addEventListener('click', function () {
        track.scrollBy({ left: -step(), behavior: 'smooth' });
      });
    }
    if (next) {
      next.addEventListener('click', function () {
        track.scrollBy({ left: step(), behavior: 'smooth' });
      });
    }

    track.addEventListener('scroll', sync, { passive: true });
    window.addEventListener('resize', sync);
    sync();
  });

  /* ---------- 宽屏三栏：左侧 sticky 目录（从正文 h2/h3 生成 + 滚动高亮） ---------- */
  var tocList = document.querySelector('[data-toc]');
  var tocContent = document.querySelector('.post__content');
  if (tocList && tocContent) {
    var heads = Array.prototype.slice.call(
      tocContent.querySelectorAll('h2[id], h3[id]')
    );
    var tocUi = window.SITE_UI || {};
    var tocSkip = tocUi.table_of_contents || 'Table of Contents';
    var tocTitles = [tocSkip, 'Table of Contents'];
    function isInlineTocHeading(h) {
      return tocTitles.indexOf(h.textContent.trim()) !== -1;
    }

    // 兼容遗留手写 TOC 标题：打标后由旧版 CSS 规则隐藏，避免与左栏重复
    heads.forEach(function (h) {
      if (h.parentElement === tocContent && h.nextElementSibling &&
          h.nextElementSibling.tagName === 'UL' && isInlineTocHeading(h)) {
        h.classList.add('is-inline-toc');
      }
    });

    var listHtml = '';

    heads.forEach(function (h) {
      // 跳过正文内手写的 TOC 标题本身（本地化“目录”或字面 Table of Contents）
      if (isInlineTocHeading(h)) return;
      var id = h.id;
      var title = h.textContent.trim();
      if (!id || !title) return;
      var isH3 = h.tagName.toLowerCase() === 'h3';
      listHtml += '<li class="toc-nav__item' + (isH3 ? ' toc-nav__item--h3' : '') + '">' +
        '<a href="#' + id + '">' + title.replace(/&/g, '&amp;').replace(/</g, '&lt;') + '</a></li>';
    });
    tocList.innerHTML = listHtml;

    var anchors = tocList.querySelectorAll('a');
    anchors.forEach(function (a) {
      a.addEventListener('click', function () { a.blur(); });
    });

    function highlight() {
      var active = null;
      for (var i = 0; i < heads.length; i++) {
        var h = heads[i];
        if (isInlineTocHeading(h)) continue;
        if (h.getBoundingClientRect().top <= 140) active = h.id; else break;
      }
      anchors.forEach(function (a) {
        a.classList.toggle('is-active', a.getAttribute('href') === '#' + active);
      });
    }
    window.addEventListener('scroll', highlight, { passive: true });
    highlight();
  }

  /* ---------- 截图画廊：点击预览 Lightbox ---------- */
  var shotItems = Array.prototype.slice.call(document.querySelectorAll('[data-shots-item]'));
  if (shotItems.length) {
    // 按所在画廊分组（支持同一页面存在多个画廊）
    var groups = [];
    shotItems.forEach(function (el) {
      var root = el.closest('[data-shots]') || document;
      var g = null;
      for (var i = 0; i < groups.length; i++) {
        if (groups[i].root === root) { g = groups[i]; break; }
      }
      if (!g) { g = { root: root, list: [] }; groups.push(g); }
      g.list.push(el);
    });

    var lbUi = window.SITE_UI || {};
    var lb = document.createElement('div');
    lb.className = 'lightbox';
    lb.setAttribute('role', 'dialog');
    lb.setAttribute('aria-modal', 'true');
    lb.setAttribute('aria-hidden', 'true');
    lb.innerHTML =
      '<button class="lightbox__close" type="button" aria-label="' + (lbUi.lightbox_close || 'Close preview') + '">&times;</button>' +
      '<button class="lightbox__nav lightbox__nav--prev" type="button" aria-label="' + (lbUi.lightbox_prev || 'Previous') + '">&lsaquo;</button>' +
      '<figure class="lightbox__stage">' +
        '<img class="lightbox__img" alt="" />' +
        '<figcaption class="lightbox__caption" hidden></figcaption>' +
      '</figure>' +
      '<button class="lightbox__nav lightbox__nav--next" type="button" aria-label="' + (lbUi.lightbox_next || 'Next') + '">&rsaquo;</button>';
    document.body.appendChild(lb);

    var lbImg = lb.querySelector('.lightbox__img');
    var lbCap = lb.querySelector('.lightbox__caption');
    var lbPrev = lb.querySelector('.lightbox__nav--prev');
    var lbNext = lb.querySelector('.lightbox__nav--next');
    var lbClose = lb.querySelector('.lightbox__close');
    var cur = null;

    function render() {
      var el = cur.list[cur.index];
      var inner = el.querySelector('img');
      lbImg.src = el.getAttribute('data-full') || (inner ? inner.src : '');
      lbImg.alt = inner ? inner.alt : '';
      var cap = el.getAttribute('data-caption') || '';
      lbCap.textContent = cap;
      lbCap.hidden = !cap;
      lbPrev.hidden = cur.index === 0;
      lbNext.hidden = cur.index === cur.list.length - 1;
    }
    function openLb(el) {
      var grp = null;
      for (var i = 0; i < groups.length; i++) {
        if (groups[i].list.indexOf(el) !== -1) { grp = groups[i]; break; }
      }
      if (!grp) return;
      cur = { list: grp.list, index: grp.list.indexOf(el) };
      render();
      lb.classList.add('is-open');
      lb.setAttribute('aria-hidden', 'false');
      document.body.classList.add('no-scroll');
      lbClose.focus();
    }
    function closeLb() {
      lb.classList.remove('is-open');
      lb.setAttribute('aria-hidden', 'true');
      document.body.classList.remove('no-scroll');
    }
    function moveLb(d) {
      var ni = cur.index + d;
      if (ni < 0 || ni >= cur.list.length) return;
      cur.index = ni;
      render();
    }

    shotItems.forEach(function (el) {
      el.addEventListener('click', function () { openLb(el); });
    });
    lbClose.addEventListener('click', closeLb);
    lbPrev.addEventListener('click', function (e) { e.stopPropagation(); moveLb(-1); });
    lbNext.addEventListener('click', function (e) { e.stopPropagation(); moveLb(1); });
    lb.addEventListener('click', function (e) { if (e.target === lb) closeLb(); });
    document.addEventListener('keydown', function (e) {
      if (!lb.classList.contains('is-open')) return;
      if (e.key === 'Escape') closeLb();
      else if (e.key === 'ArrowLeft') moveLb(-1);
      else if (e.key === 'ArrowRight') moveLb(1);
    });
  }
})();
