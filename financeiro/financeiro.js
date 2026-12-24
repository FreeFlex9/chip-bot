// ============================================================
// FINANCEIRO FREEFLEX v2.1
// MySQL (api.php) OU localStorage automático.
// Melhorias: editar, confirmar exclusão, máscara R$,
// filtro por período, busca, atrasado, orçamento estourado,
// CSV, contas bancárias e gráficos (barras, pizza e linha).
// ============================================================

const API = 'api.php';
const CHAVE_LOCAL = 'freeflex_financeiro_v2_1';
const MODO_LOCAL = location.protocol === 'file:';
const ano = new Date().getFullYear();

const CATEGORIAS = {
  receita: [
    { id: 'remuneracao_servicos', nome: 'Remuneração de serviços' },
    { id: 'comissao_plataforma', nome: 'Comissão da plataforma' },
    { id: 'assinaturas_planos', nome: 'Assinaturas / planos' },
    { id: 'financiamento', nome: 'Financiamento recebido' },
    { id: 'aporte_socios', nome: 'Aporte de sócios' },
    { id: 'outras_receitas', nome: 'Outras receitas' },
  ],
  despesa: [
    { id: 'remuneracao_prestadores', nome: 'Remuneração de prestadores' },
    { id: 'marketing', nome: 'Marketing e vendas' },
    { id: 'tecnologia', nome: 'Tecnologia / infraestrutura' },
    { id: 'pessoal', nome: 'Pessoal e encargos' },
    { id: 'administrativo', nome: 'Administrativo' },
    { id: 'impostos', nome: 'Impostos e taxas' },
    { id: 'financiamento_pgto', nome: 'Pagamento de financiamento' },
    { id: 'outras_despesas', nome: 'Outras despesas' },
  ],
};
const MESES = ['Jan','Fev','Mar','Abr','Mai','Jun','Jul','Ago','Set','Out','Nov','Dez'];

let estado = {
  ano,
  orcamento: {},
  lancamentos: [],
  contas: [],
  contasBancarias: [],
  fechamentos: {},
  fluxo: [],
  _localCarregado: false,
};

const uid = () => Date.now().toString(36) + Math.random().toString(36).slice(2, 7);
const brl = v => (Number(v) || 0).toLocaleString('pt-BR', { style: 'currency', currency: 'BRL' });
const pct = (p, t) => t ? ((p / t) * 100).toFixed(1) + '%' : '—';
const hojeISO = () => new Date().toISOString().slice(0, 10);
const mesDe = d => (d || '').slice(0, 7);

function toast(msg) {
  const el = document.getElementById('toast');
  el.textContent = msg;
  el.classList.add('show');
  clearTimeout(el._t);
  el._t = setTimeout(() => el.classList.remove('show'), 2200);
}

// ---------- Máscara de dinheiro ----------
function somenteNumero(v) {
  return String(v || '').replace(/\D/g, '');
}
function paraCentavos(v) {
  const n = somenteNumero(v);
  return n ? Number(n) / 100 : 0;
}
function paraInput(valor) {
  const n = Number(valor) || 0;
  return n ? n.toFixed(2).replace('.', ',') : '';
}
function aplicarMascara(input) {
  input.addEventListener('input', () => {
    const n = somenteNumero(input.value);
    if (!n) { input.value = ''; return; }
    const num = Number(n) / 100;
    input.value = num.toLocaleString('pt-BR', { minimumFractionDigits: 2, maximumFractionDigits: 2 });
  });
}

// ---------- LocalStorage ----------
function carregarLocal() {
  try {
    const raw = localStorage.getItem(CHAVE_LOCAL);
    if (raw) return JSON.parse(raw);
  } catch (e) {}
  return { orcamento: {}, lancamentos: [], contas: [], contasBancarias: [], fechamentos: {} };
}
function salvarLocal() {
  localStorage.setItem(CHAVE_LOCAL, JSON.stringify({
    orcamento: estado.orcamento,
    lancamentos: estado.lancamentos,
    contas: estado.contas,
    contasBancarias: estado.contasBancarias,
    fechamentos: estado.fechamentos,
  }));
}

// ---------- API ou Local ----------
async function api(acao, opcoes = {}) {
  if (MODO_LOCAL) return apiLocal(acao, opcoes);
  try {
    const { method = 'GET', body = null, params = {} } = opcoes;
    const qs = new URLSearchParams({ acao, ...params });
    const r = await fetch(`${API}?${qs}`, {
      method,
      headers: body ? { 'Content-Type': 'application/json' } : {},
      body: body ? JSON.stringify(body) : null,
    });
    const txt = await r.text();
    let d;
    try { d = JSON.parse(txt); } catch { throw new Error('Resposta inválida'); }
    if (!r.ok || d.erro) throw new Error(d.erro || 'Erro na API');
    return d;
  } catch (err) {
    console.warn('API indisponível, modo local:', err.message);
    return apiLocal(acao, opcoes);
  }
}

