"""
Agenda MongoDB - CLI
Interface de linha de comando para gerenciar contatos
"""

from database import get_collection
from agenda import cadastrar, consultar_por_nome, listar_todos, deletar_por_nome


BANNER = """
╔══════════════════════════════════════════╗
║       📒 AGENDA DE CONTATOS - MongoDB   ║
╚══════════════════════════════════════════╝
"""

MENU = """
┌──────────────────────────────────────────┐
│  1  →  Cadastrar contato                 │
│  2  →  Consultar por nome                │
│  3  →  Listar todos                      │
│  4  →  Deletar contato                   │
│  0  →  Sair                              │
└──────────────────────────────────────────┘
"""


def menu_cadastrar(collection):
    print("\n📝  CADASTRAR CONTATO")
    print("─" * 45)
    nome     = input("  Nome:     ").strip()
    telefone = input("  Telefone: ").strip()
    print()
    cadastrar(collection, nome, telefone)


def menu_consultar(collection):
    print("\n🔍  CONSULTAR POR NOME")
    print("─" * 45)
    nome = input("  Nome (parcial): ").strip()
    consultar_por_nome(collection, nome)


def menu_deletar(collection):
    print("\n🗑️   DELETAR CONTATO")
    print("─" * 45)
    nome = input("  Nome exato do contato: ").strip()
    confirma = input(f"  Tem certeza que deseja remover '{nome}'? (s/N): ").strip().lower()
    if confirma == "s":
        deletar_por_nome(collection, nome)
    else:
        print("  Operação cancelada.")


def main():
    print(BANNER)

    # Conecta ao MongoDB (encerra se falhar)
    collection = get_collection()
    print("✅  Conectado ao MongoDB com sucesso!\n")

    opcoes = {
        "1": menu_cadastrar,
        "2": menu_consultar,
        "3": lambda col: listar_todos(col),
        "4": menu_deletar,
    }

    while True:
        print(MENU)
        escolha = input("  Escolha uma opção: ").strip()

        if escolha == "0":
            print("\n👋  Até logo!\n")
            break

        acao = opcoes.get(escolha)
        if acao:
            acao(collection)
        else:
            print("❌  Opção inválida. Tente novamente.")


if __name__ == "__main__":
    main()
