// static/js/impressoes.js
(() => {
  // Helpers
  const $ = (sel, ctx = document) => ctx.querySelector(sel);
  const $$ = (sel, ctx = document) => Array.from(ctx.querySelectorAll(sel));

  function clampInt(v, min = 0, max = 99) {
    const n = parseInt(v, 10);
    if (Number.isNaN(n)) return 0;
    return Math.max(min, Math.min(max, n));
  }

  // ---- CADEADOS: gera inputs dinamicamente (máx 6 chars) ----
  function renderCadeados(qtd) {
    const box = $("#cadeados-inputs");
    if (!box) return;
    box.innerHTML = "";

    const total = clampInt(qtd, 0, 200); // limite de segurança
    for (let i = 1; i <= total; i++) {
      const wrap = document.createElement("div");
      wrap.className = "cadeado-item";

      const lbl = document.createElement("label");
      lbl.textContent = "Cadeado " + i;

      const inp = document.createElement("input");
      inp.type = "text";
      inp.maxLength = 6;
      inp.placeholder = "XXXXXX";

      wrap.appendChild(lbl);
      wrap.appendChild(inp);
      box.appendChild(wrap);
    }
  }

  // ---- Caret: botão de “cascata” para matrícula/nome ----
  function setupCarets() {
    $$(".combo-caret").forEach((btn) => {
      btn.addEventListener("click", () => {
        const field = btn.dataset.field; // "matricula" ou "nome"
        const input = $(`.combo input[name="${field}"]`);
        if (input) input.focus();

        // Placeholder: aqui você pode abrir um modal, dropdown, etc.
        // Exemplo temporário:
        alert("Abrir seleção de " + field + " (a implementar)");
      });
    });
  }

  function setupQuantidadeCadeados() {
    const qtd = $("#qtdCadeados");
    if (!qtd) return;
    // Render inicial, se já houver valor
    renderCadeados(qtd.value);
    // Atualiza conforme digita
    qtd.addEventListener("input", () => renderCadeados(qtd.value));
  }

  // ---- Inicialização ----
  function init() {
    setupQuantidadeCadeados();
    setupCarets();
  }

  // Se o script estiver no fim do body, o DOM já está pronto;
  // ainda assim, usar DOMContentLoaded evita problemas caso mude a ordem.
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }

  function setupPrint() {
  const btn = document.getElementById('btnPrint');
  if (!btn) return;
  btn.addEventListener('click', () => window.print()); // abre o Ctrl+P
    }
function init() {
  setupQuantidadeCadeados();
  setupCarets();
  setupPrint();
}

})();