function apiLocal(acao, { body = null, params = {} } = {}) {
  if (!estado._localCarregado) {
    Object.assign(estado, carregarLocal());
    estado._localCarregado = true;
  }
  const B = body || {};

  if (acao === 'orcamento_listar') {
    const itens = Object.entries(estado.orcamento).map(([categoria, valor]) => ({
      categoria, valor,
      tipo: CATEGORIAS.receita.some(c => c.id === categoria) ? 'receita' : 'despesa',
    }));
    return Promise.resolve({ itens });
  }
  if (acao === 'orcamento_salvar') {
    estado.orcamento[B.categoria] = Number(B.valor) || 0;
    salvarLocal();
    return Promise.resolve({ ok: true });
  }
  if (acao === 'orcamento_excluir') {
    delete estado.orcamento[B.categoria];
    salvarLocal();
    return Promise.resolve({ ok: true });
  }

  if (acao === 'conta_bancaria_listar') {
    return Promise.resolve({ itens: estado.contasBancarias.slice() });
  }
  if (acao === 'conta_bancaria_salvar') {
    const id = Number(B.id) || 0;
    if (id > 0) {
      const c = estado.contasBancarias.find(x => Number(x.id) === id);
      if (c) Object.assign(c, { nome: B.nome, tipo: B.tipo, saldo_inicial: Number(B.saldo_inicial) || 0 });
      salvarLocal();
      return Promise.resolve({ id });
    }
    const novo = {
      id: uid(), nome: B.nome, tipo: B.tipo,
      saldo_inicial: Number(B.saldo_inicial) || 0,
    };
    estado.contasBancarias.push(novo);
    salvarLocal();
    return Promise.resolve({ id: novo.id });
  }
  if (acao === 'conta_bancaria_excluir') {
    estado.contasBancarias = estado.contasBancarias.filter(c => String(c.id) !== String(B.id));
    estado.lancamentos.forEach(l => { if (String(l.conta_id) === String(B.id)) l.conta_id = null; });
    estado.contas.forEach(c => { if (String(c.conta_id) === String(B.id)) c.conta_id = null; });
    salvarLocal();
    return Promise.resolve({ ok: true });
  }

  if (acao === 'lancamento_listar') {
    let lista = estado.lancamentos.slice();
    if (params.mes) lista = lista.filter(l => mesDe(l.data) === params.mes);
    if (params.tipo) lista = lista.filter(l => l.tipo === params.tipo);
    if (params.de) lista = lista.filter(l => (l.data || '') >= params.de);
    if (params.ate) lista = lista.filter(l => (l.data || '') <= params.ate);
    if (params.busca) {
      const b = params.busca.toLowerCase();
      lista = lista.filter(l =>
        (l.descricao || '').toLowerCase().includes(b) ||
        (l.categoria || '').toLowerCase().includes(b)
      );
    }
    lista = lista.slice().reverse().map(l => {
      const cb = estado.contasBancarias.find(c => String(c.id) === String(l.conta_id));
      return { ...l, conta_nome: cb ? cb.nome : null };
    });
    return Promise.resolve({ itens: lista });
  }
  if (acao === 'lancamento_adicionar' || acao === 'lancamento_editar') {
    const id = Number(B.id) || 0;
    if (acao === 'lancamento_editar' && id > 0) {
      const l = estado.lancamentos.find(x => Number(x.id) === id);
      if (l) {
        Object.assign(l, {
          tipo: B.tipo, categoria: B.categoria, descricao: B.descricao,
          valor: Number(B.valor), data: B.data, status: B.status,
          conta_id: B.conta_id || null,
        });
      }
      salvarLocal();
      return Promise.resolve({ id });
    }
    const novo = {
      id: uid(), tipo: B.tipo, categoria: B.categoria, descricao: B.descricao,
      valor: Number(B.valor), data: B.data, status: B.status,
      conta_id: B.conta_id || null,
    };
    estado.lancamentos.push(novo);
    salvarLocal();
    return Promise.resolve({ id: novo.id });
  }
  if (acao === 'lancamento_excluir') {
    estado.lancamentos = estado.lancamentos.filter(l => String(l.id) !== String(B.id));
    salvarLocal();
    return Promise.resolve({ ok: true });
  }

  if (acao === 'conta_listar') {
    const itens = estado.contas.slice().map(c => {
      const cb = estado.contasBancarias.find(x => String(x.id) === String(c.conta_id));
      return { ...c, conta_nome: cb ? cb.nome : null };
    });
    return Promise.resolve({ itens });
  }
  if (acao === 'conta_adicionar' || acao === 'conta_editar') {
    const id = Number(B.id) || 0;
    if (acao === 'conta_editar' && id > 0) {
      const c = estado.contas.find(x => Number(x.id) === id);
      if (c) {
        Object.assign(c, {
          tipo: B.tipo, categoria: B.categoria, descricao: B.descricao,
          valor: Number(B.valor), vencimento: B.vencimento,
          conta_id: B.conta_id || null,
        });
      }
      salvarLocal();
      return Promise.resolve({ id });
    }
    const nova = {
      id: uid(), tipo: B.tipo, categoria: B.categoria, descricao: B.descricao,
      valor: Number(B.valor), vencimento: B.vencimento, status: 'pendente',
      conta_id: B.conta_id || null,
    };
    estado.contas.push(nova);
    salvarLocal();
    return Promise.resolve({ id: nova.id });
  }
  if (acao === 'conta_pagar') {
    const c = estado.contas.find(x => String(x.id) === String(B.id));
    if (c && c.status !== 'pago') {
      c.status = 'pago';
      estado.lancamentos.push({
        id: uid(),
        tipo: c.tipo === 'receber' ? 'receita' : 'despesa',
        categoria: c.categoria, descricao: c.descricao,
        valor: Number(c.valor), data: hojeISO(), status: 'realizado',
        conta_id: c.conta_id || null,
      });
      salvarLocal();
    }
    return Promise.resolve({ ok: true });
  }
  if (acao === 'conta_excluir') {
    estado.contas = estado.contas.filter(c => String(c.id) !== String(B.id));
    salvarLocal();
    return Promise.resolve({ ok: true });
  }

  if (acao === 'fechamento_listar') {
    const itens = Object.entries(estado.fechamentos).map(([mes, f]) => ({ mes, ...f }));
    return Promise.resolve({ itens });
  }
  if (acao === 'fechamento_fechar') {
    const mes = B.mes;
    const t = totaisPorTipo(lancamentosDoMes(mes).filter(l => l.status === 'realizado'));
    estado.fechamentos[mes] = {
      receita: t.receita, despesa: t.despesa, resultado: t.resultado,
      fechado_em: new Date().toLocaleString('pt-BR'),
    };
    salvarLocal();
    return Promise.resolve({ ok: true });
  }
  if (acao === 'fechamento_reabrir') {
    delete estado.fechamentos[B.mes];
    salvarLocal();
    return Promise.resolve({ ok: true });
  }

  if (acao === 'fluxo') {
    const meses = [];
    for (let m = 1; m <= 12; m++) {
      const mes = `${ano}-${String(m).padStart(2, '0')}`;
      meses.push({ mes, receber: 0, pagar: 0, real_receita: 0, real_despesa: 0 });
    }
    estado.contas.filter(c => c.status === 'pendente' && (c.vencimento || '').startsWith(String(ano)))
      .forEach(c => {
        const idx = Number(c.vencimento.slice(5, 7)) - 1;
        if (idx >= 0 && idx < 12) {
          if (c.tipo === 'receber') meses[idx].receber += Number(c.valor);
          else meses[idx].pagar += Number(c.valor);
        }
      });
    estado.lancamentos.filter(l => l.status === 'realizado' && (l.data || '').startsWith(String(ano)))
      .forEach(l => {
        const idx = Number(l.data.slice(5, 7)) - 1;
        if (idx >= 0 && idx < 12) {
          if (l.tipo === 'receita') meses[idx].real_receita += Number(l.valor);
          else meses[idx].real_despesa += Number(l.valor);
        }
      });
    return Promise.resolve({ meses });
  }
  return Promise.resolve({ ok: true });
}

