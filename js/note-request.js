/* Work & School Note Request worksheet.
   Runs entirely in the browser: nothing is sent to a server or saved
   (no network calls, no cookies, no localStorage). The PDF is built here. */
(function () {
  "use strict";

  /* ---------- code screen (a deterrent, not real security: static site) ---------- */
  var CODE_HASH = "f9a5e33adabc037eb8c9425cfcdeb48390e0764a7d9a98b4f870c9e50fdb745a";
  var gate = document.getElementById("gate"), content = document.getElementById("forms-content");
  function sha256(s) {
    return crypto.subtle.digest("SHA-256", new TextEncoder().encode(s)).then(function (b) {
      return Array.prototype.map.call(new Uint8Array(b), function (x) { return ("0" + x.toString(16)).slice(-2); }).join("");
    });
  }
  function tryCode(raw) {
    var digits = String(raw || "").replace(/\D/g, "");
    return sha256(digits).then(function (h) { return h === CODE_HASH; });
  }
  function unlock() {
    gate.hidden = true; content.hidden = false;
    try { sessionStorage.setItem("rk-forms", "1"); } catch (e) { }
  }
  if (gate && content) {
    var m = /[#&]c=([^&]+)/.exec(location.hash);
    if (m) history.replaceState(null, "", location.pathname);
    var ok = false;
    try { ok = sessionStorage.getItem("rk-forms") === "1"; } catch (e) { }
    if (ok) unlock();
    else if (m) tryCode(decodeURIComponent(m[1])).then(function (good) { if (good) unlock(); });
    document.getElementById("gate-form").addEventListener("submit", function (e) {
      e.preventDefault();
      var input = document.getElementById("gate-code"), errBox = document.getElementById("gate-err");
      tryCode(input.value).then(function (good) {
        if (good) { errBox.hidden = true; unlock(); window.scrollTo(0, 0); }
        else { errBox.hidden = false; input.select(); }
      });
    });
  }

  var form = document.getElementById("nr");
  if (!form) return;
  var err = document.getElementById("nr-err");
  var done = document.getElementById("nr-done");
  var lastBlob = null;

  /* ---------- physical demands grid ---------- */
  var DEMANDS = ["Lifting", "Carrying", "Pushing or pulling", "Gripping or grasping",
    "Fine finger work (small parts, buttons, tools)", "Typing or computer work", "Reaching overhead",
    "Climbing ladders", "Power tools or vibrating equipment", "Driving or operating machinery"];
  var FREQ = ["Never", "Sometimes", "Often", "Constantly"];
  var grid = form.querySelector(".nr-demands");
  DEMANDS.forEach(function (d, i) {
    var row = document.createElement("div");
    row.className = "nr-dr";
    row.setAttribute("data-label", "Job demand: " + d);
    var h = '<span class="nr-dl">' + d + "</span>";
    FREQ.forEach(function (f, j) {
      h += '<label><input type="radio" name="dem' + i + '" value="' + f + '"' + (j === 0 ? " required" : "") +
        '><span class="nr-fl">' + f + "</span></label>";
    });
    row.innerHTML = h;
    grid.appendChild(row);
  });

  /* ---------- branching ---------- */
  function checked(name, value) {
    var els = form.querySelectorAll('[name="' + name + '"]');
    for (var i = 0; i < els.length; i++) if (els[i].checked && els[i].value === value) return true;
    return false;
  }
  function update() {
    form.querySelectorAll("[data-if]").forEach(function (el) {
      var show = el.getAttribute("data-if").split("|").some(function (c) {
        var k = c.indexOf("=");
        return checked(c.slice(0, k), c.slice(k + 1));
      });
      el.hidden = !show;
      if (el.tagName === "FIELDSET") el.disabled = !show;
      else el.querySelectorAll("input,select,textarea").forEach(function (x) { x.disabled = !show; });
      if (el.tagName === "INPUT" || el.tagName === "TEXTAREA") el.disabled = !show;
    });
    form.querySelectorAll("label.nr-if > input, label.nr-if > textarea").forEach(function (x) {
      x.disabled = x.parentNode.hidden;
    });
    var n = 0;
    form.querySelectorAll("fieldset").forEach(function (fs) {
      var s = fs.querySelector("legend span");
      if (s && !fs.hidden) s.textContent = ++n;
    });
  }
  form.addEventListener("change", update);
  update();

  /* ---------- labels and values ---------- */
  function ownText(node) {
    var t = "";
    node.childNodes.forEach(function (c) {
      if (c.nodeType === 3) t += c.textContent;
      else if (c.nodeType === 1 && /^(EM|STRONG|SPAN)$/.test(c.tagName) && !c.querySelector("input")) t += c.textContent;
    });
    return t.replace(/\s+/g, " ").trim();
  }
  function qLabel(el) {
    if (el.type === "radio" || el.type === "checkbox") {
      if (el.closest(".nr-ack")) return ownText(el.closest("label"));
      var g = el.closest("[data-label]");
      if (g) return g.getAttribute("data-label");
      var q = el.closest(".nr-q");
      return q ? ownText(q) : el.name;
    }
    var lab = el.closest("label");
    return lab ? ownText(lab) : el.name;
  }
  function fmtDate(v) {
    var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(v);
    return m ? m[2] + "/" + m[3] + "/" + m[1] : v;
  }
  function active(el) { return !el.disabled && !el.closest("[hidden]"); }

  /* ---------- validation ---------- */
  function fail(el, msg) {
    form.querySelectorAll(".nr-bad").forEach(function (x) { x.classList.remove("nr-bad"); });
    var box = el.closest(".nr-q, .nr-checks, .nr-dr, label") || el;
    box.classList.add("nr-bad");
    err.textContent = msg;
    err.hidden = false;
    box.scrollIntoView({ behavior: "smooth", block: "center" });
    if (el.focus) try { el.focus({ preventScroll: true }); } catch (e) { }
    return false;
  }
  function validate() {
    var seen = {};
    var els = form.querySelectorAll("input,select,textarea");
    for (var i = 0; i < els.length; i++) {
      var el = els[i];
      if (!active(el)) continue;
      if (el.type === "radio") {
        if (seen[el.name]) continue;
        seen[el.name] = 1;
        var grp = form.querySelectorAll('[name="' + el.name + '"]');
        var req = false, any = false;
        grp.forEach(function (r) { if (r.required) req = true; if (r.checked) any = true; });
        if (req && !any) return fail(el, "Please answer: " + qLabel(el));
        continue;
      }
      if (el.type === "checkbox") {
        if (el.required && !el.checked) return fail(el, "Please check this box to continue.");
        continue;
      }
      var v = (el.value || "").trim();
      if (el.required && !v) return fail(el, "Please fill in: " + qLabel(el));
      var min = +el.getAttribute("data-min") || 0;
      if (v && min && v.length < min) return fail(el, "Please add more detail: " + qLabel(el));
      if (v && el.type === "email" && !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(v)) return fail(el, "Please check your email address.");
    }
    var groups = ["need", "current"];
    if (active(form.querySelector('[name="restrict"]'))) groups.push("restrict");
    for (var g = 0; g < groups.length; g++) {
      var boxes = form.querySelectorAll('[name="' + groups[g] + '"]');
      var ok = false;
      boxes.forEach(function (b) { if (b.checked) ok = true; });
      if (!ok) return fail(boxes[0], "Please check at least one: " + qLabel(boxes[0]));
    }
    var today = new Date().toISOString().slice(0, 10);
    var dob = form.elements.dob;
    if (dob.value >= today) return fail(dob, "Please check your date of birth.");
    var pairs = [["work_from", "work_to"], ["school_from", "school_to"]];
    for (var p = 0; p < pairs.length; p++) {
      var a = form.elements[pairs[p][0]], b = form.elements[pairs[p][1]];
      if (active(a) && a.value && b.value && b.value < a.value) return fail(b, "The end date must be after the start date.");
    }
    var sig = form.elements.sig.value.trim().toLowerCase(), nm = form.elements.name.value.trim().toLowerCase();
    if (sig !== nm) return fail(form.elements.sig, "Your typed signature must match the full name you entered in section 1.");
    err.hidden = true;
    form.querySelectorAll(".nr-bad").forEach(function (x) { x.classList.remove("nr-bad"); });
    return true;
  }

  /* ---------- collect answers by section ---------- */
  function collect() {
    var out = [];
    form.querySelectorAll("fieldset").forEach(function (fs) {
      if (fs.hidden) return;
      var sec = { title: fs.querySelector("legend").textContent.replace(/^\s*\d+\s*/, "").trim(), rows: [] };
      var seen = {};
      fs.querySelectorAll("input,select,textarea").forEach(function (el) {
        if (!active(el) || seen[el.name]) return;
        if (el.type === "radio" || el.type === "checkbox") {
          seen[el.name] = 1;
          if (el.closest(".nr-ack")) {
            fs.querySelectorAll(".nr-ack input").forEach(function (a) { seen[a.name] = 1; sec.rows.push(["Confirmed", qLabel(a)]); });
            return;
          }
          var vals = [];
          fs.querySelectorAll('[name="' + el.name + '"]').forEach(function (x) { if (x.checked) vals.push(x.value); });
          sec.rows.push([qLabel(el), vals.join("; ") || "(none)"]);
        } else {
          var v = el.value.trim();
          if (!v) return;
          sec.rows.push([qLabel(el), el.type === "date" ? fmtDate(v) : v]);
        }
      });
      out.push(sec);
    });
    return out;
  }

  /* ---------- minimal PDF writer (Helvetica, US Letter) ---------- */
  var HW = [278,278,355,556,556,889,667,191,333,333,389,584,278,333,278,278,556,556,556,556,556,556,556,556,556,556,
    278,278,584,584,584,556,1015,667,667,722,722,667,611,778,722,278,500,667,556,833,722,778,667,778,722,667,611,722,
    667,944,667,667,611,278,278,278,469,556,333,556,556,500,556,556,278,556,556,222,222,500,222,833,556,556,556,556,
    333,500,278,556,500,722,500,500,500,334,260,334,584];
  function clean(s) {
    return String(s).replace(/[‘’]/g, "'").replace(/[“”]/g, '"').replace(/[–—]/g, "-")
      .replace(/…/g, "...").replace(/[^\x20-\x7E\xA0-\xFF]/g, "?");
  }
  function width(s, size, bold) {
    var w = 0;
    for (var i = 0; i < s.length; i++) {
      var c = s.charCodeAt(i);
      w += (c >= 32 && c <= 126) ? HW[c - 32] : 556;
    }
    return w * size / 1000 * (bold ? 1.06 : 1);
  }
  function wrap(s, size, bold, maxW) {
    var lines = [];
    clean(s).split(/\n/).forEach(function (para) {
      var words = para.split(/\s+/), cur = "";
      words.forEach(function (w) {
        var t = cur ? cur + " " + w : w;
        if (width(t, size, bold) <= maxW) { cur = t; return; }
        if (cur) lines.push(cur);
        while (width(w, size, bold) > maxW) {
          var k = w.length;
          while (k > 1 && width(w.slice(0, k), size, bold) > maxW) k--;
          lines.push(w.slice(0, k)); w = w.slice(k);
        }
        cur = w;
      });
      lines.push(cur);
    });
    return lines;
  }
  function pdfStr(s) {
    var o = "(";
    for (var i = 0; i < s.length; i++) {
      var c = s.charCodeAt(i), ch = s.charAt(i);
      if (ch === "(" || ch === ")" || ch === "\\") o += "\\" + ch;
      else if (c > 126) o += "\\" + ("00" + c.toString(8)).slice(-3);
      else o += ch;
    }
    return o + ")";
  }
  function buildPdf(sections) {
    var W = 612, H = 792, M = 54, CW = W - 2 * M, pages = [], ops = [], y = H - M;
    function newPage() { if (ops.length) pages.push(ops); ops = []; y = H - M; }
    function text(x, s, size, bold, gray) {
      ops.push("BT /" + (bold ? "F2" : "F1") + " " + size + " Tf " + (gray ? "0.36 0.39 0.37 rg " : "0.09 0.16 0.13 rg ") +
        x.toFixed(1) + " " + y.toFixed(1) + " Td " + pdfStr(s) + " Tj ET");
    }
    function need(h) { if (y - h < M + 24) newPage(); }
    function rule(c) { ops.push((c || "0.89 0.86 0.80") + " RG 0.8 w " + M + " " + y.toFixed(1) + " m " + (W - M) + " " + y.toFixed(1) + " l S"); }

    var now = new Date();
    text(M, "Work & School Note Request Worksheet", 17, true); y -= 18;
    text(M, "For Raymond Y. Kim, MD  |  Orthopaedic Hand and Upper Extremity Surgery  |  (718) 208-1440", 9.5, false, true); y -= 13;
    text(M, "Completed by the patient on " + fmtDate(now.toISOString().slice(0, 10)) + ". Not a medical letter; for office use in preparing one.", 9.5, false, true);
    y -= 12; rule("0.79 0.65 0.42"); y -= 22;

    sections.forEach(function (sec) {
      need(40);
      text(M, clean(sec.title).toUpperCase(), 11, true); y -= 6; rule(); y -= 15;
      var LC = 196, VX = M + 206, VW = CW - 206;
      sec.rows.forEach(function (r) {
        var lab, val, top;
        if (String(r[1]).length > 110) {          /* long answers: label above, full width */
          lab = wrap(r[0], 8.5, true, CW); val = wrap(r[1], 10, false, CW);
          need(lab.length * 11 + val.length * 13 + 4);
          lab.forEach(function (l) { text(M, l, 8.5, true, true); y -= 11; });
          val.forEach(function (l) { need(14); text(M, l, 10, false); y -= 13; });
          y -= 5;
          return;
        }
        if (r[0] === "Confirmed") {                /* acknowledgments: one checked line each */
          val = wrap("[X]  " + r[1], 9.5, false, CW);
          need(val.length * 12.5 + 3);
          val.forEach(function (l) { text(M, l, 9.5, false); y -= 12.5; });
          y -= 3;
          return;
        }
        lab = wrap(r[0], 8.5, true, LC); val = wrap(r[1], 10, false, VW);
        var h = Math.max(lab.length * 10.5, val.length * 12.5);
        need(h + 4);
        top = y;
        lab.forEach(function (l) { text(M, l, 8.5, true, true); y -= 10.5; });
        y = top;
        val.forEach(function (l) { ops.push("BT /F1 10 Tf 0.09 0.16 0.13 rg " + VX.toFixed(1) + " " + y.toFixed(1) + " Td " + pdfStr(l) + " Tj ET"); y -= 12.5; });
        y = top - h - 4;
      });
      y -= 10;
    });
    newPage();

    var objs = [], n = pages.length;
    objs[1] = "<< /Type /Catalog /Pages 2 0 R >>";
    objs[3] = "<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >>";
    objs[4] = "<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold /Encoding /WinAnsiEncoding >>";
    var kids = [];
    pages.forEach(function (p, i) {
      var pid = 5 + i * 2, cid = pid + 1;
      var foot = "BT /F1 8 Tf 0.36 0.39 0.37 rg " + M + " 34 Td " +
        pdfStr("Patient-completed worksheet. Dr. Kim determines the content of any letter.   Page " + (i + 1) + " of " + n) + " Tj ET";
      var stream = p.concat([foot]).join("\n");
      objs[pid] = "<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] /Resources << /Font << /F1 3 0 R /F2 4 0 R >> >> /Contents " + cid + " 0 R >>";
      objs[cid] = "<< /Length " + stream.length + " >>\nstream\n" + stream + "\nendstream";
      kids.push(pid + " 0 R");
    });
    objs[2] = "<< /Type /Pages /Kids [" + kids.join(" ") + "] /Count " + n + " >>";
    var out = "%PDF-1.4\n", offs = [];
    for (var k = 1; k < objs.length; k++) { offs[k] = out.length; out += k + " 0 obj\n" + objs[k] + "\nendobj\n"; }
    var xref = out.length;
    out += "xref\n0 " + objs.length + "\n0000000000 65535 f \n";
    for (k = 1; k < objs.length; k++) out += ("000000000" + offs[k]).slice(-10) + " 00000 n \n";
    out += "trailer\n<< /Size " + objs.length + " /Root 1 0 R >>\nstartxref\n" + xref + "\n%%EOF";
    var bytes = new Uint8Array(out.length);
    for (k = 0; k < out.length; k++) bytes[k] = out.charCodeAt(k) & 255;
    return new Blob([bytes], { type: "application/pdf" });
  }

  function download(blob) {
    var a = document.createElement("a");
    a.href = URL.createObjectURL(blob);
    a.download = "Letter-Request-Worksheet.pdf";
    document.body.appendChild(a);
    a.click();
    setTimeout(function () { URL.revokeObjectURL(a.href); a.remove(); }, 4000);
  }

  form.addEventListener("submit", function (e) {
    e.preventDefault();
    if (!validate()) return;
    lastBlob = buildPdf(collect());
    download(lastBlob);
    done.hidden = false;
    done.scrollIntoView({ behavior: "smooth", block: "start" });
  });
  document.getElementById("nr-again").addEventListener("click", function (e) {
    e.preventDefault();
    if (lastBlob) download(lastBlob);
  });
  document.getElementById("nr-clear").addEventListener("click", function () {
    if (!confirm("Clear everything you entered?")) return;
    form.reset(); lastBlob = null; done.hidden = true; err.hidden = true; update();
    window.scrollTo({ top: 0, behavior: "smooth" });
  });
  window.addEventListener("pagehide", function () { form.reset(); });
})();
