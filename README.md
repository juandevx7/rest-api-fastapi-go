# Manual de WebService REST com FastAPI e Debian

### Adaptação para Ubuntu

Projeto desenvolvido durante a prática do manual de WebService REST do curso de Sistemas de Informação do Centro Universitário Santa Terezinha (CEST).

O objetivo é praticar a criação e o consumo de APIs HTTP, utilizando Go e Python com FastAPI, além de aprender a empacotar e executar uma aplicação com Docker.

> **Nota:** os procedimentos de instalação foram adaptados para o Ubuntu executado no WSL, em vez do Debian utilizado como referência no manual.

## Tecnologias utilizadas

- **Go (Golang):** criação de um serviço HTTP simples.
- **Python:** linguagem utilizada no desenvolvimento da API.
- **FastAPI:** framework para criação de APIs REST.
- **Uvicorn:** servidor ASGI para executar a aplicação FastAPI.
- **Docker:** construção de imagens e execução de contêineres.
- **Docker Compose:** configuração e gerenciamento do serviço em contêiner.

## Estrutura do projeto

```text
manual-webservice-rest-fastapi-ubuntu/
├── README.md
├── api-go/
│   ├── exemplo.go
│   └── exemplo
└── api-fastapi-docker/
    ├── exemplo.py
    ├── requirements.txt
    ├── Dockerfile
    └── docker-compose.yml
```

## 1. API em Go

O serviço em Go utiliza o pacote `net/http` para atender às requisições HTTP na porta `4000`.

### Executar o projeto

Entre na pasta da API:

```bash
cd ~/projetos/manual-webservice-rest-fastapi-ubuntu/api-go
```

Compile o código:

```bash
go build exemplo.go
```

Execute o servidor:

```bash
./exemplo
```

Com o servidor em execução, acesse no navegador:

```text
http://localhost:4000/aluno
```

Resposta esperada:

```text
Eu sou o aluno do CEST
```

Para testar pelo terminal, utilize:

```bash
curl http://localhost:4000/aluno
```

Para encerrar o servidor, pressione `Ctrl + C`.

## 2. API REST com FastAPI

A aplicação Python utiliza o FastAPI para disponibilizar duas rotas GET:

| Método | Rota | Descrição |
|---|---|---|
| GET | `/` | Retorna uma mensagem de identificação da API. |
| GET | `/aluno/{id_aluno}` | Retorna os dados do aluno correspondente ao ID informado. |

### Dados de exemplo

A API contém três alunos fictícios:

| ID | Nome | Código | Disciplina |
|---|---|---|---|
| 1 | Maria | 1234 | soa |
| 2 | Joao | 4321 | gc |
| 3 | Jose | 5432 | ad |

### Executar com Docker

Entre na pasta da aplicação:

```bash
cd ~/projetos/manual-webservice-rest-fastapi-ubuntu/api-fastapi-docker
```

Construa a imagem e inicie o contêiner:

```bash
sudo docker compose up -d --build
```

Verifique o estado do serviço:

```bash
sudo docker compose ps
```

### Testar a API

Consulte o primeiro aluno no navegador:

```text
http://localhost:8000/aluno/1
```

Ou pelo terminal:

```bash
curl http://localhost:8000/aluno/1
```

Resposta esperada:

```json
{
  "nome": "Maria",
  "cod": "1234",
  "disciplina": "soa"
}
```

Os demais alunos podem ser consultados pelas rotas `/aluno/2` e `/aluno/3`.

A documentação interativa gerada pelo FastAPI também pode ser acessada em:

```text
http://localhost:8000/docs
```

### Gerenciar o contêiner

Visualizar os logs:

```bash
sudo docker compose logs -f
```

Para sair da visualização dos logs, pressione `Ctrl + C`. Isso não para o contêiner.

Parar e remover o contêiner e a rede do projeto:

```bash
sudo docker compose down
```

Os arquivos de código e de configuração permanecem salvos.

## O que foi praticado

- Instalação e configuração das ferramentas de desenvolvimento.
- Criação de um serviço HTTP em Go.
- Criação de rotas GET em Python com FastAPI.
- Retorno de dados em formato JSON.
- Teste das requisições utilizando navegador e `curl`.
- Construção de uma imagem Docker.
- Execução e gerenciamento de contêineres com Docker Compose.

## Considerações finais

Este projeto reúne os exercícios práticos realizados a partir do manual de WebService REST, utilizando Ubuntu no WSL como ambiente de desenvolvimento.

O código e os dados são exemplos educacionais, destinados à prática de APIs e de conteinerização.
