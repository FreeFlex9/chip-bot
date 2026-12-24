<?php
header('Content-Type: application/json; charset=utf-8');
session_start();

$DB_HOST = '127.0.0.1';
$DB_NAME = 'freeflex_financeiro';
$DB_USER = 'root';
$DB_PASS = '';

try {
    $pdo = new PDO(
        "mysql:host=$DB_HOST;dbname=$DB_NAME;charset=utf8mb4",
        $DB_USER,
        $DB_PASS,
        [PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION, PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC]
    );
} catch (Exception $e) {
    http_response_code(500);
    echo json_encode(['erro' => 'Falha ao conectar no banco: ' . $e->getMessage()]);
    exit;
}

function ok($dados = []) {
    echo json_encode(['ok' => true] + $dados, JSON_UNESCAPED_UNICODE);
    exit;
}
function erro($msg, $codigo = 400) {
    http_response_code($codigo);
    echo json_encode(['erro' => $msg], JSON_UNESCAPED_UNICODE);
    exit;
}

$acao = $_GET['acao'] ?? '';
$corpo = json_decode(file_get_contents('php://input'), true) ?: [];

// ---------- CONTAS BANCÁRIAS ----------
if ($acao === 'conta_bancaria_listar') {
    $st = $pdo->query('SELECT * FROM contas_bancarias ORDER BY nome');
    ok(['itens' => $st->fetchAll()]);
}
if ($acao === 'conta_bancaria_salvar') {
    $id = (int)($corpo['id'] ?? 0);
    $nome = trim((string)($corpo['nome'] ?? ''));
    $tipo = ($corpo['tipo'] ?? '') === 'caixa' ? 'caixa' : 'banco';
    $saldo = (float)($corpo['saldo_inicial'] ?? 0);
    if (!$nome) erro('Nome inválido.');
    if ($id > 0) {
        $st = $pdo->prepare('UPDATE contas_bancarias SET nome=?, tipo=?, saldo_inicial=? WHERE id=?');
        $st->execute([$nome, $tipo, $saldo, $id]);
    } else {
        $st = $pdo->prepare('INSERT INTO contas_bancarias (nome, tipo, saldo_inicial) VALUES (?,?,?)');
        $st->execute([$nome, $tipo, $saldo]);
        $id = $pdo->lastInsertId();
    }
    ok(['id' => $id]);
}
if ($acao === 'conta_bancaria_excluir') {
    $st = $pdo->prepare('DELETE FROM contas_bancarias WHERE id=?');
    $st->execute([(int)($corpo['id'] ?? 0)]);
    ok();
}

