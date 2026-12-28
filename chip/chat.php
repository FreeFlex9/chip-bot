<?php
// Ponte entre o navegador e o Python
session_start();
header('Content-Type: application/json; charset=utf-8');

function sair(int $codigo, array $dados): void {
    http_response_code($codigo);
    echo json_encode($dados, JSON_UNESCAPED_UNICODE);
    exit;
}

if ($_SERVER['REQUEST_METHOD'] !== 'POST') sair(405, ['erro' => 'Use POST.']);

$entrada = json_decode(file_get_contents('php://input'), true);
$mensagem = trim((string)($entrada['mensagem'] ?? ''));
if ($mensagem === '') sair(400, ['erro' => 'Digite uma mensagem.']);

// Qual Chip está conversando: geral, prestador ou empresa
$perfil = (string)($entrada['perfil'] ?? 'geral');
if (!in_array($perfil, ['geral', 'prestador', 'empresa'], true)) $perfil = 'geral';

// Últimas mensagens da conversa
$historico = [];
foreach (array_slice((array)($entrada['historico'] ?? []), -6) as $turno) {
    $papel = (($turno['papel'] ?? '') === 'assistant') ? 'assistant' : 'user';
    $texto = mb_substr(trim((string)($turno['texto'] ?? '')), 0, 1500);
    if ($texto !== '') $historico[] = ['papel' => $papel, 'texto' => $texto];
}

$ch = curl_init('http://127.0.0.1:8000/chat');
curl_setopt_array($ch, [
    CURLOPT_POST => true,
    CURLOPT_RETURNTRANSFER => true,
    CURLOPT_TIMEOUT => 35,
    CURLOPT_HTTPHEADER => ['Content-Type: application/json'],
    CURLOPT_POSTFIELDS => json_encode([
        'mensagem' => $mensagem,
        'perfil' => $perfil,
        'historico' => $historico,
        'usuario_id' => (string)($_SESSION['usuario_id'] ?? 'visitante'),
    ]),
]);
$resposta = curl_exec($ch);
$status = curl_getinfo($ch, CURLINFO_HTTP_CODE);

$resposta = curl_exec($ch);
$status = curl_getinfo($ch, CURLINFO_HTTP_CODE);

if ($resposta === false || $status !== 200) {
    error_log('Chip: ' . curl_error($ch) . ' (código ' . $status . ')');
    sair(502, ['erro' => 'O Chip está indisponível no momento.']);
}
echo $resposta;