// ---------- Helpers ----------
function nomeCat(id) {
  for (const t of ['receita', 'despesa']) {
    const c = CATEGORIAS[t].find(x => x.id === id);
    if (c) return c.nome;
  }
  return id;
}
function popularCategorias(select, tipoFixo) {
  const tipo = tipoFixo || select.dataset.tipo;
  select.innerHTML = '';
  (CATEGORIAS[tipo] || []).forEach(c => {
    const o = document.createElement('option');
    o.value = c.id; o.textContent = c.nome;
    select.appendChild(o);
  });
}
function popularMeses(select, incluirTodos) {
  select.innerHTML = '';
  if (incluirTodos) {
    const o = document.createElement('option'); o.value = ''; o.textContent = 'Todos';
    select.appendChild(o);
  }
  for (let m = 1; m <= 12; m++) {
    const o = document.createElement('option');
    o.value = `${ano}-${String(m).padStart(2, '0')}`;
    o.textContent = `${MESES[m - 1]}/${ano}`;
    select.appendChild(o);
  }
}
function popularContasBancarias(select) {
  const valorAtual = select.value;
  select.innerHTML = '<option value="">Sem conta</option>';
  estado.contasBancarias.forEach(c => {
    const o = document.createElement('option');
    o.value = c.id; o.textContent = c.nome;
    select.appendChild(o);
  });
  if ([...select.options].some(o => o.value === valorAtual)) select.value = valorAtual;
}
function atualizarCategoriaDoLancamento() {
  const tipo = document.getElementById('lanTipo').value;
  const sel = document.getElementById('lanCategoria');
  const atual = sel.value;
  sel.dataset.tipo = tipo;
  popularCategorias(sel, tipo);
  if ([...sel.options].some(o => o.value === atual)) sel.value = atual;
}
function atualizarCategoriaDaConta() {
  const tipo = document.getElementById('contaTipo').value;
  const tipoCat = tipo === 'receber' ? 'receita' : 'despesa';
  const sel = document.getElementById('contaCategoria');
  const atual = sel.value;
  sel.dataset.tipo = tipoCat;
  popularCategorias(sel, tipoCat);
  if ([...sel.options].some(o => o.value === atual)) sel.value = atual;
}

// ---------- Carregar ----------
async function carregarTudo() {
  const [orc, cb, lan, con, fec, flu] = await Promise.all([
    api('orcamento_listar', { params: { ano } }),
    api('conta_bancaria_listar'),
    api('lancamento_listar', {
      params: {
        mes: document.getElementById('filtroMes').value || '',
        tipo: document.getElementById('filtroTipo').value || '',
        de: document.getElementById('filtroDe').value || '',
        ate: document.getElementById('filtroAte').value || '',
        busca: document.getElementById('filtroBusca').value || '',
      },
    }),
    api('conta_listar'),
    api('fechamento_listar'),
    api('fluxo', { params: { ano } }),
  ]);

  estado.orcamento = {};
  (orc.itens || []).forEach(i => { estado.orcamento[i.categoria] = Number(i.valor); });
  estado.contasBancarias = cb.itens || [];
  estado.lancamentos = (lan.itens || []).map(l => ({ ...l, valor: Number(l.valor) }));
  estado.contas = (con.itens || []).map(c => ({ ...c, valor: Number(c.valor) }));
  estado.fechamentos = {};
  (fec.itens || []).forEach(f => { estado.fechamentos[f.mes] = f; });
  estado.fluxo = flu.meses || [];

  popularContasBancarias(document.getElementById('lanConta'));
  popularContasBancarias(document.getElementById('contaContaBancaria'));

  renderTudo();
}

// ---------- Cálculos ----------
function lancamentosDoMes(mes) {
  return estado.lancamentos.filter(l => mesDe(l.data) === mes);
}
function totaisPorTipo(lista) {
  let receita = 0, despesa = 0;
  lista.forEach(l => {
    if (l.tipo === 'receita') receita += Number(l.valor) || 0;
    else despesa += Number(l.valor) || 0;
  });
  return { receita, despesa, resultado: receita - despesa };
}
function realizadoPorCategoria(tipo) {
  const mapa = {};
  estado.lancamentos.forEach(l => {
    if (l.tipo !== tipo || l.status !== 'realizado') return;
    mapa[l.categoria] = (mapa[l.categoria] || 0) + (Number(l.valor) || 0);
  });
  return mapa;
}
function saldoDaConta(cb) {
  let saldo = Number(cb.saldo_inicial) || 0;
  estado.lancamentos.forEach(l => {
    if (l.status !== 'realizado' || String(l.conta_id) !== String(cb.id)) return;
    saldo += l.tipo === 'receita' ? Number(l.valor) : -Number(l.valor);
  });
  return saldo;
}
function saldoTotalContas() {
  if (!estado.contasBancarias.length) {
    return totaisPorTipo(estado.lancamentos.filter(l => l.status === 'realizado')).resultado;
  }
  return estado.contasBancarias.reduce((s, c) => s + saldoDaConta(c), 0);
}

// ---------- Render ----------
function renderResumo() {
  document.getElementById('anoResumo').textContent = ano;
  const t = totaisPorTipo(estado.lancamentos.filter(l => l.status === 'realizado'));
  document.getElementById('rReceita').textContent = brl(t.receita);
  document.getElementById('rDespesa').textContent = brl(t.despesa);
  const res = document.getElementById('rResultado');
  res.textContent = brl(t.resultado);
  res.style.color = t.resultado >= 0 ? 'var(--verde)' : 'var(--vermelho)';
  document.getElementById('rSaldo').textContent = brl(saldoTotalContas());

  const previstoTotal = Object.values(estado.orcamento).reduce((a, b) => a + (Number(b) || 0), 0);
  const maior = Math.max(previstoTotal, t.receita + t.despesa, 1);
  document.getElementById('barOrc').style.width = (previstoTotal / maior * 100) + '%';
  document.getElementById('barReal').style.width = ((t.receita + t.despesa) / maior * 100) + '%';
  document.getElementById('txtOrc').textContent = `Previsto: ${brl(previstoTotal)}`;
  document.getElementById('txtReal').textContent = `Realizado: ${brl(t.receita + t.despesa)}`;
}

