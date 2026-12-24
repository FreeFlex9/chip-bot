CREATE DATABASE IF NOT EXISTS freeflex_financeiro
  CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

USE freeflex_financeiro;

CREATE TABLE IF NOT EXISTS orcamento (
  id INT AUTO_INCREMENT PRIMARY KEY,
  ano INT NOT NULL,
  categoria VARCHAR(80) NOT NULL,
  tipo ENUM('receita','despesa') NOT NULL,
  valor DECIMAL(14,2) NOT NULL DEFAULT 0,
  UNIQUE KEY uq_orc (ano, categoria)
);

CREATE TABLE IF NOT EXISTS contas_bancarias (
  id INT AUTO_INCREMENT PRIMARY KEY,
  nome VARCHAR(120) NOT NULL,
  tipo ENUM('banco','caixa') NOT NULL DEFAULT 'banco',
  saldo_inicial DECIMAL(14,2) NOT NULL DEFAULT 0
);

CREATE TABLE IF NOT EXISTS lancamentos (
  id INT AUTO_INCREMENT PRIMARY KEY,
  tipo ENUM('receita','despesa') NOT NULL,
  categoria VARCHAR(80) NOT NULL,
  descricao VARCHAR(255) NOT NULL,
  valor DECIMAL(14,2) NOT NULL,
  data DATE NOT NULL,
  status ENUM('realizado','previsto') NOT NULL DEFAULT 'realizado',
  conta_id INT NULL,
  criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY (conta_id) REFERENCES contas_bancarias(id) ON DELETE SET NULL
);

CREATE TABLE IF NOT EXISTS contas (
  id INT AUTO_INCREMENT PRIMARY KEY,
  tipo ENUM('receber','pagar') NOT NULL,
  categoria VARCHAR(80) NOT NULL,
  descricao VARCHAR(255) NOT NULL,
  valor DECIMAL(14,2) NOT NULL,
  vencimento DATE NOT NULL,
  status ENUM('pendente','pago') NOT NULL DEFAULT 'pendente',
  conta_id INT NULL,
  criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY (conta_id) REFERENCES contas_bancarias(id) ON DELETE SET NULL
);

CREATE TABLE IF NOT EXISTS fechamentos (
  id INT AUTO_INCREMENT PRIMARY KEY,
  mes CHAR(7) NOT NULL UNIQUE,
  receita DECIMAL(14,2) NOT NULL,
  despesa DECIMAL(14,2) NOT NULL,
  resultado DECIMAL(14,2) NOT NULL,
  fechado_em DATETIME NOT NULL
);