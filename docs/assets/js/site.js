(function () {
  "use strict";

  function ready(fn) {
    if (document.readyState === "loading") {
      document.addEventListener("DOMContentLoaded", fn);
    } else {
      fn();
    }
  }

  function escapeHtml(value) {
    return String(value)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;")
      .replace(/'/g, "&#39;");
  }

  function normalize(value) {
    return String(value || "").toLowerCase().replace(/\s+/g, " ").trim();
  }

  ready(function () {
    var body = document.body;
    var root = body.getAttribute("data-root") || "";

    /* ---------- Mobile sidebar ---------- */
    var navToggle = document.querySelector(".nav-toggle");
    var backdrop = document.querySelector(".sidebar-backdrop");
    function closeSidebar() {
      body.classList.remove("sidebar-open");
      if (navToggle) navToggle.setAttribute("aria-expanded", "false");
    }
    if (navToggle) {
      navToggle.addEventListener("click", function () {
        var open = body.classList.toggle("sidebar-open");
        navToggle.setAttribute("aria-expanded", open ? "true" : "false");
      });
    }
    if (backdrop) backdrop.addEventListener("click", closeSidebar);
    document.addEventListener("keydown", function (event) {
      if (event.key === "Escape") closeSidebar();
    });

    /* ---------- Keyboard shortcut for search ---------- */
    document.addEventListener("keydown", function (event) {
      if (event.key !== "/" || event.ctrlKey || event.metaKey || event.altKey) return;
      var target = event.target;
      var tag = target && target.tagName ? target.tagName.toLowerCase() : "";
      if (tag === "input" || tag === "textarea" || (target && target.isContentEditable)) return;
      var input = document.querySelector(".search-form input, .search-page-form input");
      if (input) {
        event.preventDefault();
        input.focus();
        input.select();
      }
    });

    /* ---------- Reading progress ---------- */
    var progress = document.getElementById("reading-progress");
    if (progress) {
      var updateProgress = function () {
        var doc = document.documentElement;
        var max = doc.scrollHeight - window.innerHeight;
        var ratio = max > 0 ? Math.min(1, Math.max(0, window.scrollY / max)) : 0;
        progress.style.width = (ratio * 100).toFixed(2) + "%";
      };
      window.addEventListener("scroll", updateProgress, { passive: true });
      window.addEventListener("resize", updateProgress);
      updateProgress();
    }

    /* ---------- TOC active state ---------- */
    var tocLinks = Array.prototype.slice.call(document.querySelectorAll(".toc-list a[href^='#']"));
    if (tocLinks.length) {
      var linkById = {};
      var headings = [];
      tocLinks.forEach(function (link) {
        var id = decodeURIComponent(link.getAttribute("href").slice(1));
        linkById[id] = link;
        var heading = document.getElementById(id);
        if (heading) headings.push(heading);
      });
      var setActive = function (id) {
        tocLinks.forEach(function (link) {
          link.classList.toggle("active", link === linkById[id]);
        });
        var active = linkById[id];
        if (active && active.scrollIntoView) {
          var box = active.closest(".toc");
          if (box) {
            var top = active.offsetTop;
            if (top < box.scrollTop + 60 || top > box.scrollTop + box.clientHeight - 80) {
              box.scrollTop = Math.max(0, top - box.clientHeight / 2);
            }
          }
        }
      };
      if ("IntersectionObserver" in window) {
        var visible = {};
        var observer = new IntersectionObserver(function (entries) {
          entries.forEach(function (entry) {
            visible[entry.target.id] = entry.isIntersecting;
          });
          for (var i = 0; i < headings.length; i++) {
            if (visible[headings[i].id]) {
              setActive(headings[i].id);
              break;
            }
          }
        }, { rootMargin: "-80px 0px -70% 0px", threshold: 0 });
        headings.forEach(function (heading) { observer.observe(heading); });
      }
      window.addEventListener("hashchange", function () {
        var id = decodeURIComponent(location.hash.slice(1));
        if (id) setActive(id);
      });
      if (location.hash) {
        setActive(decodeURIComponent(location.hash.slice(1)));
      } else {
        setActive(decodeURIComponent(tocLinks[0].getAttribute("href").slice(1)));
      }
    }

    /* ---------- Copy code buttons ---------- */
    Array.prototype.forEach.call(document.querySelectorAll(".doc-content pre"), function (pre) {
      var code = pre.querySelector("code");
      if (!code) return;
      var button = document.createElement("button");
      button.type = "button";
      button.className = "copy-btn";
      button.textContent = "复制";
      button.setAttribute("aria-label", "复制代码");
      button.addEventListener("click", function () {
        var text = code.innerText.replace(/\n$/, "");
        var done = function () {
          button.textContent = "已复制";
          button.classList.add("copied");
          window.setTimeout(function () {
            button.textContent = "复制";
            button.classList.remove("copied");
          }, 1600);
        };
        if (navigator.clipboard && navigator.clipboard.writeText) {
          navigator.clipboard.writeText(text).then(done, function () { fallbackCopy(text, done); });
        } else {
          fallbackCopy(text, done);
        }
      });
      pre.appendChild(button);
    });

    function fallbackCopy(text, done) {
      var area = document.createElement("textarea");
      area.value = text;
      area.setAttribute("readonly", "");
      area.style.position = "fixed";
      area.style.opacity = "0";
      document.body.appendChild(area);
      area.select();
      try { document.execCommand("copy"); done(); } catch (error) { /* ignore */ }
      document.body.removeChild(area);
    }

    /* ---------- Image lightbox ---------- */
    var images = Array.prototype.slice.call(document.querySelectorAll(".doc-content img"));
    var dialog = document.getElementById("lightbox");
    if (images.length && dialog && typeof dialog.showModal === "function") {
      var dialogImg = dialog.querySelector("img");
      var closeBtn = dialog.querySelector(".lightbox-close");
      images.forEach(function (img) {
        img.setAttribute("tabindex", "0");
        img.setAttribute("role", "button");
        var open = function () {
          dialogImg.src = img.currentSrc || img.src;
          dialogImg.alt = img.alt || "";
          dialog.showModal();
        };
        img.addEventListener("click", open);
        img.addEventListener("keydown", function (event) {
          if (event.key === "Enter" || event.key === " ") {
            event.preventDefault();
            open();
          }
        });
      });
      dialog.addEventListener("click", function (event) {
        if (event.target === dialog) dialog.close();
      });
      if (closeBtn) closeBtn.addEventListener("click", function () { dialog.close(); });
    }

    /* ---------- Search page ---------- */
    var resultsBox = document.getElementById("search-results");
    if (resultsBox) {
      var indexUrl = body.getAttribute("data-index") || (root + "search-index.json");
      var form = document.getElementById("search-page-form");
      var input = document.getElementById("search-page-input");
      var summary = document.getElementById("search-summary");
      var indexData = null;
      var loading = null;

      var loadIndex = function () {
        if (indexData) return Promise.resolve(indexData);
        if (!loading) {
          loading = fetch(indexUrl).then(function (response) {
            if (!response.ok) throw new Error("HTTP " + response.status);
            return response.json();
          }).then(function (data) {
            indexData = data;
            return data;
          });
        }
        return loading;
      };

      var highlight = function (text, terms) {
        var escaped = escapeHtml(text);
        terms.forEach(function (term) {
          if (!term) return;
          var pattern = term.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
          try {
            escaped = escaped.replace(new RegExp("(" + pattern + ")", "gi"), "<mark>$1</mark>");
          } catch (error) { /* ignore invalid pattern */ }
        });
        return escaped;
      };

      var snippetFor = function (text, terms) {
        var source = String(text || "");
        var lower = source.toLowerCase();
        var pos = -1;
        terms.forEach(function (term) {
          if (pos !== -1) return;
          var found = lower.indexOf(term.toLowerCase());
          if (found !== -1) pos = found;
        });
        if (pos === -1) return source.slice(0, 150) + (source.length > 150 ? "…" : "");
        var start = Math.max(0, pos - 55);
        var end = Math.min(source.length, pos + 130);
        return (start > 0 ? "…" : "") + source.slice(start, end) + (end < source.length ? "…" : "");
      };

      var render = function (query) {
        var terms = normalize(query).split(" ").filter(Boolean);
        if (!terms.length) {
          resultsBox.innerHTML = '<div class="search-empty">输入关键词开始搜索，例如“Wait For”“B4XPages”或“数据库”。</div>';
          if (summary) summary.textContent = "";
          return;
        }
        resultsBox.innerHTML = '<div class="search-empty">正在搜索…</div>';
        loadIndex().then(function (data) {
          var docs = (data && data.docs) || [];
          var hits = [];
          docs.forEach(function (doc) {
            var title = normalize(doc.title);
            var section = normalize(doc.section || "");
            var text = normalize(doc.text || "");
            var haystack = title + " " + section + " " + text;
            var matched = terms.every(function (term) { return haystack.indexOf(term) !== -1; });
            if (!matched) return;
            var score = 0;
            terms.forEach(function (term) {
              if (title.indexOf(term) !== -1) score += 12;
              if (section.indexOf(term) !== -1) score += 7;
              var count = text.split(term).length - 1;
              score += Math.min(count, 8);
            });
            hits.push({ doc: doc, score: score });
          });
          hits.sort(function (a, b) { return b.score - a.score; });
          if (!hits.length) {
            resultsBox.innerHTML = '<div class="search-empty">没有找到与“' + escapeHtml(query) + '”匹配的内容。可以尝试更短的关键词，或搜索英文 API 名称。</div>';
            if (summary) summary.textContent = "0 条结果";
            return;
          }
          if (summary) summary.textContent = "找到 " + hits.length + " 条结果";
          resultsBox.innerHTML = hits.slice(0, 80).map(function (hit) {
            var doc = hit.doc;
            var heading = doc.section ? doc.section : doc.title;
            var snippet = snippetFor(doc.text || "", terms);
            return '<a class="result-card" href="' + escapeHtml(root + doc.url) + '">' +
              '<div class="result-guide">' + escapeHtml(doc.guide) + '</div>' +
              '<h2>' + highlight(heading, terms) + '</h2>' +
              '<p>' + highlight(snippet, terms) + '</p>' +
              '</a>';
          }).join("");
        }).catch(function () {
          resultsBox.innerHTML = '<div class="search-empty">无法加载搜索索引。请确认通过静态服务器打开本站，而不是直接双击 HTML 文件。</div>';
        });
      };

      var params = new URLSearchParams(location.search);
      var initial = params.get("q") || "";
      if (input) input.value = initial;
      render(initial);
      if (form) {
        form.addEventListener("submit", function (event) {
          event.preventDefault();
          var query = input ? input.value.trim() : "";
          var url = new URL(location.href);
          if (query) url.searchParams.set("q", query); else url.searchParams.delete("q");
          history.replaceState(null, "", url.toString());
          render(query);
        });
      }
    }
  });
})();