function renderContasBancarias() {
  const tbody = document.querySelector('#tabelaContasBancarias tbody');
  tbody.innerHTML = '';
  if (!estado.contasBancarias.length) {
    tbody.innerHTML = `<tr><td colspan="5">Nenhuma conta bancária cadastrada.</td></tr>`;
    return;
  }
  estado.contasBancarias.forEach(cb => {
    const saldo = saldoDaConta(cb);
    const tr = document.createElement('tr');
    tr.innerHTML = `
      <td>${cb.nome}</td>
      <td><span class="tag ${cb.tipo === 'caixa' ? 'previsto' : 'receita'}">${cb.tipo === 'caixa' ? 'Caixa' : 'Banco'}</span></td>
      <td class="valor">${brl(cb.saldo_inicial)}</td>
      <td class="valor ${saldo >= 0 ? 'pos' : 'neg'}">${brl(saldo)}</td>
      <td>
        <button class="sec" data-edit-cb="${cb.id}">Editar</button>
        <button class="sec" data-del-cb="${cb.id}">Excluir</button>
      </td>
    `;
    tbody.appendChild(tr);
  });
  tbody.querySelectorAll('[data-edit-cb]').forEach(b => {
    b.addEventListener('click', () => {
      const cb = estado.contasBancarias.find(x => String(x.id) === b.dataset.editCb);
      if (!cb) return;
      document.getElementById('cbId').value = cb.id;
      document.getElementById('cbNome').value = cb.nome;
      document.getElementById('cbTipo').value = cb.tipo;
      document.getElementById('cbSaldo').value = paraInput(cb.saldo_inicial);
      document.getElementById('cbSalvar').textContent = 'Salvar alterações';
      document.getElementById('cbCancelar').hidden = false;
    });
  });
  tbody.querySelectorAll('[data-del-cb]').forEach(b => {
    b.addEventListener('click', async () => {
      if (!confirm('Excluir esta conta bancária?')) return;
      await api('conta_bancaria_excluir', { method: 'POST', body: { id: b.dataset.delCb } });
      toast('Conta bancária removida.');
      carregarTudo();
    });
  });
}

function renderOrcamento() {
  const tbody = document.querySelector('#tabelaOrcamento tbody');
  tbody.innerHTML = '';
  const recReal = realizadoPorCategoria('receita');
  const despReal = realizadoPorCategoria('despesa');
  let totalPrev = 0, totalReal = 0;

  ['receita', 'despesa'].forEach(tipo => {
    CATEGORIAS[tipo].forEach(cat => {
      const prev = Number(estado.orcamento[cat.id]) || 0;
      const real = (tipo === 'receita' ? recReal[cat.id] : despReal[cat.id]) || 0;
      if (prev === 0 && real === 0) return;
      totalPrev += prev; totalReal += real;
      const estourou = prev > 0 && real > prev;
      const tr = document.createElement('tr');
      if (estourou) tr.classList.add('estourado');
      tr.innerHTML = `
        <td>${cat.nome} <span class="tag ${tipo}">${tipo === 'receita' ? 'Receita' : 'Despesa'}</span></td>
        <td class="valor">${brl(prev)}</td>
        <td class="valor">${brl(real)}</td>
        <td class="valor">${pct(real, prev)}</td>
        <td><button class="sec" data-del-orc="${cat.id}">Excluir</button></td>
      `;
      tbody.appendChild(tr);
    });
  });

  if (!tbody.children.length) {
    tbody.innerHTML = `<tr><td colspan="5">Nenhum orçamento cadastrado ainda.</td></tr>`;
  } else {
    const tr = document.createElement('tr');
    tr.innerHTML = `
      <td><strong>Total</strong></td>
      <td class="valor"><strong>${brl(totalPrev)}</strong></td>
      <td class="valor"><strong>${brl(totalReal)}</strong></td>
      <td class="valor"><strong>${pct(totalReal, totalPrev)}</strong></td>
      <td></td>
    `;
    tbody.appendChild(tr);
  }

  tbody.querySelectorAll('[data-del-orc]').forEach(b => {
    b.addEventListener('click', async () => {
      if (!confirm('Excluir este orçamento?')) return;
      await api('orcamento_excluir', { method: 'POST', body: { ano, categoria: b.dataset.delOrc } });
      toast('Orçamento removido.');
      carregarTudo();
    });
  });
}

function renderLancamentos() {
  const tbody = document.querySelector('#tabelaLancamentos tbody');
  tbody.innerHTML = '';
  const lista = estado.lancamentos.slice().sort((a, b) => (b.data || '').localeCompare(a.data || ''));
  if (!lista.length) {
    tbody.innerHTML = `<tr><td colspan="8">Nenhum lançamento encontrado.</td></tr>`;
    return;
  }
  lista.forEach(l => {
    const tr = document.createElement('tr');
    tr.innerHTML = `
      <td>${l.data || ''}</td>
      <td><span class="tag ${l.tipo}">${l.tipo === 'receita' ? 'Receita' : 'Despesa'}</span></td>
      <td>${nomeCat(l.categoria)}</td>
      <td>${l.descricao || ''}</td>
      <td>${l.conta_nome || '—'}</td>
      <td class="valor ${l.tipo === 'receita' ? 'pos' : 'neg'}">${brl(l.valor)}</td>
      <td><span class="tag ${l.status}">${l.status === 'realizado' ? 'Realizado' : 'Previsto'}</span></td>
      <td>
        <button class="sec" data-edit-lan="${l.id}">Editar</button>
        <button class="sec" data-del-lan="${l.id}">Excluir</button>
      </td>
    `;
    tbody.appendChild(tr);
  });
  tbody.querySelectorAll('[data-edit-lan]').forEach(b => {
    b.addEventListener('click', () => {
      const l = estado.lancamentos.find(x => String(x.id) === b.dataset.editLan);
      if (!l) return;
      document.getElementById('lanId').value = l.id;
      document.getElementById('lanTipo').value = l.tipo;
      atualizarCategoriaDoLancamento();
      document.getElementById('lanCategoria').value = l.categoria;
      document.getElementById('lanDescricao').value = l.descricao;
      document.getElementById('lanValor').value = paraInput(l.valor);
      document.getElementById('lanData').value = l.data;
      document.getElementById('lanStatus').value = l.status;
      document.getElementById('lanConta').value = l.conta_id || '';
      document.getElementById('lanSalvar').textContent = 'Salvar alterações';
      document.getElementById('lanCancelar').hidden = false;
    });
  });
  tbody.querySelectorAll('[data-del-lan]').forEach(b => {
    b.addEventListener('click', async () => {
      if (!confirm('Excluir este lançamento?')) return;
      await api('lancamento_excluir', { method: 'POST', body: { id: b.dataset.delLan } });
      toast('Lançamento removido.');
      carregarTudo();
    });
  });
}

