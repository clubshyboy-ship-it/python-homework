/* 可复用选择题组件：在页面中放 <div class="quiz" data-quiz='JSON'></div>
   JSON 格式: { "q": "题干", "options": ["A","B","C"], "answer": 0, "explain": "解析" }
   选项点击后立即反馈（即时反馈闭环）。 */
(function () {
  function mount(el) {
    let data;
    try { data = JSON.parse(el.getAttribute("data-quiz")); }
    catch (e) { el.textContent = "[quiz 数据错误]"; return; }

    const wrap = document.createElement("div");
    wrap.className = "quiz";
    wrap.style.cssText = "border:1px solid #e0d8cc;border-radius:8px;padding:1rem 1.2rem;margin:1.4rem 0;background:#fffdf8;";

    const q = document.createElement("p");
    q.style.cssText = "font-weight:600;margin:.2rem 0 .8rem;";
    q.textContent = data.q;
    wrap.appendChild(q);

    const btns = [];
    const fb = document.createElement("p");
    fb.style.cssText = "margin:.7rem 0 0;font-size:.95rem;min-height:1.4em;";

    data.options.forEach((opt, i) => {
      const b = document.createElement("button");
      b.textContent = opt;
      b.style.cssText = "display:block;width:100%;text-align:left;margin:.35rem 0;padding:.5rem .8rem;font-family:Menlo,Consolas,monospace;font-size:.88rem;border:1px solid #d8d0c2;border-radius:6px;background:#fff;cursor:pointer;";
      b.addEventListener("click", () => {
        btns.forEach(x => { x.style.borderColor = "#d8d0c2"; x.style.background = "#fff"; });
        if (i === data.answer) {
          b.style.borderColor = "var(--ok, #2e7d32)";
          b.style.background = "#e8f2e8";
          fb.style.color = "var(--ok, #2e7d32)";
          fb.textContent = "✓ 正确。" + (data.explain || "");
        } else {
          b.style.borderColor = "var(--bad, #c62828)";
          b.style.background = "#fbeaea";
          fb.style.color = "var(--bad, #c62828)";
          fb.textContent = "✗ 再想想。提示见题目下方解析区，或直接问老师（Agent）。";
        }
      });
      btns.push(b);
      wrap.appendChild(b);
    });

    wrap.appendChild(fb);
    el.replaceWith(wrap);
  }
  document.addEventListener("DOMContentLoaded", () => {
    document.querySelectorAll(".quiz[data-quiz]").forEach(mount);
  });
})();
