// Botão e janela do Chip. O site só precisa carregar este arquivo.
(function () {
  const API = new URL(document.currentScript.src).origin + '/api/chat';
  const historico = [];
  const caixa = document.createElement('div');
  caixa.innerHTML = `
  <style>
    #chip-abrir{position:fixed;right:20px;bottom:20px;z-index:99999;padding:12px 18px;border:0;border-radius:30px;background:#0b7a4b;color:#fff;font:600 15px system-ui;cursor:pointer}
    #chip-janela{position:fixed;right:20px;bottom:80px;z-index:99999;width:360px;max-width:calc(100vw - 40px);height:520px;max-height:70vh;display:flex;flex-direction:column;background:#fff;color:#12213c;border:1px solid #d9e6de;border-radius:16px;overflow:hidden;font:14px/1.5 system-ui}
    #chip-janela[hidden]{display:none}
    #chip-topo{background:#0f1b3d;color:#fff;padding:12px 16px;font-weight:600}
    #chip-msgs{flex:1;overflow-y:auto;padding:12px}
    #chip-msgs div{white-space:pre-wrap;padding:8px 12px;margin-bottom:8px;border-radius:12px;background:#e3f3ea}
    #chip-msgs div.eu{background:#0f1b3d;color:#fff;margin-left:40px}
    #chip-form{display:flex;gap:8px;padding:10px;border-top:1px solid #d9e6de}
    #chip-form input{flex:1;min-width:0;padding:8px;border:1px solid #d9e6de;border-radius:8px;font:inherit}
    #chip-form button{border:0;border-radius:8px;padding:0 14px;background:#0b7a4b;color:#fff;cursor:pointer}
  </style>
  <button id="chip-abrir" type="button">Fale com o Chip</button>
  <div id="chip-janela" hidden>
    <div id="chip-topo">Chip, assistente FreeFlex</div>
    <div id="chip-msgs" aria-live="polite"></div>
    <form id="chip-form">
      <input maxlength="500" placeholder="Pergunte sobre a FreeFlex" required>
      <button>Enviar</button>
    </form>
  </div>`;
  document.body.appendChild(caixa);

  const janela = caixa.querySelector('#chip-janela');
  const msgs = caixa.querySelector('#chip-msgs');
  const form = caixa.querySelector('#chip-form');
  const campo = form.querySelector('input');
  const botao = form.querySelector('button');

  function mostrar(texto, classe) {
    const d = document.createElement('div');
    d.className = classe || '';
    d.textContent = texto.replace(/\*\*|^#+ /gm, ''); // textContent é seguro contra código malicioso
    msgs.appendChild(d);
    msgs.scrollTop = msgs.scrollHeight;
    return d;
  }
  mostrar('Oi! Eu sou o Chip, sua assistente virtual da FreeFlex 💚 Como posso te ajudar?');

  caixa.querySelector('#chip-abrir').onclick = () => { janela.hidden = !janela.hidden; };

  form.onsubmit = async (e) => {
    e.preventDefault();
    const mensagem = campo.value.trim();
    if (!mensagem || botao.disabled) return;
    campo.value = '';
    botao.disabled = true;
    mostrar(mensagem, 'eu');
    const espera = mostrar('...');
    try {
      const r = await fetch(API, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ mensagem, historico: historico.slice(-6) })
      });
      const d = await r.json();
      if (!r.ok) throw new Error(typeof d.detail === 'string' ? d.detail : '');
      espera.textContent = d.resposta.replace(/\*\*|^#+ /gm, '');
      historico.push({ papel: 'user', texto: mensagem },
                     { papel: 'assistant', texto: d.resposta.slice(0, 2000) });
    } catch (erro) {
      espera.textContent = erro.message || 'Não consegui responder agora. Tente de novo.';
    }
    botao.disabled = false;
  };
})();