function renderContas() {
  const tbody = document.querySelector('#tabelaContas tbody');
  tbody.innerHTML = '';
  const lista = estado.contas.slice().sort((a, b) => (a.vencimento || '').localeCompare(b.vencimento || ''));
  if (!lista.length) {
    tbody.innerHTML = `<tr><td colspan="8">Nenhuma conta cadastrada.</td></tr>`;
    return;
  }
  const hoje = hojeISO();
  lista.forEach(c => {
    const atrasada = c.status !== 'pago' && c.vencimento < hoje;
    const tr = document.createElement('tr');
    tr.innerHTML = `
      <td>${c.vencimento || ''}</td>
      <td><span class="tag ${c.tipo === 'receber' ? 'receita' : 'despesa'}">${c.tipo === 'receber' ? 'A receber' : 'A pagar'}</span></td>
      <td>${nomeCat(c.categoria)}</td>
      <td>${c.descricao || ''}</td>
      <td>${c.conta_nome || '—'}</td>
      <td class="valor">${brl(c.valor)}</td>
      <td>${c.status === 'pago'
        ? '<span class="tag realizado">Pago</span>'
        : (atrasada
            ? '<span class="tag atrasado">Atrasado</span>'
            : '<span class="tag previsto">Pendente</span>')}</td>
      <td>
        ${c.status !== 'pago' ? `<button class="sec" data-pagar="${c.id}">Marcar pago</button>` : ''}
        <button class="sec" data-edit-conta="${c.id}">Editar</button>
        <button class="sec" data-del-conta="${c.id}">Excluir</button>
      </td>
    `;
    tbody.appendChild(tr);
  });

  tbody.querySelectorAll('[data-pagar]').forEach(b => {
    b.addEventListener('click', async () => {
      await api('conta_pagar', { method: 'POST', body: { id: b.dataset.pagar } });
      toast('Conta marcada como paga e lançamento criado.');
      carregarTudo();
    });
  });
  tbody.querySelectorAll('[data-edit-conta]').forEach(b => {
    b.addEventListener('click', () => {
      const c = estado.contas.find(x => String(x.id) === b.dataset.editConta);
      if (!c) return;
      document.getElementById('contaId').value = c.id;
      document.getElementById('contaTipo').value = c.tipo;
      atualizarCategoriaDaConta();
      document.getElementById('contaCategoria').value = c.categoria;
      document.getElementById('contaDescricao').value = c.descricao;
      document.getElementById('contaValor').value = paraInput(c.valor);
      document.getElementById('contaVencimento').value = c.vencimento;
      document.getElementById('contaContaBancaria').value = c.conta_id || '';
      document.getElementById('contaSalvar').textContent = 'Salvar alterações';
      document.getElementById('contaCancelar').hidden = false;
    });
  });
  tbody.querySelectorAll('[data-del-conta]').forEach(b => {
    b.addEventListener('click', async () => {
      if (!confirm('Excluir esta conta?')) return;
      await api('conta_excluir', { method: 'POST', body: { id: b.dataset.delConta } });
      toast('Conta removida.');
      carregarTudo();
    });
  });
}

function renderDre() {
  const mes = document.getElementById('dreMes').value;
  const lista = mes ? lancamentosDoMes(mes) : estado.lancamentos;
  const t = totaisPorTipo(lista.filter(l => l.status === 'realizado'));
  const recPorCat = {}, despPorCat = {};
  lista.filter(l => l.status === 'realizado').forEach(l => {
    const alvo = l.tipo === 'receita' ? recPorCat : despPorCat;
    alvo[l.categoria] = (alvo[l.categoria] || 0) + (Number(l.valor) || 0);
  });
  const linhas = [];
  linhas.push({ rotulo: 'Receita bruta', valor: t.receita, forte: true });
  Object.entries(recPorCat).forEach(([id, v]) => linhas.push({ rotulo: '  ' + nomeCat(id), valor: v }));
  linhas.push({ rotulo: 'Despesas totais', valor: -t.despesa, forte: true });
  Object.entries(despPorCat).forEach(([id, v]) => linhas.push({ rotulo: '  ' + nomeCat(id), valor: -v }));
  linhas.push({ rotulo: 'Resultado líquido', valor: t.resultado, forte: true });

  const tbody = document.querySelector('#tabelaDre tbody');
  tbody.innerHTML = '';
  linhas.forEach(l => {
    const tr = document.createElement('tr');
    const p = t.receita ? (l.valor / t.receita * 100).toFixed(1) + '%' : '—';
    tr.innerHTML = `
      <td>${l.forte ? `<strong>${l.rotulo}</strong>` : l.rotulo}</td>
      <td class="valor ${l.valor >= 0 ? 'pos' : 'neg'}">${l.forte ? `<strong>${brl(l.valor)}</strong>` : brl(l.valor)}</td>
      <td class="valor">${p}</td>
    `;
    tbody.appendChild(tr);
  });
}

function renderFechamentos() {
  const tbody = document.querySelector('#tabelaFechamentos tbody');
  tbody.innerHTML = '';
  const meses = Object.keys(estado.fechamentos).sort();
  if (!meses.length) {
    tbody.innerHTML = `<tr><td colspan="6">Nenhum mês fechado ainda.</td></tr>`;
  } else {
    meses.forEach(m => {
      const f = estado.fechamentos[m];
      const tr = document.createElement('tr');
      tr.innerHTML = `
        <td>${m}</td>
        <td class="valor pos">${brl(f.receita)}</td>
        <td class="valor neg">${brl(f.despesa)}</td>
        <td class="valor ${f.resultado >= 0 ? 'pos' : 'neg'}">${brl(f.resultado)}</td>
        <td>${f.fechado_em || ''}</td>
        <td><span class="tag fechado">Fechado</span></td>
      `;
      tbody.appendChild(tr);
    });
  }
  const mesSel = document.getElementById('fechMes').value;
  const resumo = document.getElementById('fechResumo');
  if (!mesSel) { resumo.innerHTML = ''; return; }
  const t = totaisPorTipo(lancamentosDoMes(mesSel).filter(l => l.status === 'realizado'));
  const fechado = estado.fechamentos[mesSel];
  resumo.innerHTML = `
    <strong>Mês ${mesSel} ${fechado ? '(FECHADO)' : '(aberto)'}</strong>
    Receita: ${brl(t.receita)} · Despesa: ${brl(t.despesa)} · Resultado: <strong>${brl(t.resultado)}</strong>
  `;
  document.getElementById('btnFechar').disabled = !!fechado;
  document.getElementById('btnReabrir').disabled = !fechado;
}

