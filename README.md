# Checkpoint 03 - Python - TODO List

![Checkpoint](https://img.shields.io/badge/Checkpoint-03-hotpink)
![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![Retro Game](https://img.shields.io/badge/TODO-List-magenta?style=plastic&logo=gamepad&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-greenyellow.svg)

# 📝 Sistema de Gerenciamento de Tarefas (TODO List)

Projeto desenvolvido em **Python** para gerenciar tarefas via **linha de comando (CLI)**, com **persistência em arquivo JSON** e código modularizado.

## 📚 Descrição

O sistema permite **cadastrar, listar, atualizar e remover tarefas**.
As tarefas são armazenadas de forma persistente em um arquivo `tarefas.json`.
A interface é simples e executada diretamente no terminal.

Este projeto segue boas práticas de organização e separação de responsabilidades entre módulos, sendo totalmente funcional e extensível.

## 📁 Estrutura do Projeto

```
cp03_python_todo_list/
│
├── tarefas.py         # Regras de negócio (CRUD das tarefas)
├── persistencia.py    # Leitura e escrita no arquivo JSON
├── interface.py       # Interface de linha de comando (menu)
├── tarefas.json       # Arquivo gerado automaticamente com os dados
├── README.md          # Este arquivo
└── LICENSE            # Licença MIT
```
> 💡 O arquivo `tarefas.json` já vem com 3 tarefas de exemplo para facilitar o teste inicial do sistema.

## ⚙️ Funcionalidades

✅ **Cadastrar tarefas**
Informe descrição, data de vencimento e status (pendente, em andamento, concluída).

✅ **Listar tarefas**
Visualize todas as tarefas, com filtros opcionais por **status** e/ou **data**.

✅ **Atualizar tarefas**
Edite a **descrição**, **data de vencimento** ou **status** de uma tarefa existente.

✅ **Remover tarefas**
Exclua uma tarefa permanentemente pelo seu **ID**.

✅ **Persistência de dados**
As tarefas são salvas automaticamente no arquivo `tarefas.json`.

## 💻 Como Executar

1. **Clone o repositório:**

   ```bash
   git clone https://github.com/m4ntonio/cp03_python_todo_list.git  
   cd cp03_python_todo_list
   ```

2. **Instale a dependência para colorir o terminal (opcional, mas recomendado):**

   ```bash
   pip install colorama
   ```

3. **Execute o sistema:**

   ```bash
   python interface.py
   ```

## 🧩 Exemplos de Uso

**Cadastrar uma nova tarefa**

```
1. Cadastrar tarefa
Descrição: Enviar relatório mensal
Data de vencimento (YYYY-MM-DD): 2025-11-02
Status (pendente/em andamento/concluída): pendente
```

**Listar tarefas**

```
2. Listar tarefas
Filtrar por status (ou Enter p/ todos): pendente
Filtrar por data (YYYY-MM-DD ou Enter p/ todos):
```

**Atualizar tarefa**

```
3. Atualizar tarefa
ID da tarefa: 1
Campo para atualizar [descricao / data_venc / status]: status
Novo valor: concluída
```

**Remover tarefa**

```
4. Remover tarefa
ID da tarefa: 1
```

## 🧠 Estrutura Técnica

O projeto foi desenvolvido com foco em **clareza, modularidade e validação de dados**:

* IDs consistentes, mesmo após exclusões.
* Validação de datas e status.
* Separação entre lógica de negócio e interface.
* Código comentado e fácil de expandir.

## 🚀 Possíveis Extensões Futuras

* Adicionar **prioridades** (baixa, média, alta).
* Filtro por prioridade ou intervalo de datas.
* Exportação para **CSV**.
* Interface gráfica com **Tkinter** ou **Flask**.

## ⚖️ Licença

Este projeto é distribuído sob a licença **MIT**.
Consulte o arquivo [LICENSE](./LICENSE) para mais detalhes.

## 👨‍💻 Autor

`Mario Antonio Oliveira ...... RM567713` 