import os
from colorama import Fore, Style, init
from tarefas import (
    cadastrar_tarefa, listar_tarefas,
    atualizar_tarefa, remover_tarefa
)
from persistencia import carregar_tarefas

init(autoreset=True)

def limpar_tela():
    os.system('cls' if os.name == 'nt' else 'clear')

def exibir_tarefas(tarefas):
    if not tarefas:
        print(Fore.YELLOW + "Nenhuma tarefa encontrada.")
        return
    print(Fore.CYAN + "\nID  | Descrição                      | Data       | Status")
    print(Fore.CYAN + "-" * 60)
    for t in tarefas:
        print(f"{t['id']:>3} | {t['descricao'][:30]:30} | {t['data_venc']} | {t['status']}")
    print(Fore.CYAN + "-" * 60)
    print(Fore.GREEN + f"Total de tarefas: {len(tarefas)}")

def menu():
    tarefas = carregar_tarefas()
    while True:
        limpar_tela()
        print(Fore.MAGENTA + "\n=== SISTEMA DE GERENCIAMENTO DE TAREFAS ===")
        print("1. Cadastrar tarefa")
        print("2. Listar tarefas")
        print("3. Atualizar tarefa")
        print("4. Remover tarefa")
        print("5. Sair")

        opcao = input("\nEscolha uma opção: ").strip()

        if opcao == "1":
            descricao = input("Descrição: ")
            data = input("Data de vencimento (YYYY-MM-DD): ")
            status = input("Status (pendente/em andamento/concluída): ")
            ok, msg = cadastrar_tarefa(tarefas, descricao, data, status)
            print(Fore.GREEN + msg if ok else Fore.RED + msg)

        elif opcao == "2":
            status = input("Filtrar por status (ou Enter p/ todos): ") or None
            data = input("Filtrar por data (YYYY-MM-DD ou Enter p/ todos): ") or None
            lista = listar_tarefas(tarefas, status, data)
            exibir_tarefas(lista)

        elif opcao == "3":
            try:
                id_tarefa = int(input("ID da tarefa: "))
            except ValueError:
                print(Fore.RED + "ID inválido.")
                continue
            campo = input("Campo para atualizar [descricao / data_venc / status]: ").strip()
            valor = input("Novo valor: ")
            ok, msg = atualizar_tarefa(tarefas, id_tarefa, campo, valor)
            print(Fore.GREEN + msg if ok else Fore.RED + msg)

        elif opcao == "4":
            try:
                id_tarefa = int(input("ID da tarefa: "))
            except ValueError:
                print(Fore.RED + "ID inválido.")
                continue
            ok, msg = remover_tarefa(tarefas, id_tarefa)
            print(Fore.GREEN + msg if ok else Fore.RED + msg)

        elif opcao == "5":
            print(Fore.CYAN + "\nSaindo... até a próxima!")
            break
        else:
            print(Fore.RED + "Opção inválida, tente novamente.")

        input(Fore.YELLOW + "\nPressione Enter para continuar...")

if __name__ == "__main__":
    menu()