function renderFluxo() {
  const tbody = document.querySelector('#tabelaFluxo tbody');
  tbody.innerHTML = '';
  let saldoAcum = 0;
  estado.fluxo.forEach(m => {
    const saldoMes = (m.real_receita + m.receber) - (m.real_despesa + m.pagar);
    saldoAcum += saldoMes;
    const tr = document.createElement('tr');
    tr.innerHTML = `
      <td>${m.mes}</td>
      <td class="valor pos">${brl(m.receber)}</td>
      <td class="valor neg">${brl(m.pagar)}</td>
      <td class="valor pos">${brl(m.real_receita)}</td>
      <td class="valor neg">${brl(m.real_despesa)}</td>
      <td class="valor ${saldoAcum >= 0 ? 'pos' : 'neg'}"><strong>${brl(saldoAcum)}</strong></td>
    `;
    tbody.appendChild(tr);
  });
}

// ---------- Gráficos ----------
function prepararCanvas(id, h = 220) {
  const cv = document.getElementById(id);
  if (!cv) return null;
  const dpr = window.devicePixelRatio || 1;
  const w = cv.clientWidth || 400;
  cv.width = w * dpr;
  cv.height = h * dpr;
  const ctx = cv.getContext('2d');
  ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
  ctx.clearRect(0, 0, w, h);
  return { cv, ctx, w, h };
}

function desenharBarras(canvasId, labels, series, cores) {
  const p = prepararCanvas(canvasId);
  if (!p) return;
  const { ctx, w, h } = p;
  if (!labels.length) {
    ctx.fillStyle = '#5d6c80';
    ctx.font = '12px sans-serif';
    ctx.fillText('Sem dados para exibir.', 16, 40);
    return;
  }
  const max = Math.max(1, ...series.flatMap(s => s.dados));
  const padL = 46, padB = 28, padT = 10, padR = 10;
  const cw = (w - padL - padR) / Math.max(labels.length, 1);
  const ch = h - padT - padB;

  ctx.strokeStyle = '#e5efe9';
  ctx.fillStyle = '#5d6c80';
  ctx.font = '10px sans-serif';
  for (let i = 0; i <= 4; i++) {
    const y = padT + ch - (ch * i / 4);
    ctx.beginPath(); ctx.moveTo(padL, y); ctx.lineTo(w - padR, y); ctx.stroke();
    const val = (max * i / 4).toLocaleString('pt-BR', { maximumFractionDigits: 0 });
    ctx.fillText(val, 2, y + 3);
  }
  labels.forEach((lab, i) => {
    const x0 = padL + i * cw;
    const bw = cw / (series.length + 1);
    series.forEach((s, j) => {
      const v = s.dados[i] || 0;
      const bh = ch * (v / max);
      ctx.fillStyle = cores[j] || '#0b7a4b';
      ctx.fillRect(x0 + bw * (j + 0.5), padT + ch - bh, Math.max(4, bw * 0.8), bh);
    });
    ctx.fillStyle = '#5d6c80';
    ctx.fillText(lab, x0 + cw / 2 - 8, h - 8);
  });
}

function desenharPizza(canvasId, labels, dados, cores) {
  const p = prepararCanvas(canvasId);
  if (!p) return;
  const { ctx, w, h } = p;
  const total = dados.reduce((a, b) => a + b, 0);
  if (!total) {
    ctx.fillStyle = '#5d6c80';
    ctx.font = '12px sans-serif';
    ctx.fillText('Sem despesas realizadas ainda.', 16, 40);
    return;
  }
  const cx = w * 0.38, cy = h / 2, r = Math.min(w * 0.32, h * 0.4);
  let ang = -Math.PI / 2;
  dados.forEach((v, i) => {
    const a = (v / total) * Math.PI * 2;
    ctx.beginPath();
    ctx.moveTo(cx, cy);
    ctx.arc(cx, cy, r, ang, ang + a);
    ctx.closePath();
    ctx.fillStyle = cores[i % cores.length];
    ctx.fill();
    ang += a;
  });

  // legenda
  ctx.font = '11px sans-serif';
  ctx.textBaseline = 'middle';
  const lx = w * 0.72;
  let ly = 24;
  labels.forEach((lab, i) => {
    if (ly > h - 10) return;
    ctx.fillStyle = cores[i % cores.length];
    ctx.fillRect(lx, ly - 5, 10, 10);
    ctx.fillStyle = '#12213c';
    const perc = ((dados[i] / total) * 100).toFixed(0) + '%';
    ctx.fillText(`${lab} (${perc})`, lx + 14, ly);
    ly += 16;
  });
}

function desenharLinha(canvasId, labels, dados) {
  const p = prepararCanvas(canvasId);
  if (!p) return;
  const { ctx, w, h } = p;
  if (!labels.length) return;
  const padL = 50, padB = 28, padT = 10, padR = 10;
  const min = Math.min(0, ...dados);
  const max = Math.max(1, ...dados);
  const ch = h - padT - padB;
  const cw = (w - padL - padR) / Math.max(labels.length - 1, 1);

  const yDe = v => padT + ch - ((v - min) / (max - min || 1)) * ch;

  ctx.strokeStyle = '#e5efe9';
  ctx.fillStyle = '#5d6c80';
  ctx.font = '10px sans-serif';
  for (let i = 0; i <= 4; i++) {
    const val = min + (max - min) * i / 4;
    const y = yDe(val);
    ctx.beginPath(); ctx.moveTo(padL, y); ctx.lineTo(w - padR, y); ctx.stroke();
    ctx.fillText(val.toLocaleString('pt-BR', { maximumFractionDigits: 0 }), 2, y + 3);
  }

  ctx.beginPath();
  dados.forEach((v, i) => {
    const x = padL + i * cw;
    const y = yDe(v);
    if (i === 0) ctx.moveTo(x, y); else ctx.lineTo(x, y);
  });
  ctx.strokeStyle = '#0b7a4b';
  ctx.lineWidth = 2;
  ctx.stroke();

  dados.forEach((v, i) => {
    const x = padL + i * cw;
    const y = yDe(v);
    ctx.beginPath();
    ctx.arc(x, y, 3, 0, Math.PI * 2);
    ctx.fillStyle = '#0b7a4b';
    ctx.fill();
    ctx.fillStyle = '#5d6c80';
    ctx.fillText(labels[i], x - 8, h - 8);
  });
}

