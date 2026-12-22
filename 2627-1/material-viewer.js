(function () {
  "use strict";

  const DOCUMENT_PATTERN = /^materials\/lec-(\d{2})\/(lecture-note|exercises)\.md$/;
  const DECK_PATTERN = /^lecture-(\d{2})-[a-z0-9-]+\.html$/;
  const TOPIC_ID_PATTERN = /^[a-z0-9][a-z0-9-]*$/;
  const TOPIC_COMMENT_PATTERN = /^[ \t]*<!--\s*note-topic-id:\s*([^\s]+)\s*-->[ \t]*$/gm;
  // Dấu <!-- note-collapsed --> đứng ngay trước một tiêu đề "## " làm mục cấp hai đó thu gọn được (phần Đọc thêm).
  const COLLAPSE_COMMENT_PATTERN = /^[ \t]*<!--\s*note-collapsed\s*-->[ \t]*$/gm;
  const COLLAPSE_TOKEN = "notecollapsedsectionmarker";
  // Danh sách duy nhất các loại khối ::: và nhãn mặc định; mọi regex bên dưới sinh từ đây.
  const DIRECTIVE_LABELS = Object.freeze({
    definition: "Định nghĩa",
    theorem: "Định lý",
    proposition: "Mệnh đề",
    lemma: "Bổ đề",
    corollary: "Hệ quả",
    remark: "Nhận xét",
    algorithm: "Thuật toán",
    example: "Ví dụ",
    application: "Tình huống áp dụng",
    derivation: "Suy diễn",
    proof: "Chứng minh",
    exercise: "Bài tập",
    hint: "Gợi ý",
    solution: "Lời giải"
  });
  const COLLAPSED_DIRECTIVES = new Set(["proof", "hint", "solution"]);
  const DIRECTIVE_ALTERNATION = Object.keys(DIRECTIVE_LABELS).join("|");
  const DIRECTIVE_PATTERN = new RegExp(`^(?:${DIRECTIVE_ALTERNATION})$`);
  const DIRECTIVE_START_PATTERN = new RegExp(`^:::[ \\t]*(?:${DIRECTIVE_ALTERNATION})(?:\\s|$)`, "m");
  const DIRECTIVE_BLOCK_PATTERN = new RegExp(
    `^:::[ \\t]*(${DIRECTIVE_ALTERNATION})(?:[ \\t]+([^\\n]+))?[ \\t]*\\n([\\s\\S]*?)\\n:::[ \\t]*(?:\\n|$)`
  );

  function validateAndStripTopicIds(markdown) {
    const seen = new Set();
    const pattern = new RegExp(TOPIC_COMMENT_PATTERN.source, TOPIC_COMMENT_PATTERN.flags);
    let match;
    while ((match = pattern.exec(markdown)) !== null) {
      const topicId = match[1];
      if (!TOPIC_ID_PATTERN.test(topicId)) {
        throw new Error(`Mã chủ đề “${topicId}” không đúng quy ước.`);
      }
      if (seen.has(topicId)) {
        throw new Error(`Mã chủ đề “${topicId}” bị lặp.`);
      }
      seen.add(topicId);
    }
    return markdown
      .replace(TOPIC_COMMENT_PATTERN, "")
      .replace(COLLAPSE_COMMENT_PATTERN, `\n${COLLAPSE_TOKEN}\n`);
  }

  // Bọc mục cấp hai sau mỗi dấu thu gọn trong <details>: tiêu đề nằm trong <summary>,
  // nội dung kéo tới tiêu đề cấp hai kế tiếp hoặc hết tài liệu.
  function collapseMarkedSections() {
    const markers = Array.from(contentElement.querySelectorAll("p"))
      .filter((paragraph) => paragraph.textContent.trim() === COLLAPSE_TOKEN);
    markers.forEach((marker) => {
      const heading = marker.nextElementSibling;
      marker.remove();
      if (!heading || heading.tagName !== "H2") {
        throw new Error("Dấu note-collapsed phải đứng ngay trước một tiêu đề cấp hai (##).");
      }
      const details = document.createElement("details");
      details.className = "material-section material-section--collapsed";
      const summary = document.createElement("summary");
      const body = document.createElement("div");
      body.className = "material-section__body";
      heading.before(details);
      let node = heading.nextSibling;
      while (node && !(node.nodeType === Node.ELEMENT_NODE && node.tagName === "H2")) {
        const next = node.nextSibling;
        body.appendChild(node);
        node = next;
      }
      summary.appendChild(heading);
      details.append(summary, body);
    });
  }

  // Khối mã ```python fold (chỉ khối có từ "fold"; khối ```python thường giữ nguyên): mỗi hàm hoặc lớp cấp ngoài cùng thu gọn thành <details>, <summary> chỉ chứa
  // dòng tiêu đề (kèm decorator và các dòng nối của chữ ký); phần mã trước hàm đầu tiên và mã
  // cấp ngoài cùng giữa hai hàm vẫn hiện như mã thường. Khối không có def/class giữ nguyên.
  const CODE_HEADER_PATTERN = /^(?:async[ \t]+)?(?:def|class)[ \t]/;
  const PYTHON_FOLD_INFO_PATTERN = /^python[ \t]+fold(?:[ \t]|$)/;
  const CODE_FOLD_SOURCE_CLASS = "code-fold-source";

  function splitPythonSource(source) {
    const lines = source.replace(/\n$/, "").split("\n");
    const isTopLevel = (line) => line.trim() !== "" && !/^[ \t]/.test(line);
    const isTopComment = (line) => /^#/.test(line);
    // Chú thích ở cột 0 thuộc thân hàm nếu dòng mã kế tiếp (bỏ dòng trống và chú thích) thụt lề.
    const commentBelongsToBody = (index) => {
      for (let k = index + 1; k < lines.length; k += 1) {
        if (lines[k].trim() === "" || isTopComment(lines[k])) {
          continue;
        }
        return !isTopLevel(lines[k]);
      }
      return false;
    };
    const segments = [];
    let index = 0;
    while (index < lines.length) {
      let start = index;
      while (index < lines.length && /^@/.test(lines[index])) {
        index += 1;
      }
      if (index < lines.length && CODE_HEADER_PATTERN.test(lines[index])) {
        // Tiêu đề kéo tới dòng kết thúc bằng ":" (bỏ chú thích cuối dòng), kể cả chữ ký nhiều dòng.
        while (index < lines.length && !/:\s*(?:#.*)?$/.test(lines[index])) {
          index += 1;
        }
        const headerEnd = Math.min(index, lines.length - 1);
        index = headerEnd + 1;
        while (index < lines.length && (!isTopLevel(lines[index]) || (isTopComment(lines[index]) && commentBelongsToBody(index)))) {
          index += 1;
        }
        let bodyEnd = index;
        while (bodyEnd > headerEnd + 1 && lines[bodyEnd - 1].trim() === "") {
          bodyEnd -= 1;
        }
        segments.push({
          kind: "function",
          header: lines.slice(start, headerEnd + 1).join("\n"),
          body: lines.slice(headerEnd + 1, bodyEnd).join("\n")
        });
        continue;
      }
      index = start;
      while (index < lines.length) {
        if (CODE_HEADER_PATTERN.test(lines[index]) || /^@/.test(lines[index])) {
          break;
        }
        index += 1;
      }
      if (index === start) {
        index += 1;
      }
      const plain = lines.slice(start, index);
      while (plain.length > 0 && plain[plain.length - 1].trim() === "") {
        plain.pop();
      }
      const previous = segments[segments.length - 1];
      if (plain.length > 0 && previous && previous.kind === "plain") {
        previous.text += `\n${plain.join("\n")}`;
      } else if (plain.length > 0) {
        segments.push({ kind: "plain", text: plain.join("\n") });
      }
    }
    return segments;
  }

  function codeElement(text) {
    const code = document.createElement("code");
    code.className = "language-python";
    code.textContent = text;
    return code;
  }

  function collapsePythonCode() {
    contentElement.querySelectorAll(`pre > code.language-python.${CODE_FOLD_SOURCE_CLASS}`).forEach((code) => {
      const segments = splitPythonSource(code.textContent);
      if (!segments.some((segment) => segment.kind === "function")) {
        return;
      }
      const group = document.createElement("div");
      group.className = "code-fold-group";
      segments.forEach((segment) => {
        if (segment.kind === "plain") {
          const pre = document.createElement("pre");
          pre.className = "code-fold-plain";
          pre.appendChild(codeElement(segment.text));
          group.appendChild(pre);
          return;
        }
        const details = document.createElement("details");
        details.className = "code-fold";
        const summary = document.createElement("summary");
        summary.title = "Bấm để mở hoặc thu gọn thân hàm";
        summary.appendChild(codeElement(segment.header));
        details.appendChild(summary);
        if (segment.body !== "") {
          const pre = document.createElement("pre");
          pre.className = "code-fold-body";
          pre.appendChild(codeElement(segment.body));
          details.appendChild(pre);
        }
        group.appendChild(details);
      });
      code.parentElement.replaceWith(group);
    });
  }

  // Mở mọi <details> chứa đích của một liên kết trong trang trước khi cuộn tới đích.
  function revealTarget(hash) {
    if (!hash || hash.length < 2) {
      return;
    }
    let target;
    try {
      target = document.getElementById(decodeURIComponent(hash.slice(1)));
    } catch (error) {
      return;
    }
    if (!target || !contentElement.contains(target)) {
      return;
    }
    let ancestor = target.parentElement;
    while (ancestor && ancestor !== contentElement) {
      if (ancestor.tagName === "DETAILS" && !ancestor.open) {
        ancestor.open = true;
      }
      ancestor = ancestor.parentElement;
    }
    target.scrollIntoView();
  }

  function setupInPageLinks() {
    document.addEventListener("click", (event) => {
      const link = event.target.closest('a[href^="#"]');
      if (link) {
        revealTarget(link.getAttribute("href"));
      }
    });
    window.addEventListener("hashchange", () => revealTarget(window.location.hash));
    revealTarget(window.location.hash);
  }

  const statusElement = document.getElementById("material-status");
  const layoutElement = document.getElementById("material-layout");
  const contentElement = document.getElementById("material-content");
  const titleElement = document.getElementById("material-title");
  const kindElement = document.getElementById("material-kind");
  const deckLink = document.getElementById("deck-link");
  const sourceLink = document.getElementById("source-link");
  const tocList = document.getElementById("toc-list");

  function escapeHtml(value) {
    return String(value)
      .replaceAll("&", "&amp;")
      .replaceAll("<", "&lt;")
      .replaceAll(">", "&gt;")
      .replaceAll('"', "&quot;")
      .replaceAll("'", "&#039;");
  }

  function fail(message, detail) {
    statusElement.className = "material-status material-status--error";
    statusElement.innerHTML = `<strong>Không thể mở tài liệu.</strong><span>${escapeHtml(message)}</span>`;
    if (detail) {
      console.error(detail);
    }
    layoutElement.hidden = true;
    document.title = "Không thể mở tài liệu · Giải thuật nền tảng của Khoa học dữ liệu";
  }

  function readRequest() {
    const parameters = new URLSearchParams(window.location.search);
    const documentPath = parameters.get("doc") || "";
    const deckPath = parameters.get("deck") || "";
    const documentMatch = DOCUMENT_PATTERN.exec(documentPath);
    const deckMatch = DECK_PATTERN.exec(deckPath);

    if (!documentMatch || !deckMatch) {
      throw new Error("Đường dẫn tài liệu hoặc bộ trang chiếu không đúng quy ước.");
    }
    if (documentMatch[1] !== deckMatch[1]) {
      throw new Error("Số bài của tài liệu không khớp với bộ trang chiếu.");
    }

    return {
      documentPath,
      deckPath,
      lecture: documentMatch[1],
      kind: documentMatch[2]
    };
  }

  function validateDirectives(markdown) {
    let openDirective = null;
    const lines = markdown.split(/\r?\n/);

    let fence = null;
    lines.forEach((line, index) => {
      const trimmed = line.trim();
      const fenceMatch = /^ {0,3}(```|~~~)/.exec(line);
      if (fenceMatch) {
        if (!fence) {
          fence = fenceMatch[1];
        } else if (fence === fenceMatch[1]) {
          fence = null;
        }
        return;
      }
      if (fence) {
        return;
      }
      if (/^(?: {4}|\t)/.test(line)) {
        return;
      }
      const opening = /^:::[ \t]*(\S+)(?:\s+.*)?$/.exec(trimmed);
      if (trimmed === ":::") {
        if (!openDirective) {
          throw new Error(`Dấu đóng khối ::: không có dấu mở ở dòng ${index + 1}.`);
        }
        openDirective = null;
        return;
      }
      if (!opening) {
        return;
      }
      if (!DIRECTIVE_PATTERN.test(opening[1])) {
        throw new Error(`Loại khối “${opening[1]}” không được hỗ trợ ở dòng ${index + 1}.`);
      }
      if (openDirective) {
        throw new Error(`Không được lồng khối :::; khối “${openDirective}” chưa đóng ở dòng ${index + 1}.`);
      }
      openDirective = opening[1];
    });

    if (openDirective) {
      throw new Error(`Khối “${openDirective}” chưa có dấu đóng :::.`);
    }
  }

  function protectMath(markdown) {
    const expressions = [];
    const randomValues = new Uint32Array(2);
    window.crypto.getRandomValues(randomValues);
    const tokenPrefix = `MATH${Array.from(randomValues, (value) => value.toString(36)).join("")}PLACEHOLDER`;
    const pattern = /```[\s\S]*?```|~~~[\s\S]*?~~~|`[^`\n]*`|\$\$[\s\S]*?\$\$|\$(?!\s)(?:\\.|[^$\n])+?\$/g;
    const source = markdown.replace(pattern, (match) => {
      if (match.startsWith("`") || !match.startsWith("$")) {
        return match;
      }
      const token = `${tokenPrefix}${expressions.length}TOKEN`;
      expressions.push(match);
      return token;
    });
    return { source, expressions, tokenPrefix };
  }

  function restoreMath(root, expressions, tokenPrefix) {
    const walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
    const nodes = [];
    const tokenPattern = new RegExp(`${tokenPrefix}(\\d+)TOKEN`, "g");
    while (walker.nextNode()) {
      nodes.push(walker.currentNode);
    }
    nodes.forEach((node) => {
      node.data = node.data.replace(tokenPattern, (match, index) => {
        return expressions[Number(index)] ?? match;
      });
    });
  }

  function configureMarked() {
    if (!window.marked || typeof window.marked.parse !== "function") {
      throw new Error("Không tải được thư viện Marked cục bộ.");
    }

    const directive = {
      name: "materialDirective",
      level: "block",
      start(source) {
        const index = source.match(DIRECTIVE_START_PATTERN)?.index;
        return typeof index === "number" ? index : undefined;
      },
      tokenizer(source) {
        const match = DIRECTIVE_BLOCK_PATTERN.exec(source);
        if (!match) {
          return undefined;
        }
        return {
          type: "materialDirective",
          raw: match[0],
          kind: match[1],
          title: match[2]?.trim() || "",
          tokens: this.lexer.blockTokens(match[3].trim(), [])
        };
      },
      renderer(token) {
        const label = DIRECTIVE_LABELS[token.kind];
        const title = escapeHtml(token.title || label);
        const body = this.parser.parse(token.tokens);
        if (COLLAPSED_DIRECTIVES.has(token.kind)) {
          return `<details class="material-block material-block--${token.kind}"><summary>${title}</summary><div class="material-block__body">${body}</div></details>`;
        }
        return `<section class="material-block material-block--${token.kind}"><h3>${title}</h3><div class="material-block__body">${body}</div></section>`;
      }
    };

    window.marked.use({
      gfm: true,
      breaks: false,
      renderer: {
        html(token) {
          return escapeHtml(token.text);
        },
        // ```python fold: Marked chỉ giữ từ đầu của chuỗi thông tin, nên đánh dấu khối cần thu gọn ở đây.
        code(token) {
          if (!PYTHON_FOLD_INFO_PATTERN.test(token.lang || "")) {
            return false;
          }
          const text = token.text.replace(/\n$/, "");
          return `<pre><code class="language-python ${CODE_FOLD_SOURCE_CLASS}">${escapeHtml(text)}\n</code></pre>\n`;
        }
      },
      extensions: [directive]
    });
  }

  function sanitize(html) {
    if (!window.DOMPurify || typeof window.DOMPurify.sanitize !== "function") {
      throw new Error("Không tải được thư viện DOMPurify cục bộ.");
    }
    return window.DOMPurify.sanitize(html, {
      USE_PROFILES: { html: true },
      ALLOW_DATA_ATTR: false,
      FORBID_TAGS: ["script", "style", "iframe", "object", "embed", "form", "input", "button", "textarea", "select", "option", "template", "svg", "math"],
      FORBID_ATTR: ["style", "srcset"]
    });
  }

  function slugify(value) {
    return value
      .normalize("NFD")
      .replace(/[\u0300-\u036f]/g, "")
      .replace(/đ/g, "d")
      .replace(/Đ/g, "D")
      .toLowerCase()
      .replace(/[^a-z0-9]+/g, "-")
      .replace(/^-+|-+$/g, "") || "muc";
  }

  function headingLabel(heading) {
    const clone = heading.cloneNode(true);
    clone.querySelectorAll(".katex-mathml").forEach((node) => node.remove());
    return clone.textContent.trim();
  }

  function buildTableOfContents() {
    const headings = Array.from(contentElement.querySelectorAll("h2, h3"))
      .filter((heading) => !heading.closest(".material-block"));
    const usedIds = new Map();
    const list = document.createElement("ol");

    headings.forEach((heading) => {
      const label = headingLabel(heading) || "Mục";
      const baseId = slugify(label);
      const count = usedIds.get(baseId) || 0;
      usedIds.set(baseId, count + 1);
      heading.id = count === 0 ? baseId : `${baseId}-${count + 1}`;

      const item = document.createElement("li");
      if (heading.tagName === "H3") {
        item.className = "toc-level-3";
      }
      const link = document.createElement("a");
      link.href = `#${heading.id}`;
      link.textContent = label;
      item.appendChild(link);
      list.appendChild(item);
    });

    tocList.replaceChildren(list);
    if (headings.length === 0) {
      tocList.innerHTML = '<p class="muted-text">Tài liệu chưa có mục cấp hai.</p>';
    }
  }

  function setupTocToggle() {
    const toggle = document.getElementById("toc-toggle");
    const storageKey = "material-toc-collapsed";
    let collapsed = false;
    try {
      collapsed = window.localStorage.getItem(storageKey) === "1";
    } catch (error) {
      collapsed = false;
    }

    function apply() {
      const label = collapsed ? "Hiện mục lục" : "Ẩn mục lục";
      layoutElement.classList.toggle("material-layout--toc-collapsed", collapsed);
      tocList.hidden = collapsed;
      toggle.setAttribute("aria-expanded", String(!collapsed));
      toggle.setAttribute("aria-label", label);
      toggle.title = label;
    }

    apply();
    toggle.addEventListener("click", () => {
      collapsed = !collapsed;
      apply();
      try {
        window.localStorage.setItem(storageKey, collapsed ? "1" : "0");
      } catch (error) {
        // Without storage the toggle still works for this page view.
      }
    });
  }

  function hardenLinks() {
    let removedLinks = 0;
    const allowedProtocols = new Set(["http:", "https:", "mailto:"]);
    contentElement.querySelectorAll("a[href]").forEach((link) => {
      try {
        const target = new URL(link.getAttribute("href"), window.location.href);
        if (!allowedProtocols.has(target.protocol)) {
          link.removeAttribute("href");
          removedLinks += 1;
          return;
        }
        if (target.origin !== window.location.origin) {
          link.rel = "noopener noreferrer";
        }
      } catch (error) {
        link.removeAttribute("href");
        removedLinks += 1;
      }
    });
    return removedLinks;
  }

  function renderMath() {
    if (typeof window.renderMathInElement !== "function") {
      throw new Error("Không tải được phần mở rộng auto-render của KaTeX.");
    }
    const mathErrors = [];
    window.renderMathInElement(contentElement, {
      delimiters: [
        { left: "$$", right: "$$", display: true },
        { left: "$", right: "$", display: false }
      ],
      ignoredTags: ["script", "noscript", "style", "textarea", "pre", "code", "option"],
      throwOnError: false,
      errorCallback(message) {
        mathErrors.push(message);
        console.error(message);
      }
    });
    return mathErrors.length;
  }

  function preparePrinting() {
    let previouslyOpen = [];
    window.addEventListener("beforeprint", () => {
      previouslyOpen = Array.from(contentElement.querySelectorAll("details:not([open])"));
      previouslyOpen.forEach((details) => details.setAttribute("open", ""));
    });
    window.addEventListener("afterprint", () => {
      previouslyOpen.forEach((details) => details.removeAttribute("open"));
      previouslyOpen = [];
    });
  }

  async function loadMaterial() {
    let request;
    try {
      request = readRequest();
      configureMarked();
    } catch (error) {
      fail(error.message, error);
      return;
    }

    deckLink.href = request.deckPath;
    sourceLink.href = request.documentPath;
    kindElement.textContent = request.kind === "lecture-note" ? `Ghi chú bài giảng · Bài ${request.lecture}` : `Bài tập · Bài ${request.lecture}`;

    try {
      const response = await fetch(request.documentPath, {
        credentials: "same-origin",
        cache: "no-cache"
      });
      if (!response.ok) {
        throw new Error(`Máy chủ trả mã ${response.status} khi tải Markdown.`);
      }

      const markdown = await response.text();
      validateDirectives(markdown);
      const visibleMarkdown = validateAndStripTopicIds(markdown);
      const protectedMath = protectMath(visibleMarkdown);
      const rendered = window.marked.parse(protectedMath.source);
      contentElement.innerHTML = sanitize(rendered);
      restoreMath(contentElement, protectedMath.expressions, protectedMath.tokenPrefix);

      const firstHeading = contentElement.querySelector("h1");
      if (!firstHeading || !firstHeading.textContent.trim()) {
        throw new Error("Tài liệu phải bắt đầu bằng một heading cấp một có tiêu đề.");
      }

      const title = firstHeading.textContent.trim();
      titleElement.textContent = title;
      document.title = `${title} · Giải thuật nền tảng của Khoa học dữ liệu`;
      firstHeading.remove();

      const warnings = [];
      const removedLinks = hardenLinks();
      if (removedLinks > 0) {
        warnings.push(`${removedLinks} liên kết không an toàn hoặc không hợp lệ đã bị vô hiệu hóa.`);
      }
      try {
        const mathErrors = renderMath();
        if (mathErrors > 0) {
          warnings.push(`${mathErrors} công thức cần kiểm tra.`);
        }
      } catch (mathError) {
        warnings.push("Không tải được KaTeX; nội dung văn bản vẫn được giữ nguyên.");
        console.error(mathError);
      }
      collapsePythonCode();
      collapseMarkedSections();
      buildTableOfContents();
      setupTocToggle();
      setupInPageLinks();
      preparePrinting();

      if (warnings.length === 0) {
        statusElement.hidden = true;
      } else {
        statusElement.className = "material-status material-status--warning";
        statusElement.textContent = `Tài liệu đã mở với cảnh báo: ${warnings.join(" ")}`;
        statusElement.hidden = false;
      }
      layoutElement.hidden = false;
    } catch (error) {
      fail(error.message, error);
    }
  }

  loadMaterial();
})();
