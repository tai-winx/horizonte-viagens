# Projeto de Desktop Horizonte Viagens

## Estudo de Caso: Transformação Digital na Agência Horizonte Viagens
- Como a Centralização de Dados Impulsionou a Eficiência e o Crescimento

## Resumo Executivo
A agência de turismo "Horizonte Viagens", uma empresa em franca expansão, enfrentava
gargalos operacionais que ameaçavam sua escalabilidade e a qualidade do atendimento ao
cliente. A dependência de planilhas e documentos de texto descentralizados resultava em
ineficiência, erros de reserva e uma visão fragmentada do negócio. A implementação de um
sistema de banco de dados relacional centralizado foi a solução estratégica para unificar as
operações. Como resultado, a agência obteve um aumento expressivo na eficiência, uma
redução drástica nos erros operacionais e fortaleceu o relacionamento com os clientes,
estabelecendo uma base sólida para o crescimento futuro.


## Diagrama do Banco de Aados Horizonte Viagens

<img src="diagrama.png">

## Script do Banco de Dados

```sql

show databases;

CREATE DATABASE horizonte_viagens;
USE horizonte_viagens;
CREATE TABLE clientes (
 id_cliente INT AUTO_INCREMENT PRIMARY KEY,
 nome VARCHAR(150) NOT NULL,
 email VARCHAR(100) NOT NULL UNIQUE,
 telefone VARCHAR(20),
 cpf VARCHAR(14) UNIQUE,
 data_cadastro TIMESTAMP DEFAULT CURRENT_TIMESTAMP()
);

/*
Para o campo descrição foi utilizado o tipo de dado chamado TEXT, que suporta até 64000 
caracteres e é usado para campos com muitas palavras, linhas, ou seja, textos grandes
*/
CREATE TABLE destinos (
 id_destino INT AUTO_INCREMENT PRIMARY KEY,
 cidade VARCHAR(100) NOT NULL,
 pais VARCHAR(50) NOT NULL,
 descricao TEXT
);

/*
Para o campo classificação foi utulizado um atributo chamado CHECK(checar), que faz uma
verificação dos dados inseridos. Neste caso, ele verifica se o valor inserido está entre
1 e 5; caso contrário, gera um erro.
*/ 
CREATE TABLE hospedagens (
 id_hospedagem INT AUTO_INCREMENT PRIMARY KEY,
 nome_hotel VARCHAR(150) NOT NULL,
 id_destino INT NOT NULL,
 endereco VARCHAR(255),
 classificacao INT CHECK (classificacao BETWEEN 1 AND 5),
 
 CONSTRAINT fk_destino
 FOREIGN KEY(id_destino)
 REFERENCES destinos(id_destino)
);

CREATE TABLE transportes (
 id_transporte INT AUTO_INCREMENT PRIMARY KEY,
 tipo ENUM ('Aéreo', 'Rodoviário'),
 companhia VARCHAR(100) NOT NULL,
 id_origem INT NOT NULL,
 id_destino INT NOT NULL,
 
 CONSTRAINT fk_origem
 FOREIGN KEY(id_origem)
 REFERENCES destinos(id_destino),
 
 CONSTRAINT fk_destino_transporte
 FOREIGN KEY(id_destino)
 REFERENCES destinos(id_destino)
);

CREATE TABLE pacotes (
 id_pacote INT AUTO_INCREMENT PRIMARY KEY,
 nome_pacote VARCHAR(200) NOT NULL,
 descricao TEXT,
 preco_base DECIMAL(10, 2) NOT NULL
);

CREATE TABLE itens_pacote (
 id_item_pacote INT AUTO_INCREMENT PRIMARY KEY,
 id_pacote INT NOT NULL,
 id_hospedagem INT,
 id_transporte INT,
 
 CONSTRAINT fk_pacote
 FOREIGN KEY(id_pacote)
 REFERENCES pacotes(id_pacote),
 
 CONSTRAINT fk_hospedagem_pacote
 FOREIGN KEY(id_hospedagem)
 REFERENCES hospedagens(id_hospedagem),
 
 CONSTRAINT fk_transporte_pacote
 FOREIGN KEY(id_transporte)
 REFERENCES transportes(id_transporte)
);


CREATE TABLE vendas (
 id_venda INT AUTO_INCREMENT PRIMARY KEY,
 id_cliente INT NOT NULL,
 data_venda TIMESTAMP DEFAULT CURRENT_TIMESTAMP(),
 valor_total DECIMAL(10, 2) NOT NULL,
 status_pagamento ENUM('Pendente','Recusado','Cancelado','Pago') DEFAULT
'Pendente',
 
 CONSTRAINT fk_cliente
 FOREIGN KEY(id_cliente)
 REFERENCES clientes(id_cliente)
);

CREATE TABLE itens_venda (
 id_item_venda INT AUTO_INCREMENT PRIMARY KEY,
 id_venda INT NOT NULL,
 id_hospedagem INT,
 id_transporte INT,
 id_pacote INT,
 quantidade INT DEFAULT 1 NOT NULL,
 preco_unitario DECIMAL(10, 2) NOT NULL,
 data_inicio DATE,
 data_fim DATE,
 
 CONSTRAINT fk_venda
 FOREIGN KEY(id_venda)
 REFERENCES vendas(id_venda),
 
 CONSTRAINT fk_hospedagem_venda
 FOREIGN KEY(id_hospedagem)
 REFERENCES hospedagens(id_hospedagem),
 
 CONSTRAINT fk_transporte_venda
 FOREIGN KEY(id_transporte)
 REFERENCES transportes(id_transporte),
 
 CONSTRAINT fk_pacote_venda
 FOREIGN KEY(id_pacote)
 REFERENCES pacotes(id_pacote)
);

```

## Criação do ambiente de desenvolvimento com PyQt5

### Para criar o ambiente em python, veja a seguir:

    No VSCode fazemos a combinação de teclas CTRL+SHIFT+P e digitamos o comando Python Create Environment

<img src="comando1.png">

Selecione a opção .venv

<img src="comando_2.png">

Clique na sua versão de python instalada

Veja ao lado esquerdo que foi criado um ambiente

<img src="ambiente.png">

### Instalar as bibliotecas python e PySQL Connector

```shell
python -m pip install pyqt5
```

``` shell
python -m pip install mysql-connector-python
```
Veja como ficou a pasta lib

<img src="lib1.png">

Copie os arquivos com extensão py e as imagens que estão neste repositório e cole na pasta .venv .Depois é só executar a partir do arquivo tela_principa.py