function renderGraficos() {
  const rec = [], desp = [], saldo = [];
  let acum = 0;
  for (let m = 1; m <= 12; m++) {
    const mes = `${ano}-${String(m).padStart(2, '0')}`;
    const t = totaisPorTipo(lancamentosDoMes(mes).filter(l => l.status === 'realizado'));
    rec.push(t.receita); desp.push(t.despesa);
    acum += t.resultado;
    saldo.push(acum);
  }
  desenharBarras('graficoMeses', MESES, [{ dados: rec }, { dados: desp }], ['#0b7a4b', '#c0392b']);

  const despCat = {};
  estado.lancamentos.filter(l => l.tipo === 'despesa' && l.status === 'realizado').forEach(l => {
    despCat[l.categoria] = (despCat[l.categoria] || 0) + l.valor;
  });
  const catLabels = Object.keys(despCat).map(nomeCat);
  const catDados = Object.values(despCat);
  desenharPizza('graficoCategorias', catLabels, catDados,
    ['#f58220','#0b7a4b','#0f1b3d','#c0392b','#7fd1a6','#c85f0a','#5d6c80','#e3f3ea']);

  desenharLinha('graficoSaldo', MESES, saldo);
}

// ---------- Render geral ----------
function renderTudo() {
  renderResumo();
  renderContasBancarias();
  renderOrcamento();
  renderLancamentos();
  renderContas();
  renderDre();
  renderFechamentos();
  renderFluxo();
  renderGraficos();
}

// ---------- Eventos ----------
document.getElementById('formContaBancaria').addEventListener('submit', async e => {
  e.preventDefault();
  const id = Number(document.getElementById('cbId').value) || 0;
  const nome = document.getElementById('cbNome').value.trim();
  const tipo = document.getElementById('cbTipo').value;
  const saldo_inicial = paraCentavos(document.getElementById('cbSaldo').value);
  if (!nome) return;
  await api('conta_bancaria_salvar', { method: 'POST', body: { id, nome, tipo, saldo_inicial } });
  toast(id ? 'Conta bancária atualizada.' : 'Conta bancária salva.');
  e.target.reset();
  document.getElementById('cbId').value = '';
  document.getElementById('cbSalvar').textContent = 'Salvar conta';
  document.getElementById('cbCancelar').hidden = true;
  carregarTudo();
});
document.getElementById('cbCancelar').addEventListener('click', () => {
  document.getElementById('formContaBancaria').reset();
  document.getElementById('cbId').value = '';
  document.getElementById('cbSalvar').textContent = 'Salvar conta';
  document.getElementById('cbCancelar').hidden = true;
});

document.getElementById('formOrcamento').addEventListener('submit', async e => {
  e.preventDefault();
  const cat = document.getElementById('orcCategoria').value;
  const valor = paraCentavos(document.getElementById('orcValor').value);
  if (!cat || !valor) return;
  const tipo = CATEGORIAS.receita.some(c => c.id === cat) ? 'receita' : 'despesa';
  await api('orcamento_salvar', { method: 'POST', body: { ano, categoria: cat, tipo, valor } });
  toast('Orçamento salvo.');
  document.getElementById('orcValor').value = '';
  carregarTudo();
});

document.getElementById('formLancamento').addEventListener('submit', async e => {
  e.preventDefault();
  const id = Number(document.getElementById('lanId').value) || 0;
  const body = {
    id,
    tipo: document.getElementById('lanTipo').value,
    categoria: document.getElementById('lanCategoria').value,
    descricao: document.getElementById('lanDescricao').value.trim(),
    valor: paraCentavos(document.getElementById('lanValor').value),
    data: document.getElementById('lanData').value,
    status: document.getElementById('lanStatus').value,
    conta_id: document.getElementById('lanConta').value || null,
  };
  if (!body.descricao || !body.valor || !body.data) return;
  await api(id ? 'lancamento_editar' : 'lancamento_adicionar', { method: 'POST', body });
  toast(id ? 'Lançamento atualizado.' : 'Lançamento adicionado.');
  document.getElementById('lanId').value = '';
  document.getElementById('lanDescricao').value = '';
  document.getElementById('lanValor').value = '';
  document.getElementById('lanData').value = hojeISO();
  document.getElementById('lanSalvar').textContent = 'Adicionar';
  document.getElementById('lanCancelar').hidden = true;
  atualizarCategoriaDoLancamento();
  carregarTudo();
});
document.getElementById('lanCancelar').addEventListener('click', () => {
  document.getElementById('lanId').value = '';
  document.getElementById('lanDescricao').value = '';
  document.getElementById('lanValor').value = '';
  document.getElementById('lanData').value = hojeISO();
  document.getElementById('lanSalvar').textContent = 'Adicionar';
  document.getElementById('lanCancelar').hidden = true;
});

document.getElementById('formConta').addEventListener('submit', async e => {
  e.preventDefault();
  const id = Number(document.getElementById('contaId').value) || 0;
  const body = {
    id,
    tipo: document.getElementById('contaTipo').value,
    categoria: document.getElementById('contaCategoria').value,
    descricao: document.getElementById('contaDescricao').value.trim(),
    valor: paraCentavos(document.getElementById('contaValor').value),
    vencimento: document.getElementById('contaVencimento').value,
    conta_id: document.getElementById('contaContaBancaria').value || null,
  };
  if (!body.descricao || !body.valor || !body.vencimento) return;
  await api(id ? 'conta_editar' : 'conta_adicionar', { method: 'POST', body });
  toast(id ? 'Conta atualizada.' : 'Conta adicionada.');
  document.getElementById('contaId').value = '';
  document.getElementById('contaDescricao').value = '';
  document.getElementById('contaValor').value = '';
  document.getElementById('contaVencimento').value = hojeISO();
  document.getElementById('contaSalvar').textContent = 'Adicionar conta';
  document.getElementById('contaCancelar').hidden = true;
  atualizarCategoriaDaConta();
  carregarTudo();
});
document.getElementById('contaCancelar').addEventListener('click', () => {
  document.getElementById('contaId').value = '';
  document.getElementById('contaDescricao').value = '';
  document.getElementById('contaValor').value = '';
  document.getElementById('contaVencimento').value = hojeISO();
  document.getElementById('contaSalvar').textContent = 'Adicionar conta';
  document.getElementById('contaCancelar').hidden = true;
});

