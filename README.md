# 📋 Sistema de Cadastro

Sistema de linha de comando (CLI) em Python para cadastro, login e recuperação de conta de usuários, desenvolvido como exercício de **Programação Orientada a Objetos (POO)**.

## 📖 Sobre o Projeto

O **Sistema de Cadastro** permite criar uma conta com nome, e-mail, senha e data de nascimento, fazer login validando e-mail e senha, recuperar a senha a partir do e-mail e da data de nascimento cadastrados, e listar todos os usuários cadastrados na sessão atual.

> ⚠️ Os dados existem apenas durante a execução do programa (armazenados em memória). Ao fechar o sistema, todos os cadastros são perdidos — não há persistência em arquivo ou banco de dados.

## 🚀 Funcionalidades

- **Cadastro de usuário**: nome, e-mail, senha e data de nascimento.
- **Login**: valida e-mail e senha cadastrados.
- **Recuperação de conta**: confirma a identidade pela data de nascimento e devolve e-mail/senha cadastrados.
- **Listagem de usuários**: exibe todos os usuários cadastrados na sessão.

## 🛠️ Tecnologias Utilizadas

- **Python 3** — sem dependências externas (apenas biblioteca padrão).

## 📁 Estrutura do Projeto

```
Sistema-de-Cadastro/
└── main.py   # Classes User e SistemaCadastro, e o menu interativo
```

- `User`: representa um usuário (nome, e-mail, senha, data de nascimento).
- `SistemaCadastro`: guarda a lista de usuários em memória e implementa cadastro, busca, login, recuperação de conta e listagem.
- `menu()`: loop de interação via terminal.

## ⚙️ Como Executar

Não há dependências para instalar — basta ter Python 3 instalado.

```bash
python main.py
```

O menu exibido no terminal permite escolher entre:

```
1 - entrar
2 - cadastrar
3 - recuperar conta
4 - listar usuários
5 - sair
```

## 💡 Possíveis evoluções

- Persistir os usuários em arquivo (JSON) ou banco de dados (SQLite), para que os cadastros não se percam ao encerrar o programa.
- Validar formato de e-mail e força da senha no cadastro.
- Criptografar/hashear a senha em vez de armazená-la em texto puro.