// ---------- ORÇAMENTO ----------
if ($acao === 'orcamento_listar') {
    $ano = (int)($_GET['ano'] ?? date('Y'));
    $st = $pdo->prepare('SELECT categoria, tipo, valor FROM orcamento WHERE ano = ?');
    $st->execute([$ano]);
    ok(['itens' => $st->fetchAll()]);
}
if ($acao === 'orcamento_salvar') {
    $ano = (int)($corpo['ano'] ?? date('Y'));
    $categoria = trim((string)($corpo['categoria'] ?? ''));
    $tipo = ($corpo['tipo'] ?? '') === 'despesa' ? 'despesa' : 'receita';
    $valor = (float)($corpo['valor'] ?? 0);
    if (!$categoria || $valor <= 0) erro('Dados inválidos.');
    $st = $pdo->prepare('
        INSERT INTO orcamento (ano, categoria, tipo, valor) VALUES (?, ?, ?, ?)
        ON DUPLICATE KEY UPDATE tipo = VALUES(tipo), valor = VALUES(valor)
    ');
    $st->execute([$ano, $categoria, $tipo, $valor]);
    ok();
}
if ($acao === 'orcamento_excluir') {
    $ano = (int)($corpo['ano'] ?? date('Y'));
    $categoria = trim((string)($corpo['categoria'] ?? ''));
    $st = $pdo->prepare('DELETE FROM orcamento WHERE ano = ? AND categoria = ?');
    $st->execute([$ano, $categoria]);
    ok();
}

// ---------- LANÇAMENTOS ----------
if ($acao === 'lancamento_listar') {
    $mes = $_GET['mes'] ?? '';
    $tipo = $_GET['tipo'] ?? '';
    $busca = trim((string)($_GET['busca'] ?? ''));
    $de = $_GET['de'] ?? '';
    $ate = $_GET['ate'] ?? '';
    $sql = 'SELECT l.*, cb.nome AS conta_nome FROM lancamentos l LEFT JOIN contas_bancarias cb ON cb.id = l.conta_id WHERE 1=1';
    $params = [];
    if ($mes) { $sql .= ' AND DATE_FORMAT(l.data, "%Y-%m") = ?'; $params[] = $mes; }
    if ($tipo) { $sql .= ' AND l.tipo = ?'; $params[] = $tipo; }
    if ($busca) { $sql .= ' AND (l.descricao LIKE ? OR l.categoria LIKE ?)'; $params[] = "%$busca%"; $params[] = "%$busca%"; }
    if ($de) { $sql .= ' AND l.data >= ?'; $params[] = $de; }
    if ($ate) { $sql .= ' AND l.data <= ?'; $params[] = $ate; }
    $sql .= ' ORDER BY l.data DESC, l.id DESC';
    $st = $pdo->prepare($sql);
    $st->execute($params);
    ok(['itens' => $st->fetchAll()]);
}
if ($acao === 'lancamento_adicionar' || $acao === 'lancamento_editar') {
    $id = (int)($corpo['id'] ?? 0);
    $tipo = ($corpo['tipo'] ?? '') === 'despesa' ? 'despesa' : 'receita';
    $categoria = trim((string)($corpo['categoria'] ?? ''));
    $descricao = trim((string)($corpo['descricao'] ?? ''));
    $valor = (float)($corpo['valor'] ?? 0);
    $data = $corpo['data'] ?? date('Y-m-d');
    $status = ($corpo['status'] ?? '') === 'previsto' ? 'previsto' : 'realizado';
    $conta_id = !empty($corpo['conta_id']) ? (int)$corpo['conta_id'] : null;
    if (!$categoria || !$descricao || $valor <= 0) erro('Dados inválidos.');
    if ($acao === 'lancamento_editar' && $id > 0) {
        $st = $pdo->prepare('UPDATE lancamentos SET tipo=?, categoria=?, descricao=?, valor=?, data=?, status=?, conta_id=? WHERE id=?');
        $st->execute([$tipo, $categoria, $descricao, $valor, $data, $status, $conta_id, $id]);
        ok(['id' => $id]);
    }
    $st = $pdo->prepare('INSERT INTO lancamentos (tipo, categoria, descricao, valor, data, status, conta_id) VALUES (?,?,?,?,?,?,?)');
    $st->execute([$tipo, $categoria, $descricao, $valor, $data, $status, $conta_id]);
    ok(['id' => $pdo->lastInsertId()]);
}
if ($acao === 'lancamento_excluir') {
    $st = $pdo->prepare('DELETE FROM lancamentos WHERE id = ?');
    $st->execute([(int)($corpo['id'] ?? 0)]);
    ok();
}

// ---------- CONTAS A PAGAR/RECEBER ----------
if ($acao === 'conta_listar') {
    $st = $pdo->query('SELECT c.*, cb.nome AS conta_nome FROM contas c LEFT JOIN contas_bancarias cb ON cb.id = c.conta_id ORDER BY c.vencimento ASC, c.id DESC');
    ok(['itens' => $st->fetchAll()]);
}
if ($acao === 'conta_adicionar' || $acao === 'conta_editar') {
    $id = (int)($corpo['id'] ?? 0);
    $tipo = ($corpo['tipo'] ?? '') === 'pagar' ? 'pagar' : 'receber';
    $categoria = trim((string)($corpo['categoria'] ?? ''));
    $descricao = trim((string)($corpo['descricao'] ?? ''));
    $valor = (float)($corpo['valor'] ?? 0);
    $vencimento = $corpo['vencimento'] ?? date('Y-m-d');
    $conta_id = !empty($corpo['conta_id']) ? (int)$corpo['conta_id'] : null;
    if (!$categoria || !$descricao || $valor <= 0) erro('Dados inválidos.');
    if ($acao === 'conta_editar' && $id > 0) {
        $st = $pdo->prepare('UPDATE contas SET tipo=?, categoria=?, descricao=?, valor=?, vencimento=?, conta_id=? WHERE id=?');
        $st->execute([$tipo, $categoria, $descricao, $valor, $vencimento, $conta_id, $id]);
        ok(['id' => $id]);
    }
    $st = $pdo->prepare('INSERT INTO contas (tipo, categoria, descricao, valor, vencimento, conta_id) VALUES (?,?,?,?,?,?)');
    $st->execute([$tipo, $categoria, $descricao, $valor, $vencimento, $conta_id]);
    ok(['id' => $pdo->lastInsertId()]);
}
if ($acao === 'conta_pagar') {
    $id = (int)($corpo['id'] ?? 0);
    $st = $pdo->prepare('SELECT * FROM contas WHERE id = ?');
    $st->execute([$id]);
    $c = $st->fetch();
    if (!$c) erro('Conta não encontrada.', 404);
    if ($c['status'] === 'pago') ok();
    $pdo->beginTransaction();
    try {
        $st = $pdo->prepare('UPDATE contas SET status = "pago" WHERE id = ?');
        $st->execute([$id]);
        $tipoLanc = $c['tipo'] === 'receber' ? 'receita' : 'despesa';
        $st = $pdo->prepare('INSERT INTO lancamentos (tipo, categoria, descricao, valor, data, status, conta_id) VALUES (?,?,?,?,?, "realizado", ?)');
        $st->execute([$tipoLanc, $c['categoria'], $c['descricao'], $c['valor'], date('Y-m-d'), $c['conta_id']]);
        $pdo->commit();
    } catch (Exception $e) {
        $pdo->rollBack();
        erro('Erro ao marcar como pago.', 500);
    }
    ok();
}
if ($acao === 'conta_excluir') {
    $st = $pdo->prepare('DELETE FROM contas WHERE id = ?');
    $st->execute([(int)($corpo['id'] ?? 0)]);
    ok();
}

// ---------- FECHAMENTO ----------
if ($acao === 'fechamento_listar') {
    $st = $pdo->query('SELECT * FROM fechamentos ORDER BY mes DESC');
    ok(['itens' => $st->fetchAll()]);
}
if ($acao === 'fechamento_fechar') {
    $mes = trim((string)($corpo['mes'] ?? ''));
    if (!preg_match('/^\d{4}-\d{2}$/', $mes)) erro('Mês inválido.');
    $st = $pdo->prepare('SELECT tipo, SUM(valor) AS total FROM lancamentos WHERE status = "realizado" AND DATE_FORMAT(data, "%Y-%m") = ? GROUP BY tipo');
    $st->execute([$mes]);
    $receita = 0; $despesa = 0;
    foreach ($st->fetchAll() as $r) {
        if ($r['tipo'] === 'receita') $receita = (float)$r['total'];
        else $despesa = (float)$r['total'];
    }
    $resultado = $receita - $despesa;
    $st = $pdo->prepare('
        INSERT INTO fechamentos (mes, receita, despesa, resultado, fechado_em)
        VALUES (?, ?, ?, ?, NOW())
        ON DUPLICATE KEY UPDATE receita = VALUES(receita), despesa = VALUES(despesa), resultado = VALUES(resultado), fechado_em = NOW()
    ');
    $st->execute([$mes, $receita, $despesa, $resultado]);
    ok(['receita' => $receita, 'despesa' => $despesa, 'resultado' => $resultado]);
}
if ($acao === 'fechamento_reabrir') {
    $mes = trim((string)($corpo['mes'] ?? ''));
    $st = $pdo->prepare('DELETE FROM fechamentos WHERE mes = ?');
    $st->execute([$mes]);
    ok();
}

// ---------- FLUXO ----------
if ($acao === 'fluxo') {
    $ano = (int)($_GET['ano'] ?? date('Y'));
    $meses = [];
    for ($m = 1; $m <= 12; $m++) {
        $meses[sprintf('%04d-%02d', $ano, $m)] = [
            'mes' => sprintf('%04d-%02d', $ano, $m),
            'receber' => 0.0, 'pagar' => 0.0,
            'real_receita' => 0.0, 'real_despesa' => 0.0,
        ];
    }
    $st = $pdo->prepare('SELECT DATE_FORMAT(vencimento, "%Y-%m") AS mes, tipo, SUM(valor) AS total FROM contas WHERE status = "pendente" AND YEAR(vencimento) = ? GROUP BY mes, tipo');
    $st->execute([$ano]);
    foreach ($st->fetchAll() as $r) {
        if (!isset($meses[$r['mes']])) continue;
        if ($r['tipo'] === 'receber') $meses[$r['mes']]['receber'] += (float)$r['total'];
        else $meses[$r['mes']]['pagar'] += (float)$r['total'];
    }
    $st = $pdo->prepare('SELECT DATE_FORMAT(data, "%Y-%m") AS mes, tipo, SUM(valor) AS total FROM lancamentos WHERE status = "realizado" AND YEAR(data) = ? GROUP BY mes, tipo');
    $st->execute([$ano]);
    foreach ($st->fetchAll() as $r) {
        if (!isset($meses[$r['mes']])) continue;
        if ($r['tipo'] === 'receita') $meses[$r['mes']]['real_receita'] += (float)$r['total'];
        else $meses[$r['mes']]['real_despesa'] += (float)$r['total'];
    }
    ok(['meses' => array_values($meses)]);
}

erro('Ação desconhecida.', 404);