document.getElementById('lanTipo').addEventListener('change', atualizarCategoriaDoLancamento);
document.getElementById('contaTipo').addEventListener('change', atualizarCategoriaDaConta);

['filtroMes','filtroTipo','filtroDe','filtroAte','filtroBusca'].forEach(id => {
  const el = document.getElementById(id);
  el.addEventListener('change', carregarTudo);
  if (id === 'filtroBusca') el.addEventListener('input', () => {
    clearTimeout(el._t);
    el._t = setTimeout(carregarTudo, 300);
  });
});
document.getElementById('dreMes').addEventListener('change', renderDre);
document.getElementById('fechMes').addEventListener('change', renderFechamentos);

document.getElementById('btnFechar').addEventListener('click', async () => {
  const mes = document.getElementById('fechMes').value;
  if (!mes) return;
  await api('fechamento_fechar', { method: 'POST', body: { mes } });
  toast(`Mês ${mes} fechado.`);
  carregarTudo();
});
document.getElementById('btnReabrir').addEventListener('click', async () => {
  const mes = document.getElementById('fechMes').value;
  if (!mes) return;
  if (!confirm(`Reabrir o mês ${mes}?`)) return;
  await api('fechamento_reabrir', { method: 'POST', body: { mes } });
  toast(`Mês ${mes} reaberto.`);
  carregarTudo();
});

document.getElementById('btnExportar').addEventListener('click', () => {
  const dados = {
    ano, orcamento: estado.orcamento, lancamentos: estado.lancamentos,
    contas: estado.contas, contasBancarias: estado.contasBancarias,
    fechamentos: estado.fechamentos,
  };
  const blob = new Blob([JSON.stringify(dados, null, 2)], { type: 'application/json' });
  const a = document.createElement('a');
  a.href = URL.createObjectURL(blob);
  a.download = `financeiro-freeflex-${ano}.json`;
  a.click();
  URL.revokeObjectURL(a.href);
});

document.getElementById('btnExportarCsv').addEventListener('click', () => {
  const linhas = [['Data','Tipo','Categoria','Descrição','Conta','Valor','Status']];
  estado.lancamentos
    .slice().sort((a, b) => (a.data || '').localeCompare(b.data || ''))
    .forEach(l => {
      linhas.push([
        l.data, l.tipo, nomeCat(l.categoria), l.descricao, l.conta_nome || '',
        String(Number(l.valor).toFixed(2)).replace('.', ','), l.status
      ]);
    });
  const csv = linhas.map(r => r.map(c => `"${String(c ?? '').replace(/"/g, '""')}"`).join(';')).join('\r\n');
  const blob = new Blob(['\ufeff' + csv], { type: 'text/csv;charset=utf-8' });
  const a = document.createElement('a');
  a.href = URL.createObjectURL(blob);
  a.download = `lancamentos-freeflex-${ano}.csv`;
  a.click();
  URL.revokeObjectURL(a.href);
});

document.getElementById('btnImportar').addEventListener('click', () => {
  document.getElementById('arquivoImportar').click();
});
document.getElementById('arquivoImportar').addEventListener('change', e => {
  const f = e.target.files[0];
  if (!f) return;
  const r = new FileReader();
  r.onload = () => {
    try {
      const d = JSON.parse(r.result);
      if (d.orcamento) estado.orcamento = d.orcamento;
      if (d.lancamentos) estado.lancamentos = d.lancamentos;
      if (d.contas) estado.contas = d.contas;
      if (d.contasBancarias) estado.contasBancarias = d.contasBancarias;
      if (d.fechamentos) estado.fechamentos = d.fechamentos;
      estado._localCarregado = true;
      salvarLocal();
      renderTudo();
      toast('Dados importados (modo local).');
    } catch {
      toast('Arquivo inválido.');
    }
  };
  r.readAsText(f);
});

document.getElementById('btnLimpar').addEventListener('click', () => {
  if (!confirm('Tem certeza que deseja apagar todos os dados locais?')) return;
  localStorage.removeItem(CHAVE_LOCAL);
  estado = { ano, orcamento: {}, lancamentos: [], contas: [], contasBancarias: [], fechamentos: {}, fluxo: [], _localCarregado: true };
  renderTudo();
  toast('Dados locais apagados.');
});

// ---------- Inicialização ----------
function init() {
  const orcSel = document.getElementById('orcCategoria');
  orcSel.innerHTML = '';
  ['receita', 'despesa'].forEach(tipo => {
    const og = document.createElement('optgroup');
    og.label = tipo === 'receita' ? 'Receitas' : 'Despesas';
    CATEGORIAS[tipo].forEach(c => {
      const o = document.createElement('option');
      o.value = c.id; o.textContent = c.nome;
      og.appendChild(o);
    });
    orcSel.appendChild(og);
  });

  atualizarCategoriaDoLancamento();
  atualizarCategoriaDaConta();

  popularMeses(document.getElementById('filtroMes'), true);
  popularMeses(document.getElementById('dreMes'), true);
  popularMeses(document.getElementById('fechMes'), false);

  document.getElementById('lanData').value = hojeISO();
  document.getElementById('contaVencimento').value = hojeISO();

  const mesAtual = hojeISO().slice(0, 7);
  ['filtroMes', 'dreMes', 'fechMes'].forEach(id => {
    const sel = document.getElementById(id);
    if ([...sel.options].some(o => o.value === mesAtual)) sel.value = mesAtual;
  });

  // Máscara de dinheiro
  ['orcValor', 'lanValor', 'contaValor', 'cbSaldo'].forEach(id => {
    const el = document.getElementById(id);
    if (el) aplicarMascara(el);
  });

  carregarTudo();
}
window.addEventListener('resize', () => renderGraficos());
init();